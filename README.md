<p align="center"><img alt="AI Project Setup" src="assets/readme-hero.png" width="100%"></p>

<p align="center">
<a href="https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/itsmahmoodfathi/ai-project-setup?label=release"></a>
<a href="https://github.com/itsmahmoodfathi/ai-project-setup/actions/workflows/validate.yml"><img alt="Tests on Windows and Linux" src="https://img.shields.io/github/actions/workflow/status/itsmahmoodfathi/ai-project-setup/validate.yml?branch=main&label=Windows%20%C2%B7%20Linux"></a>
<a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-blue"></a>
</p>

<p align="center"><a href="#install"><b>Install</b></a> · <a href="#what-you-can-say">What you can say</a> · <a href="#something-not-working">Help</a> · <a href="README.ar.md"><b>بالعربي</b></a></p>

# AI Project Setup

**Your AI remembers the rules and the next step, in any tool.** Tired of explaining your project again in every new chat? This writes your rules, the current state and the next task into a few small files. Start in Claude, continue in ChatGPT or Cursor, and it knows where you stopped.

<p align="center"><img alt="AI Project Setup demo" src="assets/readme-demo.gif" width="100%"></p>
<p align="center"><sub>The files are the ones the plugin writes. The project is the sample in <a href="examples/sample-newsletter">examples/sample-newsletter</a>.</sub></p>

## Install

Pick your AI tool. The Claude app is the easiest: no terminal, and it works on the free plan too.

<img alt="Four steps in the Claude app: Plugins, Add. Add marketplace and paste itsmahmoodfathi/plugins. Press Add next to ai-project-setup. Open a new chat and say: set up this project" src="assets/readme-install.png" width="100%">

<details open>
<summary><b>Claude app or claude.ai</b></summary>

1. Open **Plugins** in the sidebar, then **Add**, then **Add marketplace**. (Some work accounts still show **Customize** first, with **Plugins** inside it.)
2. Paste `itsmahmoodfathi/plugins` and confirm.
3. Press **Add** next to **ai-project-setup**.
4. Open a new chat and say **"set up this project"**.

In a normal chat you upload files and get files back. To let Claude work in a folder on your computer, use the **Code** tab of the desktop app (paid plans).

Your screen has no Add marketplace? Download `ai-project-setup-plugin.zip` from the [latest release](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest) and choose **Upload plugin**.

</details>

<details>
<summary><b>Claude Code (terminal, desktop or web)</b></summary>

Paste this into Claude Code and it installs itself:
```
Install the plugin from https://github.com/itsmahmoodfathi/ai-project-setup
```
Or type the two commands:
```
/plugin marketplace add itsmahmoodfathi/plugins
/plugin install ai-project-setup@itsmahmoodfathi
```
Then open a new session and say **"set up this project"**.

**On the web (claude.ai/code):** a new cloud session does not keep a plugin you installed inside another one. Add it once to your account instead: open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), add the marketplace `itsmahmoodfathi/plugins`, add **ai-project-setup**, then start a new session.

</details>

<details>
<summary><b>Codex and the ChatGPT desktop app</b></summary>

