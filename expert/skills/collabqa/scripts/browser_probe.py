#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CollabQA - generic browser automation probe for REAL frontend interaction.

Why this exists / 为什么需要它:
  A GET/HTTP check only proves what the backend *returned*. It cannot prove the
  frontend actually captured a user action (click/input/select), ran validation,
  updated state, or opened a dialog in the right order. This probe drives a real
  browser so frontend evidence reflects real user behavior, not an API shortcut.
  GET 只能证明后端"返回了什么"，无法证明前端真的捕捉到了点击/输入/选择、执行了校验、
  更新了状态、按顺序弹出对话框。本探针驱动真实浏览器，让前端证据反映真实用户行为。

The script is feature-agnostic: all URLs, selectors, and expected texts come from
a JSON config. It NEVER mutates a database directly; it only interacts through
the UI, exactly as a user would.
脚本功能无关：URL/选择器/期望文本全部由 JSON 配置提供。只通过 UI 交互，绝不直接改库。

Usage / 用法:
    python browser_probe.py --config evidence/<task-id>/browser-config.json \
        --evidence-dir evidence/<task-id>/
    python browser_probe.py --demo          # print a sample config and exit

Config shape / 配置结构 (see --demo):
{
  "task_id": "...",
  "url": "http://127.0.0.1:8899/",
  "viewport": {"width": 1440, "height": 900},
  "login": {                              # optional; UI login if present
    "steps": [
      {"action": "fill",  "selector": "#account", "value": "<user>"},
      {"action": "fill",  "selector": "#password", "value": "<pwd>"},
      {"action": "click", "selector": "#login-btn"}
    ]
  },
  "steps": [
    {"id": "S01_step01", "action": "goto",    "url": "http://.../#/a07"},
    {"id": "S01_step02", "action": "fill",    "selector": "#search", "value": "<value>"},
    {"id": "S01_step03", "action": "click",   "selector": "button:has-text('<label>')"},
    {"id": "S01_step04", "action": "select",  "selector": "#domain", "value": "<option>"},
    {"id": "S01_step05", "action": "wait",    "selector": ".card:has-text('<value>')", "timeout": 5000},
    {"id": "S01_step06", "action": "assert_visible", "selector": ".card:has-text('<value>')"},
    {"id": "S01_step07", "action": "assert_text",    "selector": ".card", "contains": "<expected text>"},
    {"id": "S01_step08", "action": "count",   "selector": ".card", "expect": 1},
    {"id": "S01_step09", "action": "screenshot", "name": "S01_result.png"}
  ]
}

Actions / 支持的动作:
  goto, fill, click, select, check, press, wait, assert_visible,
  assert_text, assert_not_visible, count, screenshot, dom_text.

Safety / 安全:
  - The script only performs UI actions declared in the config.
  - It captures console errors and page errors on every step (silent JS failures
    are a common reason a click "does nothing").
  - Screenshots and a JSON result log are written to --evidence-dir.
