#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CollabQA - generic read-only three-party verification runner.

Executes declarative checks for frontend / database / server layers from a
JSON config and prints a pass/fail table. This script NEVER writes to any
system: no HTTP POST/PUT/DELETE, no DML/DDL, no mutating shell commands.

Usage / 用法:
    python verify_triad.py --config evidence/<task-id>/triad-config.json
    python verify_triad.py --config cfg.json --json-out evidence/<task-id>/triad.json
    python verify_triad.py --demo          # print a sample config and exit

Config shape / 配置结构 (see --demo):
{
  "task_id": "20261207-<your-feature>",
  "frontend": [
    {"name": "...", "type": "http", "url": "...", "method": "GET",
     "headers": {"Authorization": "Bearer ..."},
     "expect": {"status": 200, "path": "$.length", "op": "eq", "value": 1}}
  ],
  "database": [
    {"name": "...", "type": "sql", "driver": "sqlite|mysql",
     "dsn": "...", "sql": "SELECT ...",
     "expect": {"rows": 1, "cell": {"row": 0, "col": 0, "op": "eq", "value": "x"}}}
  ],
  "server": [
    {"name": "...", "type": "command", "command": "<your read-only check>",
     "expect": {"exit_code": 0, "stdout_contains": "<expected text>"}}
  ]
}

Safety / 安全:
  - HTTP: only GET/HEAD are allowed.
  - SQL: only SELECT / SHOW / PRAGMA / EXPLAIN are allowed.
  - Command: a deny-list rejects obvious mutating commands and shell metacharacters.
