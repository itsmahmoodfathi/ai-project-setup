#!/usr/bin/env python3
"""Test the project checker on the sample project and on broken copies of it. Any system, standard library only.
Usage: python3 tests/run_tests.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = ROOT / "skills/project-checkup/scripts/check_project.py"
SAMPLE = ROOT / "examples/sample-newsletter"


def check(folder):
    p = subprocess.run([sys.executable, str(CHECK), str(folder), "--json"], capture_output=True, text=True, encoding="utf-8")
    results = json.loads(p.stdout)["results"]
    return p.returncode, {r["check"] for r in results if r["level"] == "FAIL"}, {r["check"] for r in results if r["level"] == "WARN"}


def edit(f, old, new):
    t = f.read_text(encoding="utf-8")
    assert old in t, f"{f.name}: {old}"
    f.write_text(t.replace(old, new, 1), encoding="utf-8")


def fresh(tmp, name):
    d = tmp / name
    shutil.copytree(SAMPLE, d)
    edit(d / "HANDOFF.md", "Last updated: 2026-01-05", f"Last updated: {date.today()}")
    return d


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        code, fails, warns = check(fresh(tmp, "good مشروع"))
        assert (code, fails, warns) == (0, set(), set()), ("sample project", fails, warns)

        d = fresh(tmp, "no-import")
        (d / "CLAUDE.md").write_text("# rules\n", encoding="utf-8")
        assert check(d)[1] == {"claude-import"}

        d = fresh(tmp, "colon")
        edit(d / ".claude/skills/write-issue/SKILL.md", "description: ", "description: Writes one issue: ")
        assert check(d)[1] == {"skills"}

        d = fresh(tmp, "missing")
        (d / "HANDOFF.md").unlink()
        assert check(d)[1] == {"core-files"}

        d = tmp / "templates"
        shutil.copytree(ROOT / "skills/project-setup/templates", d)
        assert "placeholders" in check(d)[1], "unfilled templates must fail"
    print("ok   checker: 5 cases")


if __name__ == "__main__":
    main()