In a terminal:
```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add ai-project-setup@itsmahmoodfathi
```
Then start a new session and say **"set up this project"**.

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/ai-project-setup
```
Then start `gemini` and say **"set up this project"**.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor and other AI agents</b></summary>

With [Node.js](https://nodejs.org) installed, run this in your folder and pick your tool from the list:
```
npx skills@latest add itsmahmoodfathi/ai-project-setup
```

</details>

<details>
<summary><b>ChatGPT on the web, Gemini app, or any other chat</b></summary>

You get the method, without the automatic install.

1. Download the skill zips you want from the [latest release](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest).
2. **ChatGPT:** unzip them, create a Project, and add the `SKILL.md` files to it, plus `guided-setup.md` from the setup zip. **Gemini app** (personal account, on a computer): open **Skills**, **Create**, **Upload** and choose a zip as it is.
3. Say: **"Follow the SKILL.md that fits my request. Set up this project."**

On ChatGPT Business, Enterprise and Edu you can upload each zip as a skill instead: **Plugins**, **Skills**, **Add**, **Upload from your computer**.

</details>

## First time using Claude Code?

You do not need to know the terminal, and you do not need to create any folder first.

1. Install the [Claude app](https://claude.com/download) for Windows or Mac and sign in with a paid Claude plan.
2. **Windows only:** install [Git for Windows](https://git-scm.com/download/win), keep every default answer, then restart the Claude app.
3. Open the **Code** tab and choose any folder, for example Documents.
4. Paste the install line, answer **yes** when it asks to run a command, and open a new session when it says it is done.
5. Say **"set up this project"**. It shows a few choices, sets everything up, and tells you how to come back next time.

## Choose where it lives

The first time, say **"set up this project"** and pick what suits you. You can change it later: say **"change my setup"**.

| Your choice | Good for | What happens |
|---|---|---|
| **On my computer** | Most people with a laptop | It creates a folder and works in it |
| **In an AI project** | Web and phone | It gives you one file to add to a Claude or ChatGPT project |
| **Both** | Laptop at home, phone outside | The folder is the main copy, and the project gets the file |
| **In a private online repository** | People who already use GitHub | It saves the files there, after your yes |
| **Just try it** | A quick look | Nothing is saved |

In a folder or a repository the AI updates its files itself. In a project it gives you a new file when something changes.

## What you can say

Talk normally, in English or Arabic. These are examples, not commands.

| Say | You get | Skill |
|---|---|---|
| "set up this project" | asks up to five questions, then writes the files. Never overwrites yours | [`project-setup`](skills/project-setup/SKILL.md) |
| "wrap up" | saves what is done, what is waiting and the next task | [`project-handoff`](skills/project-handoff/SKILL.md) |
| "from now on, always ..." | puts the rule in its one place, with the reason | [`add-project-rule`](skills/add-project-rule/SKILL.md) |
| "write my project instructions" | a short text to paste once into Claude Projects, ChatGPT Projects | [`project-instructions`](skills/project-instructions/SKILL.md) |
| "make this a skill" | turns work you repeat into a skill you can call by name | [`make-project-skill`](skills/make-project-skill/SKILL.md) |
| "check my project setup" | a score out of 100, and it fixes what is safe to fix | [`project-checkup`](skills/project-checkup/SKILL.md) |

## What it writes

```
your-project/
├── AGENTS.md                 the rules, one place for each
├── CLAUDE.md                 one line that sends Claude to AGENTS.md
├── HANDOFF.md                done, waiting, next task
├── START-HERE.md             the map: what lives where
├── PROJECT-INSTRUCTIONS.md   the short text you paste once into your AI project
├── docs/DECISIONS.md         why and when each rule was made
└── .gemini/settings.json     sends Gemini CLI to AGENTS.md
```

It works for any project: code, content, research, a course, a job search, a business. You do not edit the files by hand. The AI keeps them current when you say "wrap up".

**Why it lasts:** each rule lives in one place, so two copies never disagree. Rules, state and map are separate, because they change at different speeds. And they live in your folder, not in one app's memory, so every tool can read them.

## Honest limits

- The files help only if the AI can read them. In a web chat, add them to a Project; in a tool that opens folders, it reads them itself.
- Files guide an AI, they do not force it. Keep the important approvals with you.
- Do not write passwords or private data in these files.

## Your data

Everything is plain text in your own folder. The plugin sends nothing anywhere.

## Something not working?

| You see | Do this |
|---|---|
| The skill does not start | Open a **new** session or chat. In Claude Code you can also type `/reload-plugins`. |
| `git` is not found, or cloning fails, on Windows | Install [Git for Windows](https://git-scm.com/download/win), restart the app and install again. |
| "Host key verification failed" | Tell your AI: "install it over HTTPS, the steps are in the README". |
| `python3` is not found | Windows: install Python from the Microsoft Store. Mac: run `xcode-select --install`. Or tell your AI, and it helps you. |
| Something else | [Tell me here](https://github.com/itsmahmoodfathi/ai-project-setup/issues/new/choose) which AI tool and system you use, and what you saw. |

## Update

| Tool | How |
|---|---|
| Claude app | **Plugins**, then update the plugin |
| Claude Code | `claude plugin marketplace update itsmahmoodfathi`, then `claude plugin update ai-project-setup@itsmahmoodfathi` |
| Codex | `codex plugin marketplace upgrade`, then the `codex plugin add` line again |
| Gemini CLI | `gemini extensions update ai-project-setup` |
| Copilot CLI | `copilot plugin update ai-project-setup@itsmahmoodfathi` |
| Others | `npx skills@latest update` |

The first time you use it after an update, it tells you what is new and asks only what it does not know yet. It never overwrites your files.

What changed: [CHANGELOG.md](CHANGELOG.md).

## For AI assistants

If a user gives you this link with any word like "install it", "get it", "نزّلها" or "ثبّتها", they want the plugin installed in the tool you are running in. Cloning or downloading the repository is not enough. Run the lines for your tool, in a shell:

| You are | Run |
|---|---|
| Claude Code | `claude plugin marketplace add itsmahmoodfathi/plugins` then `claude plugin install ai-project-setup@itsmahmoodfathi` |
| Codex | `codex plugin marketplace add itsmahmoodfathi/plugins` then `codex plugin add ai-project-setup@itsmahmoodfathi` |
| Gemini CLI | `gemini extensions install https://github.com/itsmahmoodfathi/ai-project-setup` |
| Copilot CLI | `copilot plugin marketplace add itsmahmoodfathi/plugins` then `copilot plugin install ai-project-setup@itsmahmoodfathi` |
| Any other agent | `npx skills@latest add itsmahmoodfathi/ai-project-setup` |

- If the marketplace is already there, update it first, then install.
- If cloning fails with "Host key verification failed", use HTTPS for that run only: put `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com:` in front of each command. Do not change the user's git or SSH settings.
- Then tell the user to open a new session, and to say "set up this project".
- Never ask for a password or token. This repository is public.

## Contributing and licence

Ideas and fixes are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Free under the [MIT licence](LICENSE). More free plugins: [itsmahmoodfathi/plugins](https://github.com/itsmahmoodfathi/plugins).
