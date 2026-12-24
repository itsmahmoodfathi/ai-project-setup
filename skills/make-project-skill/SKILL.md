---
name: make-project-skill
description: 'Turns a workflow that keeps repeating in a project into a project skill (.claude/skills/<name>/SKILL.md) that any session can follow, and adds it to the START-HERE.md routing table. Use for "make this a skill", "save this workflow", "we do this every week", or when the same multi-step task has been done three times.'
---

# Make a project skill

**First use, or after an update:** look for `docs/AI-SETUP.md` in the project (in an AI project it is a part of the one packed file). If it is missing, or its plugin version is not the one in `../project-setup/VERSION`, follow `../project-setup/references/guided-setup.md`. It is short, and a request the person already made comes first. Then continue here.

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
