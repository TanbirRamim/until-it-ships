<p align="center">
  <a href="https://tanbirramim.github.io/until-it-ships/"><img src="assets/top.svg" alt="The most-upvoted open issues across AI coding agents, with how many community fixes each one has" width="880"></a>
</p>

<h1 align="center">until-it-ships</h1>

<p align="center">
  <b>The most-wanted fixes for AI coding agents, and the community tools that cover them until the vendor ships one.</b><br>
  Claude Code · Codex · Gemini CLI · opencode · Copilot CLI. Rebuilt every day from GitHub.
</p>

<p align="center">
  <a href="https://tanbirramim.github.io/until-it-ships/">Browse and search</a> ·
  <a href="#use-it-from-your-agent">Use it from your agent</a> ·
  <a href="#add-a-fix">Add a fix</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

---

The top issues in these trackers each have hundreds of upvotes and a hundred-plus comments. Somewhere in that thread, someone usually posted a plugin, hook or script that works around the problem today. Finding it means scrolling past every "+1". By the time the vendor ships a real fix, nobody remembers to remove the workaround.

This repo does the scrolling for you, every day:

- **Ranked by 👍.** The open issues users want most, per agent.
- **Fixes come from the threads.** Every repo or gist recommended in the comments, with its stars, last commit and whether its own author posted it.
- **Shipped.** When an issue is closed as completed, it moves to *Shipped*, so you know you can update and drop the workaround. There's an [Atom feed](https://tanbirramim.github.io/until-it-ships/shipped.xml) for it.
- **Declined.** When it is closed as *not planned*, the workaround is the only way, and the list says so.
- **No fix yet.** The most-upvoted problems nobody has built anything for. If you're looking for something to build, start here.

## Use it from your agent

Install the skill and ask your agent *"is there a workaround for …"*. It also checks the list when it runs into a limitation of the tool it's running in. It reads [`data/lookup.json`](data/lookup.json) and never installs anything without asking you.

```bash
npx skills add TanbirRamim/until-it-ships
```

In Claude Code, as a plugin:

```text
/plugin marketplace add TanbirRamim/until-it-ships
/plugin install until-it-ships@until-it-ships
```

## The list

<!-- BEGIN INDEX -->
Tracking **105** open issues with **20,750** 👍 across 5 agents. **56** have at least one community fix; **49** have none. Updated 2026-12-24.

### Claude Code: Most-wanted open issues

