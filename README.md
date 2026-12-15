# AI Project Setup

**Give any AI project a memory that does not go stale.**

AI Project Setup sets up and maintains a simple folder structure so that Claude, ChatGPT, Codex, Gemini or Cursor knows your rules, the current state and the next task within a minute, and you never repeat yourself. It works for any kind of project: code, content, research, a course, a job search, business operations.

It is built for the new way of working with AI: one coordinator conversation that starts many threads (Claude Projects), sessions on your own computer, and several tools on the same folder.

**Do I need a folder first?** No. Open Claude Code anywhere and say "set up this project" (or "set up a new project called X"). If you are already in your project folder it uses that folder; otherwise it creates one for you (`~/<project-name>`). It writes AGENTS.md, CLAUDE.md, HANDOFF.md, START-HERE.md, docs/DECISIONS.md and PROJECT-INSTRUCTIONS.md, never overwrites an existing file, and tells you which folder to open next time.

## Easiest way: give your AI the link

Paste this into Claude Code (the terminal, the desktop app or claude.ai/code):
```
Install the plugin from https://github.com/itsmahmoodfathi/ai-project-setup
```
Or in Arabic, Claude understands it the same way:
```
نزّلي البلجن ده: https://github.com/itsmahmoodfathi/ai-project-setup
```
Claude reads this page and runs the install for you. Then open a new session (or type `/reload-plugins`) and say what you want, for example "set up this project".

Using claude.ai, ChatGPT or another chat app? They cannot install from a link. Download the zips from the [latest release](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest) and follow [Use it in chat apps](#use-it-in-chat-apps).

## The idea in one picture

```
your-project/
├── AGENTS.md                 the rules (one place per rule; every AI tool reads it)
├── CLAUDE.md                 one line: @AGENTS.md  (so Claude reads the same rules)
├── HANDOFF.md                the state: done, open, next task  (updated every session)
├── START-HERE.md             the map: where things live, which skill does which job
├── PROJECT-INSTRUCTIONS.md   short text you paste once into your project settings
├── docs/DECISIONS.md         why and when each rule was made
└── .claude/skills/<name>/    one folder per workflow you repeat
```

Five rules make it work:
1. **One place per rule.** Two copies of a rule always drift apart.
2. **Rules, state and map are separate files.** They change at different speeds.
3. **Project instructions point to the files, they do not repeat them.** So you paste them once and they never go stale.
4. **The AI keeps the files current.** Every session ends by updating HANDOFF.md and putting new rules in their one place. You do not edit these files by hand.
5. **Rules live in the folder, not in chat memory.** Some sessions never load memory; every session can read the folder.

## What is inside

| Skill | Say | It does |
|---|---|---|
| `setup` | "set up this project" | Asks up to five questions, then writes the whole structure from templates. Upgrades an existing folder without overwriting anything. |
| `handoff` | "wrap up" | Updates HANDOFF.md, records new rules, saves or commits only this session's files. |
| `add-rule` | "from now on..." | Puts a rule in its one right place, replaces near-duplicates, logs the reason. |
| `instructions` | "write my project instructions" | Writes the short pointer text for Claude Projects, claude.ai Projects, ChatGPT Projects or a Gemini Gem. |
| `make-skill` | "make this a skill" | Turns a workflow you keep repeating into a reusable skill. |
| `checkup` | "check my project setup" | Runs a no-install checker (10 checks, score out of 100) and fixes what is safe. |

Plus a filled example: [`examples/sample-newsletter`](examples/sample-newsletter).

## Install

### Claude Code (terminal, desktop app, or web)
```
/plugin marketplace add itsmahmoodfathi/plugins
/plugin install ai-project-setup@itsmahmoodfathi
```
Then, in any folder: "set up this project". Skills appear as `/ai-project-setup:setup`, `/ai-project-setup:handoff` and so on.

Update to the newest version at any time:
```
/plugin marketplace update itsmahmoodfathi
```

### claude.ai (Projects and chat)
Zip one skill folder (for example `skills/setup`) and upload it in Settings, Capabilities, Skills. Each skill folder is self-contained.

### ChatGPT, Codex, Gemini, Cursor and others
- AGENTS.md is an open standard that Codex, Cursor, Gemini CLI, GitHub Copilot and others read directly.
- Copy the templates from `skills/setup/templates/` into your folder and fill them in, or ask your assistant to follow `skills/setup/SKILL.md`.
- Paste the text from your PROJECT-INSTRUCTIONS.md into your ChatGPT Project or Gemini Gem instructions, and add AGENTS.md, HANDOFF.md and START-HERE.md as project files.

## Check any project

```
python3 skills/checkup/scripts/check_project.py path/to/your-project
```
Python 3 only, nothing to install, read-only.

## Customize it

Everything is plain Markdown. Fork it, change the templates to your taste, and keep your version in your own marketplace. Nothing in here assumes a brand, a language or a tool.


## For AI assistants: how to install this plugin

If a user gives you this repository's link and asks you to install it, run these two commands in a shell (or the same commands after `/plugin` inside Claude Code):
```
claude plugin marketplace add itsmahmoodfathi/plugins
claude plugin install ai-project-setup@itsmahmoodfathi
```
- If the marketplace already exists, run `claude plugin marketplace update itsmahmoodfathi` and then the install command.
- If cloning fails with "Host key verification failed" (git over SSH), run the same commands with HTTPS for that run only: put `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com:` in front of each command. Do not change the user's git or SSH settings.
- Then tell the user to open a new session or type `/reload-plugins`, and name one thing to try.
- Never ask the user for a password or token. The repositories are public.

## Use it in chat apps

Every [release](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest) has one zip per skill (`ai-project-setup-<skill>.zip`) and the whole plugin (`ai-project-setup-plugin.zip`).

- **claude.ai** (web or desktop): open **Plugins** in the sidebar (claude.ai/plugins), click **Add**, then **Upload plugin**, and pick `ai-project-setup-plugin.zip`. If your sidebar shows **Customize** instead, go to Customize, Skills, **+**, **Create skill**, **Upload a skill**, and upload the skill zips one by one. Code execution must be on in Settings.
- **ChatGPT**: open **Skills**, then **Create**, then **Upload from your computer**, and pick a skill zip. Repeat for each skill you want. On a work plan, an admin may need to allow custom skills.
- **Codex, Gemini CLI, Cursor and other agents**: clone this repository; they read the `skills/*/SKILL.md` files and `AGENTS.md`-style instructions directly.

## License

MIT. See [LICENSE](LICENSE).
