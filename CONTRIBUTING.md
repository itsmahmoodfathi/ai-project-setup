# Contributing

Ideas, fixes and translations are welcome. English or Arabic, both are fine.

1. Keep it generic: no personal names, companies or private rules. Examples use made-up data.
2. One folder per skill with a short `SKILL.md`. The description says when to use it.
3. Scripts use the Python standard library only, so there is nothing to install.
4. Run before a pull request:
   ```bash
   python3 tools/privacy_check.py
   python3 tools/check_repo.py   # needs: pip install pyyaml
   python3 tests/run_tests.py
   ```