| 👍 | Problem | Community fixes linked in the thread |
|---:|---|---|
| 1,255 | [\[FEATURE\] Add the ability to manage multiple Claude accounts within the Claude Desktop ap…](https://github.com/anthropics/claude-code/issues/18435) <sub>open 11 mo</sub> | [claude-multi-desktop](https://github.com/jackson-cmd/claude-multi-desktop) ★743 · [claude-account-switcher](https://github.com/SnlperStripes/claude-account-switcher) ★103 · [claude-switch](https://github.com/SaschaHeyer/claude-switch) ★73 · +29 |
| 1,214 | [Bring Back Buddy — A Consolidated Plea from the Community](https://github.com/anthropics/claude-code/issues/45596) <sub>open 8 mo</sub> | [Buddi](https://github.com/talkvalue/Buddi) ★92 · [GlimmerYourBuddy](https://github.com/reallyunintented/GlimmerYourBuddy) ★6 · [urchin-tribute](https://github.com/HyverSynclare/urchin-tribute) ★0 |
| 821 | [Bug Report: Privacy violation in User-Agent header](https://github.com/anthropics/claude-code/issues/107757) <sub>open 1 mo</sub> | [Baldanders](https://github.com/Nahuel990/Baldanders) ★27 · [aiproxy](https://github.com/cucooOnGithub/aiproxy) ★7 · [whoami-guard](https://github.com/ChrystianSchutz/whoami-guard) ★6 · +3 |
| 818 | [\[BUG\] Phone verification](https://github.com/anthropics/claude-code/issues/34229) <sub>open 9 mo</sub> | _only the vendor can fix this_ |
| 698 | [\[BUG\] Instantly hitting usage limits with Max subscription](https://github.com/anthropics/claude-code/issues/16157) <sub>open 11 mo</sub> | [claude-code-hooks](https://github.com/karanb192/claude-code-hooks) ★609 · [cc-cache-fix](https://github.com/Rangizingo/cc-cache-fix) ★551 · [claude-pace](https://github.com/Astro-Han/claude-pace) ★249 · +12 |
| 690 | [\[BUG\] Console scrolling top of history when claude add text to the console](https://github.com/anthropics/claude-code/issues/826) <sub>open 1.7 yr</sub> | [Pane](https://github.com/greenfield-inc/Pane) ★752 · [claude-chill](https://github.com/davidbeesley/claude-chill) ★550 · [quell](https://github.com/FurbySoup/quell) ★35 |
| 553 | [\[FEATURE\] Support multiple Connector accounts (same connector, different accounts) in Cla…](https://github.com/anthropics/claude-code/issues/27302) <sub>open 10 mo</sub> | [multi-gmail-mcp](https://github.com/gx-55/multi-gmail-mcp) ★19 · [crossdrive](https://github.com/vivek-gelp/crossdrive) ★2 · [multi-gmail](https://github.com/ethanliebermanjude/multi-gmail) ★0 · +2 |
| 550 | [Support for AGENTS.md and .agents/skills/, the community has been asking since August 2025](https://github.com/anthropics/claude-code/issues/31005) <sub>open 9 mo</sub> | [xcaffold](https://github.com/saero-ai/xcaffold) ★8 · [agentpkg](https://github.com/arunmm8335/agentpkg) ★1 · [kitbag](https://github.com/cargopete/kitbag) ★1 · +2 |
| 519 | [Add support for Visual Studio 2026 Integration](https://github.com/anthropics/claude-code/issues/15942) <sub>open 11 mo</sub> | [claude_code_vs](https://github.com/firish/claude_code_vs) ★111 · [cv4vs-agents](https://github.com/Corsinvest/cv4vs-agents) ★19 · [claude-code-visualstudio](https://github.com/nachum-shmilovitz-66/claude-code-visualstudio) ★9 · +2 |
| 503 | [Feature Request: India-Specific Pricing Plans (INR) for Claude & Claude Code](https://github.com/anthropics/claude-code/issues/17432) <sub>open 11 mo</sub> | _only the vendor can fix this_ |
| 477 | [\[BUG\] Claude Max plan session limits exhausted abnormally fast since March 23, 2026 (CLI…](https://github.com/anthropics/claude-code/issues/38335) <sub>open 9 mo</sub> | [cc-cache-fix](https://github.com/Rangizingo/cc-cache-fix) ★551 · [claude-code-cache-fix](https://github.com/cnighswonger/claude-code-cache-fix) ★451 · [cozempic](https://github.com/Ruya-AI/cozempic) ★432 · +14 |
| 467 | [Claude Code does not respect the XDG Base Directory specification](https://github.com/anthropics/claude-code/issues/1455) <sub>open 1.6 yr</sub> | [claude-relocate](https://github.com/nrzz/claude-relocate) ★0 |
| 448 | [\[BUG\] Claude 4.7, 4.8, 5.0, 5.5, and Fable increasingly default to repetitive rhetorical…](https://github.com/anthropics/claude-code/issues/77136) <sub>open 5 mo</sub> | [no-ai-slop](https://github.com/petergyang/no-ai-slop) ★14,384 · [yaplint](https://github.com/merchantmoh-debug/yaplint) ★7 · [low-pressure-claude-md](https://github.com/TJ11000/low-pressure-claude-md) ★1 · +2 |
| 445 | [Feature request: Connect Claude code to Claude projects](https://github.com/anthropics/claude-code/issues/2511) <sub>open 1.5 yr</sub> | _only the vendor can fix this_ |
| 378 | [\[BUG\] Claude in Chrome blocks all of amazon.com (Amazon Ads, KDP reports, product pages)…](https://github.com/anthropics/claude-code/issues/114233) <sub>open 18 d</sub> | [computer-use-mini](https://github.com/joenayer/computer-use-mini) ★8 |

…and 15 more on [the site](https://tanbirramim.github.io/until-it-ships/).

### Codex: Most-wanted open issues

| 👍 | Problem | Community fixes linked in the thread |
|---:|---|---|
| 519 | [LSP integration (auto-detect + auto-install) for Codex CLI](https://github.com/openai/codex/issues/8745) <sub>open 11 mo</sub> | [codanna](https://github.com/bartolli/codanna) ★770 · [rust-lsp-plugin](https://github.com/fedemagnani/rust-lsp-plugin) ★11 · [symbolhop](https://github.com/stanczykwyatt/symbolhop) ★3 · +3 |
| 516 | [Please make "/undo" back](https://github.com/openai/codex/issues/9203) <sub>open 11 mo</sub> | [deja-vu](https://github.com/vshulcz/deja-vu) ★1,980 · [unwreck](https://github.com/ayushdoesdev/unwreck) ★3 · [mulligan](https://github.com/stanczykwyatt/mulligan) ★2 · +8 |
| 399 | [Codex Desktop for macOS repeatedly triggers `syspolicyd` / `trustd` CPU and memory runaway](https://github.com/openai/codex/issues/25719) <sub>open 6 mo</sub> | [codex-guard](https://github.com/celesticlabs/codex-guard) ★1 |
| 262 | [December 2026 usage limits: preserve access to ChatGPT High and Codex/Work on Plus](https://github.com/openai/codex/issues/58530) <sub>open 1 mo</sub> | _only the vendor can fix this_ |
| 247 | [IDE-integrated diff / approval](https://github.com/openai/codex/issues/2998) <sub>open 1.3 yr</sub> | [DiffTracker](https://github.com/TinyTigerPan/DiffTracker) ★13 · [Codex-VSCode-Diff](https://github.com/codetin/Codex-VSCode-Diff) ★0 |
| 248 | [Voice transcription for IDE extension](https://github.com/openai/codex/issues/3000) <sub>open 1.3 yr</sub> | [MyVoiceTyping](https://github.com/botaruibo/MyVoiceTyping) ★16 · [mywhisper](https://github.com/phplego/mywhisper) ★2 |
| 236 | [CLI: Add /rewind checkpoint restore that reverts both chat context and Codex-applied code…](https://github.com/openai/codex/issues/11626) <sub>open 10 mo</sub> | [deja-vu](https://github.com/vshulcz/deja-vu) ★1,980 · [codex-rewind](https://github.com/extracurricular-ai/codex-rewind) ★59 · [unwreck](https://github.com/ayushdoesdev/unwreck) ★3 · +5 |
| 230 | [Add setting to disable the auto-resolve in 60 seconds for questions](https://github.com/openai/codex/issues/28969) <sub>open 6 mo</sub> | [codex-question-timeout-patcher](https://github.com/cstelmach/codex-question-timeout-patcher) ★2 · [codex](https://github.com/gergo-hortobagyi/codex) ★0 · [codex-cdp-guard](https://github.com/nannb666/codex-cdp-guard) ★0 |
| 215 | [Support standalone Windows installer (`codex-setup.exe`)](https://github.com/openai/codex/issues/13993) <sub>open 9 mo</sub> | [codex-app-mirror](https://github.com/Wangnov/codex-app-mirror) ★4,661 · [Codex-App-Manager](https://github.com/Wangnov/Codex-App-Manager) ★813 · [codex-windows-updater](https://github.com/vaportail/codex-windows-updater) ★66 |
| 204 | [Play a sound when Codex finishes a prompt / task](https://github.com/openai/codex/issues/3962) <sub>open 1.3 yr</sub> | [agent-notifications](https://github.com/777genius/agent-notifications) ★847 · [anotifier-for-claude-codex-cursor](https://github.com/DevinoSolutions/anotifier-for-claude-codex-cursor) ★38 · [agent-notify](https://github.com/paultendo/agent-notify) ★17 · +5 |
| 199 | [PDF support](https://github.com/openai/codex/issues/1797) <sub>open 1.4 yr</sub> | _none yet_ |
| 199 | [CLI: make `daemon_auto_start` opt-in — a persistent, self-updating background daemon shou…](https://github.com/openai/codex/issues/48195) <sub>open 2 mo</sub> | _none yet_ |
| 178 | [Make the temporary removal of the 5-hour usage limit permanent](https://github.com/openai/codex/issues/34035) <sub>open 5 mo</sub> | _only the vendor can fix this_ |
| 161 | [Scope Codex VS Code chats to the current workspace/project](https://github.com/openai/codex/issues/25319) <sub>open 6 mo</sub> | [codex-project-chats](https://github.com/cixiangtao/codex-project-chats) ★1 · [codex-sessions-workspace-patch-kit](https://github.com/Efs-O/codex-sessions-workspace-patch-kit) ★0 · [codex-project-history](https://github.com/aijoe1/codex-project-history) ★0 · +1 |
| 153 | [Search @ cannot search from directories excluded by .gitignore](https://github.com/openai/codex/issues/2952) <sub>open 1.3 yr</sub> | [git-layer](https://github.com/aungsiminhtet/git-layer) ★14 |

…and 15 more on [the site](https://tanbirramim.github.io/until-it-ships/).

### Gemini CLI: Most-wanted open issues

| 👍 | Problem | Community fixes linked in the thread |
|---:|---|---|
| 110 | [Add gemini-3.1-pro-preview](https://github.com/google-gemini/gemini-cli/issues/19532) <sub>open 10 mo</sub> | _only the vendor can fix this_ |
| 50 | [\[Agents\] Post V1.0 Work](https://github.com/google-gemini/gemini-cli/issues/3132) <sub>open 1.5 yr</sub> | _only the vendor can fix this_ |
| 17 | [`GEMINI.md` instructions are ignored](https://github.com/google-gemini/gemini-cli/issues/13852) <sub>open 1.1 yr</sub> | [driftcheck](https://github.com/kumar-miskin/driftcheck) ★0 |
| 15 | [Audio input instead of typing](https://github.com/google-gemini/gemini-cli/issues/1982) <sub>open 1.5 yr</sub> | [voicemode](https://github.com/mbailey/voicemode) ★1,539 · [Talk_MCP_for_Gemini_CLI](https://github.com/automateyournetwork/Talk_MCP_for_Gemini_CLI) ★9 · [GeminiCLI_Slash_Talk](https://github.com/automateyournetwork/GeminiCLI_Slash_Talk) ★6 |
| 16 | [GSoC Behavioral evals, Quality, and the OSS Community](https://github.com/google-gemini/gemini-cli/issues/23331) <sub>open 9 mo</sub> | [agentize](https://github.com/Synthesys-Lab/agentize) ★56 · [gemini-cli](https://github.com/Aaxhirrr/gemini-cli) ★1 · [gemini-cli-eval-toolkit](https://github.com/krishdef7/gemini-cli-eval-toolkit) ★0 · +4 |
| 16 | ["Workspace/.gemini/policies/*.toml are not taking effect."](https://github.com/google-gemini/gemini-cli/issues/18186) <sub>open 10 mo</sub> | [gemini-cli-headless](https://github.com/jarek108/gemini-cli-headless) ★5 |
| 14 | [Long-Context & Complex Reasoning Coding Evaluation Dataset](https://github.com/google-gemini/gemini-cli/issues/23316) <sub>open 9 mo</sub> | [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) ★10,842 · [agent-skills](https://github.com/kambleakash0/agent-skills) ★11 · [CosmicFish](https://github.com/MistyozAI/CosmicFish) ★3 · +15 |
| 12 | [Gemini CLI File Access Issues](https://github.com/google-gemini/gemini-cli/issues/2539) <sub>open 1.5 yr</sub> | _none yet_ |

### opencode: Most-wanted open issues

| 👍 | Problem | Community fixes linked in the thread |
|---:|---|---|
| 167 | [\[FEATURE\]:Official - OpenCode VS Code extension](https://github.com/anomalyco/opencode/issues/11176) <sub>open 10 mo</sub> | [openchamber](https://github.com/openchamber/openchamber) ★13,995 · [opencode-copilot-chat](https://github.com/ltmoerdani/opencode-copilot-chat) ★220 · [opencode-sidecar](https://github.com/Cadogy/opencode-sidecar) ★8 · +2 |
| 72 | [\[FEATURE\]: "Auto mode" LLM model classifier auto-approval for permissions](https://github.com/anomalyco/opencode/issues/37564) <sub>open 5 mo</sub> | [opencode-decisions](https://github.com/atvari-eu/opencode-decisions) ★11 |
| 65 | [V2: port LSP and formatter services](https://github.com/anomalyco/opencode/issues/38528) <sub>open 5 mo</sub> | [skills](https://github.com/AlexeyShirshov/skills) ★15 · [opencode-lsp-reborn](https://github.com/dhaern/opencode-lsp-reborn) ★4 |
| 55 | [\[FEATURE\]: Restore the legacy UI with the persistent left sidebar as an option](https://github.com/anomalyco/opencode/issues/48882) <sub>open 3 mo</sub> | [opencode-legacy-patch](https://github.com/valledemena/opencode-legacy-patch) ★2 |
| 47 | [\[FEATURE\]:\[v2\] add no password flag for "opencode2 serve"](https://github.com/anomalyco/opencode/issues/43039) <sub>open 4 mo</sub> | _none yet_ |
| 47 | [\[FEATURE\]: Setting to limit max number of parallel subagents](https://github.com/anomalyco/opencode/issues/27110) <sub>open 7 mo</sub> | [opencode-subagent-cap](https://github.com/nightlab-agent/opencode-subagent-cap) ★0 |
| 37 | [Free tier issues: read this first, then post your report here](https://github.com/anomalyco/opencode/issues/59387) <sub>open 1 mo</sub> | _only the vendor can fix this_ |
| 36 | [Payment Declined After 3 Months Despite No Issue With Card or Bank](https://github.com/anomalyco/opencode/issues/45278) <sub>open 3 mo</sub> | _only the vendor can fix this_ |
| 31 | [Message timestamp option is missing in OpenCode CLI v2.0.8](https://github.com/anomalyco/opencode/issues/49742) <sub>open 3 mo</sub> | [opencode TUI plugin: session timestamp footer (▲ last message / ▼ last activity)](https://gist.github.com/imkean/b81e47aa56a6c41c85a3556c221e89b6) |
| 31 | [\[FEATURE\]: Auto-sync projects in web UI from server](https://github.com/anomalyco/opencode/issues/13626) <sub>open 10 mo</sub> | _none yet_ |
| 30 | [\[FEATURE\]: ability to revert/fork from the ai message, not only from the user's](https://github.com/anomalyco/opencode/issues/8689) <sub>open 11 mo</sub> | [opencode-question-undo](https://github.com/yuru-komono/opencode-question-undo) ★0 |
| 29 | [\[FEATURE\]: Add "Retry Now" button to skip rate limit retry countdown](https://github.com/anomalyco/opencode/issues/15988) <sub>open 9 mo</sub> | [opencode_retrypush](https://github.com/aleks-spv/opencode_retrypush) ★3 · [Opencode retry plugin](https://gist.github.com/Trung0246/4a68066d44fba4a2eb145f804007b48e) |
| 28 | [\[FEATURE\]: GitHub Copilot Fusion support (Standard / High / Max tiers)](https://github.com/anomalyco/opencode/issues/63300) <sub>open 1 mo</sub> | _only the vendor can fix this_ |
| 28 | [\[FEATURE\]: Built-in Antigravity provider over the `antigravity-acp` runtime](https://github.com/anomalyco/opencode/issues/65419) <sub>open 1 mo</sub> | _only the vendor can fix this_ |
| 27 | [desktop: permission prompt hides "Allow once" behind a dropdown, steering users toward "A…](https://github.com/anomalyco/opencode/issues/72109) <sub>open 6 d</sub> | _none yet_ |

…and 2 more on [the site](https://tanbirramim.github.io/until-it-ships/).

### Copilot CLI: Most-wanted open issues

| 👍 | Problem | Community fixes linked in the thread |
|---:|---|---|
| 80 | ["Copilot Requests" permission for fine-grained tokens should be visible for org-owned tok…](https://github.com/github/copilot-cli/issues/223) <sub>open 1.2 yr</sub> | _only the vendor can fix this_ |
| 75 | [Bring back the GitHub Copilot in the CLI commands to not break workflows](https://github.com/github/copilot-cli/issues/53) <sub>open 1.2 yr</sub> | [mistral-vibe](https://github.com/mistralai/mistral-vibe) ★5,727 · [shell-ai](https://github.com/ricklamers/shell-ai) ★1,159 · [zsh-github-copilot](https://github.com/loiccoyle/zsh-github-copilot) ★149 · +1 |
| 68 | [Open Source?](https://github.com/github/copilot-cli/issues/83) <sub>open 1.2 yr</sub> | _only the vendor can fix this_ |
| 49 | [Allow users to configure submit key (e.g., Ctrl+Enter) to prevent accidental submission w…](https://github.com/github/copilot-cli/issues/1972) <sub>open 9 mo</sub> | _none yet_ |
| 44 | [Globally configurable allowed tools](https://github.com/github/copilot-cli/issues/179) <sub>open 1.2 yr</sub> | _none yet_ |
| 39 | [Feature request: Built-in git worktree lifecycle management](https://github.com/github/copilot-cli/issues/1613) <sub>open 10 mo</sub> | [claude-worktree-hooks](https://github.com/tfriedel/claude-worktree-hooks) ★29 |
| 37 | [Allow users to cancel or remove enqueued messages before they are executed](https://github.com/github/copilot-cli/issues/1857) <sub>open 9 mo</sub> | _none yet_ |
| 35 | [Allow /model to switch between multiple models, including BYOK/local providers, in one se…](https://github.com/github/copilot-cli/issues/3709) <sub>open 6 mo</sub> | _none yet_ |
| 33 | [Feature Request: Built-in PDF Reading Support](https://github.com/github/copilot-cli/issues/443) <sub>open 1.1 yr</sub> | _none yet_ |
| 32 | [Per-Mode Model Configuration via `Shift+Tab`](https://github.com/github/copilot-cli/issues/1367) <sub>open 10 mo</sub> | _none yet_ |
| 31 | [Chinese Zhuyin IME preedit text accumulates in the lower-right corner on macOS](https://github.com/github/copilot-cli/issues/3502) <sub>open 7 mo</sub> | _none yet_ |
| 31 | [Add slash command '/tools' to list all tools available](https://github.com/github/copilot-cli/issues/407) <sub>open 1.2 yr</sub> | _none yet_ |
| 30 | [Feature Request: Tool whitelist for Interactive Mode](https://github.com/github/copilot-cli/issues/1973) <sub>open 9 mo</sub> | _none yet_ |
| 30 | [Option for 1-hour prompt cache TTL for Claude models (5-minute cache expires during norma…](https://github.com/github/copilot-cli/issues/5220) <sub>open 2 mo</sub> | _none yet_ |
| 29 | [Feature Request: Add awaitingUserInput hook type](https://github.com/github/copilot-cli/issues/1128) <sub>open 11 mo</sub> | _none yet_ |

…and 5 more on [the site](https://tanbirramim.github.io/until-it-ships/).

### Shipped recently: you may not need the workaround any more

Closed as completed in the last 45 days. Check the changelog, then remove the workaround.

| 👍 | Agent | Problem | Closed |
|---:|---|---|---|
| 787 | Claude Code | [\[FEATURE\] Multi-account switching in Claude Mobile app without shared email](https://github.com/anthropics/claude-code/issues/36151) | 2026-11-28 |
| 297 | Claude Code | [FEATURE: Multi-window support in Claude Code Desktop](https://github.com/anthropics/claude-code/issues/30154) | 2026-12-20 |
| 221 | Codex | [Customizable status line](https://github.com/openai/codex/issues/17827) | 2026-11-21 |
| 147 | Claude Code | [\[FEATURE\] Desktop app: option to make Enter insert a newline and Ctrl+Enter submit in the…](https://github.com/anthropics/claude-code/issues/89673) | 2026-11-27 |
| 144 | Claude Code | [Claude Code cannot connect to GitHub's remote MCP server using OAuth authentication](https://github.com/anthropics/claude-code/issues/3433) | 2026-11-29 |
| 121 | Claude Code | [Feature request: a supported way to disable the agent_summary spinner (22.7% of requests,…](https://github.com/anthropics/claude-code/issues/86879) | 2026-11-09 |
| 109 | Codex | [Support multi-line status line](https://github.com/openai/codex/issues/21653) | 2026-11-21 |
| 95 | Claude Code | [\[BUG\] Edit preview/diff not showing in VSCode extension UI when confirming changes](https://github.com/anthropics/claude-code/issues/8660) | 2026-12-04 |
| 94 | Claude Code | [\[FEATURE\] VS Code extension: Stream bash command output in real-time](https://github.com/anthropics/claude-code/issues/14280) | 2026-11-28 |
| 86 | Codex | [UI doesn't start in VS Code extension 26.51021.22027](https://github.com/openai/codex/issues/56655) | 2026-11-11 |
| 79 | Claude Code | [\[FEATURE\] Allow Claude to Write/Update Project Files](https://github.com/anthropics/claude-code/issues/16550) | 2026-11-29 |
| 77 | Claude Code | [\[FEATURE\] Show active model and thinking mode indicators in the VS Code extension panel](https://github.com/anthropics/claude-code/issues/28986) | 2026-11-28 |

### Declined upstream: the workaround is the only way

Closed as *not planned* in the last 120 days.

| 👍 | Agent | Problem | Community fixes linked in the thread |
|---:|---|---|---|
| 547 | Codex | [Told to reboot a server, it destroyed systemd, destroyed containers, ran random…](https://github.com/openai/codex/issues/59060) | [ai-agents-sandbox](https://github.com/val4oss/ai-agents-sandbox) ★18 |
| 250 | opencode | [Auto-discover models from OpenAI-compatible provider endpoints](https://github.com/anomalyco/opencode/issues/6231) | [opencode-models-discovery](https://github.com/yuhp/opencode-models-discovery) ★251 · [opencode-lmstudio](https://github.com/agustif/opencode-lmstudio) ★157 · +5 |
| 195 | opencode | [Support for Cursor?](https://github.com/anomalyco/opencode/issues/2072) | [opencode-cursor](https://github.com/Nomadcxx/opencode-cursor) ★729 · [opencode-cursor-auth](https://github.com/POSO-PocketSolutions/opencode-cursor-auth) ★121 · +3 |
| 190 | opencode | [\[FEATURE\]: vim motions in input box](https://github.com/anomalyco/opencode/issues/1764) | [opencode.nvim](https://github.com/nickjvandyke/opencode.nvim) ★3,955 · [opencode.nvim](https://github.com/sudo-tee/opencode.nvim) ★995 · +1 |
| 168 | Codex | [Support 1M token context for GPT-5.5 in Codex](https://github.com/openai/codex/issues/19464) | _none yet_ |
| 140 | opencode | [Copy To Clipboard is not working](https://github.com/anomalyco/opencode/issues/4283) | _none yet_ |
| 122 | opencode | [\[FEATURE\]: Native Model Fallback / Failover Support](https://github.com/anomalyco/opencode/issues/7602) | [opencode-fallback](https://github.com/youngbinkim0/opencode-fallback) ★62 · [swobu](https://github.com/swobuforge/swobu) ★21 |
| 120 | opencode | [\[FEATURE\]: Add /skills command to list and quick-invoke skills](https://github.com/anomalyco/opencode/issues/7846) | _none yet_ |
| 86 | Codex | [Turn off whimsy effect (astra stars) by default](https://github.com/openai/codex/issues/44561) | _none yet_ |
| 83 | opencode | [\[FEATURE\]: VS Code Integration for Reviewing OpenCode Code Changes (Diff Previe…](https://github.com/anomalyco/opencode/issues/8003) | [hunkwise](https://github.com/molon/hunkwise) ★100 · [diffpane](https://github.com/Astro-Han/diffpane) ★43 · +2 |

### Wanted, with no fix yet

The most-upvoted open issues where nobody has linked a tool. If you build one, post it in the issue: it shows up here the next day.

| 👍 | Agent | Problem |
|---:|---|---|
| 298 | Claude Code | [\[BUG\] In-progress Call causes Screen Flickering](https://github.com/anthropics/claude-code/issues/769) |
| 199 | Codex | [PDF support](https://github.com/openai/codex/issues/1797) |
| 199 | Codex | [CLI: make `daemon_auto_start` opt-in — a persistent, self-updating background daemon shouldn't be t…](https://github.com/openai/codex/issues/48195) |
| 193 | Claude Code | [\[FEATURE\] Menu Bar Only Mode (Hide Dock Icon Option)](https://github.com/anthropics/claude-code/issues/16082) |
| 131 | Codex | [Control over auto-compaction parameters](https://github.com/openai/codex/issues/4106) |
| 118 | Codex | [Feature request: support multiple named accounts per app/connector](https://github.com/openai/codex/issues/20500) |
| 98 | Codex | [Prevent Configuration Pollution: Separate `projects.xxxx.trusted_level` from `config.toml`](https://github.com/openai/codex/issues/14601) |
| 97 | Codex | [Feature Request: Native Azure DevOps (Azure Repos) Integration for Codex](https://github.com/openai/codex/issues/10665) |
| 89 | Codex | [Feature Request: Allow users to completely disable Pets and remove the "Show Pet" menu entry](https://github.com/openai/codex/issues/34349) |
| 49 | Copilot CLI | [Allow users to configure submit key (e.g., Ctrl+Enter) to prevent accidental submission with IME in…](https://github.com/github/copilot-cli/issues/1972) |
<!-- END INDEX -->

## Add a fix

Fixes are picked up from the issue threads automatically. The best way to add yours is to **post it in the issue** with a sentence on what it does. It appears here after the next daily run.

Missed one? [Suggest a fix](https://github.com/TanbirRamim/until-it-ships/issues/new?template=suggest-a-fix.yml). Something listed is spam or unrelated? [Report it](https://github.com/TanbirRamim/until-it-ships/issues/new?template=report-noise.yml). Or open a pull request against [`data/curated.json`](data/curated.json):

```json
{
  "hide": ["owner/unrelated-repo"],
  "issues": {
    "anthropics/claude-code#18170": { "pin": ["owner/the-fix"], "note": "One line of context." }
  }
}
```

### Listed? Add the badge

```markdown
[![Listed on until-it-ships](https://img.shields.io/badge/listed%20on-until--it--ships-1d1d1b)](https://tanbirramim.github.io/until-it-ships/)
```

## How it works

[`scripts/build.py`](scripts/build.py) runs daily in [GitHub Actions](.github/workflows/update.yml). It uses only the Python standard library and the GitHub REST API.

1. For each agent in [`data/sources.json`](data/sources.json), it takes the open issues with the most 👍 (at least 25).
2. It reads every comment and keeps links to GitHub repos and gists that the comment recommends: "I built", "workaround", "until this ships", a plugin, a hook and so on. Links to other issues, PRs and commits are ignored, and so is the vendor's own org.
3. It looks up each repo's stars, last push, license and archive state.
4. Large general projects (40k+ stars) count only when their own author or a curator puts them forward. A repo whose author posts it in six or more issues stays in the data but is left out of the tables.
5. It renders this README, the [site](https://tanbirramim.github.io/until-it-ships/), [`assets/top.svg`](assets/top.svg) and [`data/lookup.json`](data/lookup.json).

Comments are re-read only when a thread changes, so a daily run fits in the Actions token's rate limit.

Run it yourself:

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build.py
python3 scripts/build.py --render     # re-render from data/index.json, no network
python3 -m unittest discover tests
```

## Read before you install anything

Nothing listed here is tested or endorsed by this repo. Stars are not a security review. Many of these tools run as hooks inside your agent, with your files and credentials in reach. Read the code, pin a version, and prefer tools whose author answers in the thread.

## License

[MIT](LICENSE). The issue titles and links belong to their trackers; the list only points at them.
