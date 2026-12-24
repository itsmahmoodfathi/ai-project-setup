---
name: make-project-skill
description: 'Turns a workflow that keeps repeating in a project into a project skill (.claude/skills/<name>/SKILL.md) that any session can follow, and adds it to the START-HERE.md routing table. Use for "make this a skill", "save this workflow", "we do this every week", or when the same multi-step task has been done three times.'
---

# Make a project skill

**First step, always:** find the project setup: a folder with `AGENTS.md` and `HANDOFF.md` (check the current folder before you search elsewhere), or a project file named `Project files.md`. Then read its `docs/AI-SETUP.md` and `../project-setup/VERSION`.
- **No project setup, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../project-setup/SKILL.md`).
- **`docs/AI-SETUP.md` has the same version:** go on, and do not mention it.
- **`docs/AI-SETUP.md` is missing or has another version:** the project setup is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

Goal: a repeated workflow becomes a short, reliable recipe, so every session does it the same good way and nobody explains it again.

## Steps
1. **Find the real workflow.** Read how it was done last time (chat, HANDOFF.md, the files it produced). Write down the inputs, the steps, the checks and the output.
2. **Name it** in kebab-case for the result it delivers: `weekly-report`, `release`, `apply-to-job`. Do not start the name with `claude` or `anthropic`.
3. **Write `.claude/skills/<name>/SKILL.md`** from the project-setup skill's `../project-setup/templates/skill-example/SKILL.md`:
   - `description`: what it produces and the phrases that should trigger it. This line decides when the skill is used, so make it specific. Say when not to use it. Put the whole line in single quotes: an unquoted colon breaks the file in Codex and other strict tools.
   - The name matters as much: some tools show the assistant only the names, so name the task (`write-weekly-report`), not a generic word (`report`).
   - Steps that a new session can follow without asking. Put commands in code blocks.
   - "Done means": the concrete checks, ideally checks on the real output.
   - "Never": the mistakes that already happened once.
   - Keep it under about 300 lines. Long reference material goes in files next to SKILL.md that the steps point to.
4. **Remove duplicates**: if AGENTS.md or START-HERE.md held the detailed steps, replace them with a pointer to the skill.
5. **Add a row** to the START-HERE.md routing table: "I want to ..." then the skill name.
6. **Try it** on the next real case and fix what was unclear. Record the date in docs/DECISIONS.md.

## Portable
A SKILL.md folder is an open format. The same folder works in many tools. Claude Code and Cursor read `.claude/skills/`; Codex and Gemini CLI read `.agents/skills/`. If the person uses one of those too, add a pointer there, `.agents/skills/<name>/SKILL.md`, with the same front matter and one line: "Read and follow .claude/skills/<name>/SKILL.md from the project root." Point, do not copy. It also works as an uploaded skill on claude.ai (zip the folder).

## After an update
Only when the first step found no `docs/AI-SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `docs/AI-SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../project-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../project-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
