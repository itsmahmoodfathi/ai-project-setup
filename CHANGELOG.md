# Changelog

## 0.3.0 (2026-12-24)
- Guided setup: choose with clickable options where it lives (your computer, an AI project on the web or phone, both, or a private online repository), and move it later. After an update it tells you what is new and asks only new questions.

## 0.2.0 (2026-12-22)
- Works in more AI tools: Claude app, Claude Code, Codex and ChatGPT desktop, Gemini CLI, Cursor and Copilot. New pages in English and Arabic with a demo and steps for each tool.
- Clearer skill names: setup is `project-setup`, handoff is `project-handoff`, add-rule is `add-project-rule`, instructions is `project-instructions`, make-skill is `make-project-skill`, checkup is `project-checkup`.
- Gemini CLI does not read AGENTS.md by default, so setup now writes the small settings file that makes it do so.
- The checker also looks at `.agents/skills`, and finds skill descriptions that some tools cannot read.

## 0.1.1 (2026-12-15)
- Setup creates its own folder when not started in one, and ends by telling you which folder to open next time. README: install by link, chat-app zips.

## Renamed (2026-12-15)
- Plugin and repository renamed from project-os to ai-project-setup. Install with `/plugin install ai-project-setup@itsmahmoodfathi`. The old GitHub link forwards here.

## 0.1.0 (2026-12-15)
- First version of AI Project Setup: skills `setup`, `handoff`, `add-rule`, `checkup`, `make-skill`, `instructions`.
- Templates: AGENTS.md, CLAUDE.md, HANDOFF.md, START-HERE.md, PROJECT-INSTRUCTIONS.md, DECISIONS.md, an example skill.
- `check_project.py`: a no-install checker for the structure (10 checks, score out of 100).
- Example: `examples/sample-newsletter`.