"""

import argparse
import json
import re
import subprocess
import sys
from typing import Any, Dict, List, Optional

LAYERS = ("frontend", "database", "server")
ALLOWED_HTTP_METHODS = {"GET", "HEAD"}
ALLOWED_SQL_PREFIXES = ("select", "show", "pragma", "explain", "with")
DENIED_CMD_TOKENS = (
    "rm ", "rm\t", "mv ", "cp ", "dd ", "mkfs", "shutdown", "reboot",
    "> ", ">>", "|", ";", "&&", "||", "`", "$(", "useradd", "userdel",
    "usermod", "chpasswd", "passwd ", "chmod ", "chown ", "kill ", "pkill",
)
DENIED_SQL_TOKENS = (
    "insert ", "update ", "delete ", "drop ", "alter ", "create ",
    "truncate ", "grant ", "revoke ", "replace ",
)


def load_config(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)
    if not isinstance(cfg, dict):
        raise ValueError("config root must be a JSON object")
    return cfg


def demo_config() -> Dict[str, Any]:
    """A structure-only example. Every value is a placeholder to be replaced."""
    return {
        "task_id": "<YYYYMMDD-your-feature>",
        "frontend": [
            {
                "name": "list endpoint returns 200",
                "type": "http",
                "url": "<your GET endpoint>",
                "method": "GET",
                "headers": {"Authorization": "Bearer <TOKEN>"},
                "expect": {"status": 200},
            },
            {
                "name": "exactly one matching record",
                "type": "http",
                "url": "<your GET endpoint with query>",
                "expect": {"path": "$.length", "op": "eq", "value": 1},
            },
        ],
        "database": [
            {
                "name": "one matching row",
                "type": "sql",
                "driver": "sqlite",
                "dsn": "<path to your sqlite db>",
                "sql": "<your SELECT statement>",
                "expect": {"rows": 1, "cell": {"row": 0, "col": 0, "op": "eq", "value": "<expected value>"}},
            },
        ],
        "server": [
            {
                "name": "entity exists",
                "type": "command",
                "command": "<your read-only check command>",
                "expect": {"exit_code": 0, "stdout_contains": "<expected text>"},
            },
        ],
    }


# ---------- expectation helpers ----------

OPS = {
    "eq": lambda a, b: a == b,
    "ne": lambda a, b: a != b,
    "contains": lambda a, b: str(b) in str(a),
    "gte": lambda a, b: a >= b,
    "lte": lambda a, b: a <= b,
    "gt": lambda a, b: a > b,
    "lt": lambda a, b: a < b,
    "exists": lambda a, b: a is not None,
}


def compare(op: str, actual: Any, expected: Any) -> bool:
    fn = OPS.get(op)
    if fn is None:
        raise ValueError("unsupported operator: " + str(op))
    try:
        return bool(fn(actual, expected))
    except Exception:
        return False


def get_path(data: Any, dotted: str) -> Any:
    """Resolve a simple JSON path like '$.length' or '$.data[0].name'."""
    expr = dotted[2:] if dotted.startswith("$.") else dotted.lstrip("$.")
    cur = data
    for part in re.findall(r"([^.\[\]]+)|\[(\d+)\]", expr):
        key = part[0] or part[1]
        if isinstance(cur, list):
            cur = cur[int(key)] if key.isdigit() else None
        elif isinstance(cur, dict):
            cur = cur.get(key)
        else:
            return None
        if cur is None:
            return None
    return cur


def check_expectation(value: Any, expect: Dict[str, Any]) -> tuple:
    """Return (passed, detail). value may be None for command checks."""
    problems = []
    for key, wanted in (expect or {}).items():
        if key == "path":
            continue
        if key == "status":
            continue
        if key == "rows":
            continue
        if key == "cell":
            continue
        if key == "exit_code":
            continue
        if key == "stdout_contains":
            ok = wanted in (value or "")
        elif key == "op" or key == "value":
            continue
        else:
            ok = compare(expect.get("op", "eq"), value, wanted)
        if not ok:
            problems.append("%s: got %r expected %r" % (key, value, wanted))
    return (not problems), "; ".join(problems)


# ---------- check runners ----------

def run_http(check: Dict[str, Any]) -> tuple:
    import urllib.request
    import urllib.error

    method = (check.get("method") or "GET").upper()
    if method not in ALLOWED_HTTP_METHODS:
        raise ValueError("only GET/HEAD allowed, got " + method)
    url = check.get("url")
    if not url:
        raise ValueError("http check requires url")
    req = urllib.request.Request(url, method=method,
                                 headers=check.get("headers") or {})
    try:
        with urllib.request.urlopen(req, timeout=check.get("timeout", 15)) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as ex:
        status = ex.code
        body = ex.read().decode("utf-8", "replace")
    expect = check.get("expect") or {}
    wanted_status = expect.get("status")
    if wanted_status is not None and status != wanted_status:
        return False, "HTTP status %s != %s; body=%s" % (status, wanted_status, body[:200])
    if expect.get("path"):
        try:
            data = json.loads(body)
        except Exception:
            return False, "response is not JSON: " + body[:200]
        actual = get_path(data, expect["path"])
        want = expect.get("value")
        op = expect.get("op", "eq")
        if not compare(op, actual, want):
            return False, "%s = %r, expected %s %r" % (expect["path"], actual, op, want)
    return True, "HTTP %s" % status


def run_sql(check: Dict[str, Any]) -> tuple:
    sql = (check.get("sql") or "").strip()
    low = sql.lower()
    if not low.startswith(ALLOWED_SQL_PREFIXES):
        raise ValueError("only read-only SQL allowed")
    for token in DENIED_SQL_TOKENS:
        if token in low:
            raise ValueError("mutating SQL token rejected: " + token.strip())
    driver = check.get("driver") or "sqlite"
    dsn = check.get("dsn") or ""
    if driver == "sqlite":
        import sqlite3

        conn = sqlite3.connect(dsn)
        try:
            cur = conn.execute(sql)
            rows = cur.fetchall()
        finally:
            conn.close()
    elif driver in ("mysql", "mysql-connector"):
        try:
            import mysql.connector  # type: ignore
        except ImportError:
            return False, "mysql.connector not installed"
        conn = mysql.connector.connect(**(check.get("connect") or {}))
        try:
            cur = conn.cursor()
            cur.execute(sql)
            rows = cur.fetchall()
        finally:
            conn.close()
    else:
        raise ValueError("unsupported sql driver: " + driver)

    expect = check.get("expect") or {}
    if "rows" in expect and len(rows) != expect["rows"]:
        return False, "row count %d != %s; rows=%r" % (len(rows), expect["rows"], rows[:3])
    cell = expect.get("cell")
    if cell:
        r, c = cell.get("row", 0), cell.get("col", 0)
        if r >= len(rows):
            return False, "no row at index %d" % r
        actual = rows[r][c]
        if not compare(cell.get("op", "eq"), actual, cell.get("value")):
            return False, "cell[%d][%d]=%r != %r" % (r, c, actual, cell.get("value"))
    return True, "rows=%d" % len(rows)


def run_command(check: Dict[str, Any]) -> tuple:
    cmd = check.get("command") or ""
    for token in DENIED_CMD_TOKENS:
        if token in cmd:
            raise ValueError("mutating command token rejected: " + repr(token))
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True,
                          timeout=check.get("timeout", 20))
    out = (proc.stdout or "").strip()
    expect = check.get("expect") or {}
    if "exit_code" in expect and proc.returncode != expect["exit_code"]:
        return False, "exit %d != %s; stderr=%s" % (
            proc.returncode, expect["exit_code"], (proc.stderr or "")[:200])
    if "stdout_contains" in expect and expect["stdout_contains"] not in out:
        return False, "stdout %r does not contain %r" % (out[:200], expect["stdout_contains"])
    return True, out.replace("\n", " | ")[:160]


RUNNERS = {"http": run_http, "sql": run_sql, "command": run_command}


def run_all(cfg: Dict[str, Any]) -> List[Dict[str, Any]]:
    results = []
    for layer in LAYERS:
        for check in cfg.get(layer) or []:
            name = check.get("name") or "(unnamed)"
            ctype = check.get("type")
            row = {"layer": layer, "name": name, "type": ctype}
            try:
                runner = RUNNERS.get(ctype)
                if runner is None:
                    raise ValueError("unknown check type: " + str(ctype))
                ok, detail = runner(check)
                row.update({"passed": ok, "detail": detail})
            except Exception as ex:
                row.update({"passed": False, "detail": "%s: %s" % (type(ex).__name__, ex)})
            results.append(row)
    return results


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="CollabQA read-only triad verifier")
    parser.add_argument("--config", help="path to JSON config")
    parser.add_argument("--json-out", help="write results as JSON to this path")
    parser.add_argument("--demo", action="store_true", help="print a sample config and exit")
    args = parser.parse_args(argv)

    if args.demo:
        print(json.dumps(demo_config(), indent=2, ensure_ascii=False))
        return 0
    if not args.config:
        parser.error("--config is required (or use --demo)")

    cfg = load_config(args.config)
    results = run_all(cfg)

    print("CollabQA triad verification - %s" % cfg.get("task_id", "(no task id)"))
    print("-" * 78)
    for r in results:
        flag = "PASS" if r["passed"] else "FAIL"
        print("[%s] %-9s %-34s %s" % (flag, r["layer"], r["name"][:34], r["detail"]))
    print("-" * 78)
    passed = sum(1 for r in results if r["passed"])
    print("TOTAL: %d/%d passed" % (passed, len(results)))

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump({"task_id": cfg.get("task_id"), "results": results},
                      fh, indent=2, ensure_ascii=False)
        print("JSON written to " + args.json_out)

    return 0 if passed == len(results) and results else 1


if __name__ == "__main__":
    sys.exit(main())