"""

import argparse
import json
import os
import sys
import time

def _load_playwright():
    """Import Playwright lazily so --demo / --help work without it installed."""
    try:
        from playwright.sync_api import sync_playwright
        return sync_playwright
    except ImportError:
        sys.stderr.write(
            "Playwright not installed. Run:\n"
            "  python -m pip install playwright\n"
            "  python -m playwright install chromium\n"
        )
        sys.exit(2)


DEMO_CONFIG = {
    "task_id": "<YYYYMMDD-your-feature>",
    "url": "http://127.0.0.1:8899/",
    "viewport": {"width": 1440, "height": 900},
    "steps": [
        {"id": "S01_step01", "action": "goto", "url": "http://127.0.0.1:8899/"},
        {"id": "S01_step02", "action": "fill", "selector": "input[name='q']", "value": "<value>"},
        {"id": "S01_step03", "action": "click", "selector": "button:has-text('Search')"},
        {"id": "S01_step04", "action": "wait", "selector": ".result-card", "timeout": 5000},
        {"id": "S01_step05", "action": "assert_visible", "selector": ".result-card"},
        {"id": "S01_step06", "action": "count", "selector": ".result-card", "expect": 1},
        {"id": "S01_step07", "action": "screenshot", "name": "S01_result.png"},
    ],
}


def _log_console(page, sink):
    """Attach listeners that record console errors and uncaught page errors."""
    page.on("console", lambda msg: sink.append({"kind": "console", "type": msg.type, "text": msg.text})
            if msg.type in ("error", "warning") else None)
    page.on("pageerror", lambda err: sink.append({"kind": "pageerror", "text": str(err)}))


def run_step(page, step, evidence_dir, errors):
    """Execute a single UI action. Returns a result dict."""
    sid = step.get("id", "step")
    action = step.get("action")
    result = {"id": sid, "action": action, "status": "pass", "detail": ""}
    selector = step.get("selector")

    try:
        if action == "goto":
            page.goto(step["url"], wait_until="domcontentloaded", timeout=step.get("timeout", 15000))
            result["detail"] = "navigated to " + step["url"]

        elif action == "set_hash":
            # SPA hash routing: setting location.hash fires hashchange, the real
            # navigation path for hash-based frontends. value may omit leading '#'.
            h = str(step["value"])
            if not h.startswith("#"):
                h = "#" + h
            page.evaluate("(h) => { location.hash = h }", h)
            page.wait_for_timeout(step.get("settle_ms", 800))
            result["detail"] = "set hash to " + h

        elif action == "run_js":
            # Escape hatch for genuinely JS-driven UI; still a real browser action.
            val = page.evaluate(step["script"])
            result["detail"] = "run_js -> " + json.dumps(val, ensure_ascii=False)[:200]

        elif action == "fill":
            page.locator(selector).fill(step["value"])
            result["detail"] = "filled " + selector

        elif action == "click":
            page.locator(selector).click(timeout=step.get("timeout", 5000))
            result["detail"] = "clicked " + selector

        elif action == "select":
            page.locator(selector).select_option(step["value"])
            result["detail"] = "selected %s = %s" % (selector, step["value"])

        elif action == "check":
            loc = page.locator(selector)
            if step.get("value", True):
                loc.check()
            else:
                loc.uncheck()
            result["detail"] = "set checkbox " + selector

        elif action == "press":
            page.locator(selector).press(step["key"])
            result["detail"] = "pressed %s on %s" % (step["key"], selector)

        elif action == "wait":
            page.locator(selector).wait_for(
                state=step.get("state", "visible"), timeout=step.get("timeout", 5000))
            result["detail"] = "waited for " + selector

        elif action == "assert_visible":
            assert page.locator(selector).is_visible(), "not visible: " + selector
            result["detail"] = "visible " + selector

        elif action == "assert_not_visible":
            assert page.locator(selector).count() == 0 or not page.locator(selector).is_visible(), \
                "unexpectedly visible: " + selector
            result["detail"] = "not visible " + selector

        elif action == "assert_text":
            txt = page.locator(selector).first.inner_text()
            needle = step["contains"]
            assert needle in txt, "expected '%s' in text, got: %s" % (needle, txt[:200])
            result["detail"] = "text contains '%s'" % needle

        elif action == "count":
            n = page.locator(selector).count()
            expect = step["expect"]
            assert n == expect, "expected %d nodes, got %d for %s" % (expect, n, selector)
            result["detail"] = "count=%d" % n

        elif action == "dom_text":
            txt = page.locator(selector).first.inner_text() if page.locator(selector).count() else ""
            path = os.path.join(evidence_dir, step.get("name", sid + "_dom.txt"))
            with open(path, "w", encoding="utf-8") as f:
                f.write(txt)
            result["detail"] = "DOM text saved to " + path

        elif action == "screenshot":
            path = os.path.join(evidence_dir, step["name"])
            page.screenshot(path=path, full_page=step.get("full_page", True))
            result["detail"] = "screenshot " + path

        else:
            raise ValueError("unknown action: " + str(action))

    except Exception as exc:
        result["status"] = "fail"
        result["detail"] = "%s: %s" % (type(exc).__name__, str(exc)[:300])

    result["console_errors"] = list(errors)
    errors.clear()
    return result


def run(config, evidence_dir):
    sync_playwright = _load_playwright()
    os.makedirs(evidence_dir, exist_ok=True)
    results = []
    all_errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.get("headless", True))
        context = browser.new_context(
            viewport=config.get("viewport", {"width": 1440, "height": 900}))
        page = context.new_page()
        _log_console(page, all_errors)

        for step in config.get("steps", []):
            res = run_step(page, step, evidence_dir, all_errors)
            results.append(res)
            print("[%s] %s  %s" % (res["status"].upper(), res["id"], res["detail"]))

        browser.close()

    out = {
        "task_id": config.get("task_id", "<task>"),
        "url": config.get("url", ""),
        "results": results,
        "page_errors": all_errors,
        "passed": sum(1 for r in results if r["status"] == "pass"),
        "failed": sum(1 for r in results if r["status"] == "fail"),
    }
    log_path = os.path.join(evidence_dir, "browser_result.json")
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("\nRESULT passed=%d failed=%d page_errors=%d -> %s"
          % (out["passed"], out["failed"], len(all_errors), log_path))
    return out["failed"] == 0 and len(all_errors) == 0


def main():
    ap = argparse.ArgumentParser(description="CollabQA generic browser probe")
    ap.add_argument("--config", help="path to browser config JSON")
    ap.add_argument("--evidence-dir", default="evidence/browser", help="where to write screenshots/log")
    ap.add_argument("--demo", action="store_true", help="print a sample config and exit")
    args = ap.parse_args()

    if args.demo:
        print(json.dumps(DEMO_CONFIG, ensure_ascii=False, indent=2))
        return 0
    if not args.config:
        ap.error("--config is required (or use --demo)")
    with open(args.config, encoding="utf-8") as f:
        config = json.load(f)
    return 0 if run(config, args.evidence_dir) else 1


if __name__ == "__main__":
    sys.exit(main())
