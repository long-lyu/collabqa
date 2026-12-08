# Contributing to CollabQA

Thanks for helping improve CollabQA. This project is **methodology-first and
feature-agnostic** — that principle governs every contribution.

## Ground rules

1. **No product-specific content in the skill/expert.** No real product names,
   page names, field names, account names, IDs or API/SQL examples. Use
   `<placeholder>` values. Concrete examples belong in your own `evidence/`
   directory, not in the package.
2. **Method over implementation.** Describe observable outcomes, not code.
3. **Verifiable changes.** Any workflow/template change must be exercised with
   `scripts/verify_triad.py --demo` and `scripts/browser_probe.py --demo`.

## How to contribute

1. Fork / copy this repo.
2. Make your change in `skill/` (methodology) or `expert/` (WorkBuddy team).
3. Add a SemVer entry to `skill/CHANGELOG.md`:
   - **MAJOR** — incompatible workflow/template/config change
   - **MINOR** — new role, phase, template, check, or backward-compatible guidance
   - **PATCH** — wording, typos, small clarifications
4. Validate:
   ```bash
   python skill/scripts/verify_triad.py --demo
   python skill/scripts/browser_probe.py --demo
   python skill/scripts/browser_probe.py --config <your-config> --evidence-dir <your-evidence>
   ```
   WorkBuddy expert package changes additionally:
   ```bash
   python <expert-manager>/scripts/validate_expert.py expert/
   ```
5. Rebuild the zips in `dist/` if you changed packaged files.
6. Open a PR / share the zip with a short description of the scenario that
   motivated the change.

## Reporting an issue

Include: which phase/role, the expected vs observed behavior, the evidence file
(if any), and whether it is a methodology gap or a tool bug. Feature-specific
bugs belong to that product's repo, not here.

## Code of conduct

Be constructive and respectful. No personal data, credentials, or real server
details in issues or examples.
