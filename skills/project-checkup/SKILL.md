---
name: project-checkup
description: 'Audits a project folder''s AI setup and fixes what is safe to fix - missing core files, CLAUDE.md not importing AGENTS.md, a stale HANDOFF.md, placeholders left in, broken file pointers, rules copied in two places, files grown too long, project instructions over the limit. Use for "check my project setup", "audit the structure", "why does Claude keep forgetting", or once a month.'
---

# Project checkup

**First step, always:** find the project setup: a folder with `AGENTS.md` and `HANDOFF.md` (check the current folder before you search elsewhere), or a project file named `Project files.md`. Then read its `docs/AI-SETUP.md` and `../project-setup/VERSION`.
- **No project setup, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../project-setup/SKILL.md`).
- **`docs/AI-SETUP.md` has the same version:** go on, and do not mention it.
- **`docs/AI-SETUP.md` is missing or has another version:** the project setup is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

## Steps
1. **Run the checker** from the project root (Python 3, no installs needed):
   ```bash
   python3 "<this skill folder>/scripts/check_project.py" .
   ```
   The script is in the `scripts/` folder next to this SKILL.md. On Windows, if `python3` is not found, use `py -3` or `python`. If you cannot run Python, do the same checks by reading the files: the list is in the script's header.
2. **Read the report.** Each line is PASS, WARN or FAIL with the file and the reason.
3. **Then judge what a script cannot**, by reading AGENTS.md, START-HERE.md and HANDOFF.md:
   - Rules that contradict each other, or say the same thing in different words.
   - Rules that are really state ("this week we...") and belong in HANDOFF.md.
   - Steps of one workflow written into AGENTS.md that should be a skill.
   - A "Next task" in HANDOFF.md that a new session could not start without asking.
   - A missing "Needs my yes first" item for anything that publishes, sends, spends or deletes.
4. **Fix** what is safe and reversible (placeholders with known answers, the CLAUDE.md import, broken pointers, moving history to docs/DECISIONS.md, a clearer Next task). Ask before deleting or rewriting any rule.
5. **Report** in a few lines: what you fixed, what needs the person's decision (with your recommendation), and the score from the checker before and after.

## After an update
Only when the first step found no `docs/AI-SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `docs/AI-SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../project-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../project-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
