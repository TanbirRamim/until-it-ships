<p align="center">
  <a href="https://tanbirramim.github.io/until-it-ships/"><img src="assets/top.svg" alt="各个 AI 编程智能体中呼声最高的未解决问题，以及每个问题已有的社区修复数量" width="880"></a>
</p>

<h1 align="center">until-it-ships</h1>

<p align="center">
  <b>AI 编程智能体里大家最想要的修复，以及在官方上线之前能顶上的社区工具。</b><br>
  Claude Code · Codex · Gemini CLI · opencode · Copilot CLI。每天从 GitHub 自动更新。
</p>

<p align="center">
  <a href="https://tanbirramim.github.io/until-it-ships/">浏览和搜索</a> ·
  <a href="#在智能体里使用">在智能体里使用</a> ·
  <a href="#添加修复">添加修复</a> ·
  <a href="README.md">English</a>
</p>

---

这些项目的热门 issue 往往有几百个赞、上百条评论。讨论串里通常有人贴出了一个插件、hook 或脚本，今天就能绕过这个问题，但你得翻过所有的“+1”才能找到它。等官方真的修好了，也没人记得把变通方案删掉。

这个仓库每天替你翻一遍：

- **按 👍 排序**：每个智能体里用户最想要的未解决问题。
- **修复来自讨论串**：评论里推荐的每个仓库或 gist，附上星数、最后提交时间，以及是否由作者本人发布。
- **已上线**：issue 以“已完成”关闭后会移到这里，你就知道可以升级并删掉变通方案了。
- **不计划修复**：以“不计划”关闭的 issue，变通方案是唯一的办法。
- **还没有修复**：高票但还没人做工具的问题。想找点东西来做，可以从这里开始。

## 在智能体里使用

安装这个 skill，然后问你的智能体“有没有绕过……的办法”。它遇到所在工具的限制时也会来查这个列表。它读取 [`data/lookup.json`](data/lookup.json)，不经你同意不会安装任何东西。

```bash
npx skills add TanbirRamim/until-it-ships
```

在 Claude Code 里作为插件安装：

```text
/plugin marketplace add TanbirRamim/until-it-ships
/plugin install until-it-ships@until-it-ships
```

## 列表

<!-- BEGIN INDEX -->
正在跟踪 5 个编程智能体的 **105** 个未解决问题，共 **20,753** 个 👍。其中 **56** 个至少有一个社区修复，**49** 个还没有。更新于 2026-12-24。

### Claude Code: 呼声最高的未解决问题

| 👍 | 问题 | 讨论串里的社区修复 |
|---:|---|---|
| 1,257 | [\[FEATURE\] Add the ability to manage multiple Claude accounts within the Claude Desktop ap…](https://github.com/anthropics/claude-code/issues/18435) <sub>已开放 11 个月</sub> | [claude-multi-desktop](https://github.com/jackson-cmd/claude-multi-desktop) ★743 · [claude-account-switcher](https://github.com/SnlperStripes/claude-account-switcher) ★103 · [claude-switch](https://github.com/SaschaHeyer/claude-switch) ★73 · +29 |
| 1,214 | [Bring Back Buddy — A Consolidated Plea from the Community](https://github.com/anthropics/claude-code/issues/45596) <sub>已开放 8 个月</sub> | [Buddi](https://github.com/talkvalue/Buddi) ★92 · [GlimmerYourBuddy](https://github.com/reallyunintented/GlimmerYourBuddy) ★6 · [urchin-tribute](https://github.com/HyverSynclare/urchin-tribute) ★0 |
| 821 | [Bug Report: Privacy violation in User-Agent header](https://github.com/anthropics/claude-code/issues/107757) <sub>已开放 1 个月</sub> | [Baldanders](https://github.com/Nahuel990/Baldanders) ★27 · [aiproxy](https://github.com/cucooOnGithub/aiproxy) ★7 · [whoami-guard](https://github.com/ChrystianSchutz/whoami-guard) ★6 · +3 |
| 818 | [\[BUG\] Phone verification](https://github.com/anthropics/claude-code/issues/34229) <sub>已开放 9 个月</sub> | _只有官方能解决_ |
| 698 | [\[BUG\] Instantly hitting usage limits with Max subscription](https://github.com/anthropics/claude-code/issues/16157) <sub>已开放 11 个月</sub> | [claude-code-hooks](https://github.com/karanb192/claude-code-hooks) ★609 · [cc-cache-fix](https://github.com/Rangizingo/cc-cache-fix) ★551 · [claude-pace](https://github.com/Astro-Han/claude-pace) ★249 · +12 |
| 690 | [\[BUG\] Console scrolling top of history when claude add text to the console](https://github.com/anthropics/claude-code/issues/826) <sub>已开放 1.7 年</sub> | [Pane](https://github.com/greenfield-inc/Pane) ★752 · [claude-chill](https://github.com/davidbeesley/claude-chill) ★550 · [quell](https://github.com/FurbySoup/quell) ★35 |
| 553 | [\[FEATURE\] Support multiple Connector accounts (same connector, different accounts) in Cla…](https://github.com/anthropics/claude-code/issues/27302) <sub>已开放 10 个月</sub> | [multi-gmail-mcp](https://github.com/gx-55/multi-gmail-mcp) ★19 · [crossdrive](https://github.com/vivek-gelp/crossdrive) ★2 · [multi-gmail](https://github.com/ethanliebermanjude/multi-gmail) ★0 · +2 |
| 550 | [Support for AGENTS.md and .agents/skills/, the community has been asking since August 2025](https://github.com/anthropics/claude-code/issues/31005) <sub>已开放 9 个月</sub> | [xcaffold](https://github.com/saero-ai/xcaffold) ★8 · [agentpkg](https://github.com/arunmm8335/agentpkg) ★1 · [kitbag](https://github.com/cargopete/kitbag) ★1 · +2 |
| 519 | [Add support for Visual Studio 2026 Integration](https://github.com/anthropics/claude-code/issues/15942) <sub>已开放 11 个月</sub> | [claude_code_vs](https://github.com/firish/claude_code_vs) ★111 · [cv4vs-agents](https://github.com/Corsinvest/cv4vs-agents) ★19 · [claude-code-visualstudio](https://github.com/nachum-shmilovitz-66/claude-code-visualstudio) ★9 · +2 |
| 503 | [Feature Request: India-Specific Pricing Plans (INR) for Claude & Claude Code](https://github.com/anthropics/claude-code/issues/17432) <sub>已开放 11 个月</sub> | _只有官方能解决_ |
| 477 | [\[BUG\] Claude Max plan session limits exhausted abnormally fast since March 23, 2026 (CLI…](https://github.com/anthropics/claude-code/issues/38335) <sub>已开放 9 个月</sub> | [cc-cache-fix](https://github.com/Rangizingo/cc-cache-fix) ★551 · [claude-code-cache-fix](https://github.com/cnighswonger/claude-code-cache-fix) ★451 · [cozempic](https://github.com/Ruya-AI/cozempic) ★432 · +14 |
| 467 | [Claude Code does not respect the XDG Base Directory specification](https://github.com/anthropics/claude-code/issues/1455) <sub>已开放 1.6 年</sub> | [claude-relocate](https://github.com/nrzz/claude-relocate) ★0 |
| 448 | [\[BUG\] Claude 4.7, 4.8, 5.0, 5.5, and Fable increasingly default to repetitive rhetorical…](https://github.com/anthropics/claude-code/issues/77136) <sub>已开放 5 个月</sub> | [no-ai-slop](https://github.com/petergyang/no-ai-slop) ★14,384 · [yaplint](https://github.com/merchantmoh-debug/yaplint) ★7 · [low-pressure-claude-md](https://github.com/TJ11000/low-pressure-claude-md) ★1 · +2 |
| 445 | [Feature request: Connect Claude code to Claude projects](https://github.com/anthropics/claude-code/issues/2511) <sub>已开放 1.5 年</sub> | _只有官方能解决_ |
| 378 | [\[BUG\] Claude in Chrome blocks all of amazon.com (Amazon Ads, KDP reports, product pages)…](https://github.com/anthropics/claude-code/issues/114233) <sub>已开放 18 天</sub> | [computer-use-mini](https://github.com/joenayer/computer-use-mini) ★8 |

……另有 15 个，见[网站](https://tanbirramim.github.io/until-it-ships/)。

### Codex: 呼声最高的未解决问题

| 👍 | 问题 | 讨论串里的社区修复 |
|---:|---|---|
| 519 | [LSP integration (auto-detect + auto-install) for Codex CLI](https://github.com/openai/codex/issues/8745) <sub>已开放 11 个月</sub> | [codanna](https://github.com/bartolli/codanna) ★770 · [rust-lsp-plugin](https://github.com/fedemagnani/rust-lsp-plugin) ★11 · [symbolhop](https://github.com/stanczykwyatt/symbolhop) ★3 · +3 |
| 516 | [Please make "/undo" back](https://github.com/openai/codex/issues/9203) <sub>已开放 11 个月</sub> | [deja-vu](https://github.com/vshulcz/deja-vu) ★1,980 · [unwreck](https://github.com/ayushdoesdev/unwreck) ★3 · [mulligan](https://github.com/stanczykwyatt/mulligan) ★2 · +8 |
| 399 | [Codex Desktop for macOS repeatedly triggers `syspolicyd` / `trustd` CPU and memory runaway](https://github.com/openai/codex/issues/25719) <sub>已开放 6 个月</sub> | [codex-guard](https://github.com/celesticlabs/codex-guard) ★1 |
| 262 | [December 2026 usage limits: preserve access to ChatGPT High and Codex/Work on Plus](https://github.com/openai/codex/issues/58530) <sub>已开放 1 个月</sub> | _只有官方能解决_ |
| 247 | [IDE-integrated diff / approval](https://github.com/openai/codex/issues/2998) <sub>已开放 1.3 年</sub> | [DiffTracker](https://github.com/TinyTigerPan/DiffTracker) ★13 · [Codex-VSCode-Diff](https://github.com/codetin/Codex-VSCode-Diff) ★0 |
| 248 | [Voice transcription for IDE extension](https://github.com/openai/codex/issues/3000) <sub>已开放 1.3 年</sub> | [MyVoiceTyping](https://github.com/botaruibo/MyVoiceTyping) ★16 · [mywhisper](https://github.com/phplego/mywhisper) ★2 |
| 236 | [CLI: Add /rewind checkpoint restore that reverts both chat context and Codex-applied code…](https://github.com/openai/codex/issues/11626) <sub>已开放 10 个月</sub> | [deja-vu](https://github.com/vshulcz/deja-vu) ★1,980 · [codex-rewind](https://github.com/extracurricular-ai/codex-rewind) ★59 · [unwreck](https://github.com/ayushdoesdev/unwreck) ★3 · +5 |
| 230 | [Add setting to disable the auto-resolve in 60 seconds for questions](https://github.com/openai/codex/issues/28969) <sub>已开放 6 个月</sub> | [codex-question-timeout-patcher](https://github.com/cstelmach/codex-question-timeout-patcher) ★2 · [codex](https://github.com/gergo-hortobagyi/codex) ★0 · [codex-cdp-guard](https://github.com/nannb666/codex-cdp-guard) ★0 |
| 215 | [Support standalone Windows installer (`codex-setup.exe`)](https://github.com/openai/codex/issues/13993) <sub>已开放 9 个月</sub> | [codex-app-mirror](https://github.com/Wangnov/codex-app-mirror) ★4,661 · [Codex-App-Manager](https://github.com/Wangnov/Codex-App-Manager) ★813 · [codex-windows-updater](https://github.com/vaportail/codex-windows-updater) ★66 |
| 204 | [Play a sound when Codex finishes a prompt / task](https://github.com/openai/codex/issues/3962) <sub>已开放 1.3 年</sub> | [agent-notifications](https://github.com/777genius/agent-notifications) ★847 · [anotifier-for-claude-codex-cursor](https://github.com/DevinoSolutions/anotifier-for-claude-codex-cursor) ★38 · [agent-notify](https://github.com/paultendo/agent-notify) ★17 · +5 |
| 199 | [PDF support](https://github.com/openai/codex/issues/1797) <sub>已开放 1.4 年</sub> | _暂无_ |
| 199 | [CLI: make `daemon_auto_start` opt-in — a persistent, self-updating background daemon shou…](https://github.com/openai/codex/issues/48195) <sub>已开放 2 个月</sub> | _暂无_ |
| 178 | [Make the temporary removal of the 5-hour usage limit permanent](https://github.com/openai/codex/issues/34035) <sub>已开放 5 个月</sub> | _只有官方能解决_ |
| 161 | [Scope Codex VS Code chats to the current workspace/project](https://github.com/openai/codex/issues/25319) <sub>已开放 6 个月</sub> | [codex-project-chats](https://github.com/cixiangtao/codex-project-chats) ★1 · [codex-sessions-workspace-patch-kit](https://github.com/Efs-O/codex-sessions-workspace-patch-kit) ★0 · [codex-project-history](https://github.com/aijoe1/codex-project-history) ★0 · +1 |
| 153 | [Search @ cannot search from directories excluded by .gitignore](https://github.com/openai/codex/issues/2952) <sub>已开放 1.3 年</sub> | [git-layer](https://github.com/aungsiminhtet/git-layer) ★14 |

……另有 15 个，见[网站](https://tanbirramim.github.io/until-it-ships/)。

### Gemini CLI: 呼声最高的未解决问题

| 👍 | 问题 | 讨论串里的社区修复 |
|---:|---|---|
| 110 | [Add gemini-3.1-pro-preview](https://github.com/google-gemini/gemini-cli/issues/19532) <sub>已开放 10 个月</sub> | _只有官方能解决_ |
| 50 | [\[Agents\] Post V1.0 Work](https://github.com/google-gemini/gemini-cli/issues/3132) <sub>已开放 1.5 年</sub> | _只有官方能解决_ |
| 17 | [`GEMINI.md` instructions are ignored](https://github.com/google-gemini/gemini-cli/issues/13852) <sub>已开放 1.1 年</sub> | [driftcheck](https://github.com/kumar-miskin/driftcheck) ★0 |
| 15 | [Audio input instead of typing](https://github.com/google-gemini/gemini-cli/issues/1982) <sub>已开放 1.5 年</sub> | [voicemode](https://github.com/mbailey/voicemode) ★1,539 · [Talk_MCP_for_Gemini_CLI](https://github.com/automateyournetwork/Talk_MCP_for_Gemini_CLI) ★9 · [GeminiCLI_Slash_Talk](https://github.com/automateyournetwork/GeminiCLI_Slash_Talk) ★6 |
| 16 | [GSoC Behavioral evals, Quality, and the OSS Community](https://github.com/google-gemini/gemini-cli/issues/23331) <sub>已开放 9 个月</sub> | [agentize](https://github.com/Synthesys-Lab/agentize) ★56 · [gemini-cli](https://github.com/Aaxhirrr/gemini-cli) ★1 · [gemini-cli-eval-toolkit](https://github.com/krishdef7/gemini-cli-eval-toolkit) ★0 · +4 |
| 16 | ["Workspace/.gemini/policies/*.toml are not taking effect."](https://github.com/google-gemini/gemini-cli/issues/18186) <sub>已开放 10 个月</sub> | [gemini-cli-headless](https://github.com/jarek108/gemini-cli-headless) ★5 |
| 14 | [Long-Context & Complex Reasoning Coding Evaluation Dataset](https://github.com/google-gemini/gemini-cli/issues/23316) <sub>已开放 9 个月</sub> | [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) ★10,842 · [agent-skills](https://github.com/kambleakash0/agent-skills) ★11 · [CosmicFish](https://github.com/MistyozAI/CosmicFish) ★3 · +15 |
| 12 | [Gemini CLI File Access Issues](https://github.com/google-gemini/gemini-cli/issues/2539) <sub>已开放 1.5 年</sub> | _暂无_ |

### opencode: 呼声最高的未解决问题

| 👍 | 问题 | 讨论串里的社区修复 |
|---:|---|---|
| 167 | [\[FEATURE\]:Official - OpenCode VS Code extension](https://github.com/anomalyco/opencode/issues/11176) <sub>已开放 10 个月</sub> | [openchamber](https://github.com/openchamber/openchamber) ★13,995 · [opencode-copilot-chat](https://github.com/ltmoerdani/opencode-copilot-chat) ★220 · [opencode-sidecar](https://github.com/Cadogy/opencode-sidecar) ★8 · +2 |
| 72 | [\[FEATURE\]: "Auto mode" LLM model classifier auto-approval for permissions](https://github.com/anomalyco/opencode/issues/37564) <sub>已开放 5 个月</sub> | [opencode-decisions](https://github.com/atvari-eu/opencode-decisions) ★11 |
| 65 | [V2: port LSP and formatter services](https://github.com/anomalyco/opencode/issues/38528) <sub>已开放 5 个月</sub> | [skills](https://github.com/AlexeyShirshov/skills) ★15 · [opencode-lsp-reborn](https://github.com/dhaern/opencode-lsp-reborn) ★4 |
| 55 | [\[FEATURE\]: Restore the legacy UI with the persistent left sidebar as an option](https://github.com/anomalyco/opencode/issues/48882) <sub>已开放 3 个月</sub> | [opencode-legacy-patch](https://github.com/valledemena/opencode-legacy-patch) ★2 |
| 47 | [\[FEATURE\]:\[v2\] add no password flag for "opencode2 serve"](https://github.com/anomalyco/opencode/issues/43039) <sub>已开放 4 个月</sub> | _暂无_ |
| 47 | [\[FEATURE\]: Setting to limit max number of parallel subagents](https://github.com/anomalyco/opencode/issues/27110) <sub>已开放 7 个月</sub> | [opencode-subagent-cap](https://github.com/nightlab-agent/opencode-subagent-cap) ★0 |
| 37 | [Free tier issues: read this first, then post your report here](https://github.com/anomalyco/opencode/issues/59387) <sub>已开放 1 个月</sub> | _只有官方能解决_ |
| 36 | [Payment Declined After 3 Months Despite No Issue With Card or Bank](https://github.com/anomalyco/opencode/issues/45278) <sub>已开放 3 个月</sub> | _只有官方能解决_ |
| 31 | [Message timestamp option is missing in OpenCode CLI v2.0.8](https://github.com/anomalyco/opencode/issues/49742) <sub>已开放 3 个月</sub> | [opencode TUI plugin: session timestamp footer (▲ last message / ▼ last activity)](https://gist.github.com/imkean/b81e47aa56a6c41c85a3556c221e89b6) |
| 31 | [\[FEATURE\]: Auto-sync projects in web UI from server](https://github.com/anomalyco/opencode/issues/13626) <sub>已开放 10 个月</sub> | _暂无_ |
| 30 | [\[FEATURE\]: ability to revert/fork from the ai message, not only from the user's](https://github.com/anomalyco/opencode/issues/8689) <sub>已开放 11 个月</sub> | [opencode-question-undo](https://github.com/yuru-komono/opencode-question-undo) ★0 |
| 29 | [\[FEATURE\]: Add "Retry Now" button to skip rate limit retry countdown](https://github.com/anomalyco/opencode/issues/15988) <sub>已开放 9 个月</sub> | [opencode_retrypush](https://github.com/aleks-spv/opencode_retrypush) ★3 · [Opencode retry plugin](https://gist.github.com/Trung0246/4a68066d44fba4a2eb145f804007b48e) |
| 28 | [\[FEATURE\]: GitHub Copilot Fusion support (Standard / High / Max tiers)](https://github.com/anomalyco/opencode/issues/63300) <sub>已开放 1 个月</sub> | _只有官方能解决_ |
| 28 | [\[FEATURE\]: Built-in Antigravity provider over the `antigravity-acp` runtime](https://github.com/anomalyco/opencode/issues/65419) <sub>已开放 1 个月</sub> | _只有官方能解决_ |
| 27 | [desktop: permission prompt hides "Allow once" behind a dropdown, steering users toward "A…](https://github.com/anomalyco/opencode/issues/72109) <sub>已开放 6 天</sub> | _暂无_ |

……另有 2 个，见[网站](https://tanbirramim.github.io/until-it-ships/)。

### Copilot CLI: 呼声最高的未解决问题

| 👍 | 问题 | 讨论串里的社区修复 |
|---:|---|---|
| 80 | ["Copilot Requests" permission for fine-grained tokens should be visible for org-owned tok…](https://github.com/github/copilot-cli/issues/223) <sub>已开放 1.2 年</sub> | _只有官方能解决_ |
| 75 | [Bring back the GitHub Copilot in the CLI commands to not break workflows](https://github.com/github/copilot-cli/issues/53) <sub>已开放 1.2 年</sub> | [mistral-vibe](https://github.com/mistralai/mistral-vibe) ★5,727 · [shell-ai](https://github.com/ricklamers/shell-ai) ★1,159 · [zsh-github-copilot](https://github.com/loiccoyle/zsh-github-copilot) ★149 · +1 |
| 68 | [Open Source?](https://github.com/github/copilot-cli/issues/83) <sub>已开放 1.2 年</sub> | _只有官方能解决_ |
| 49 | [Allow users to configure submit key (e.g., Ctrl+Enter) to prevent accidental submission w…](https://github.com/github/copilot-cli/issues/1972) <sub>已开放 9 个月</sub> | _暂无_ |
| 44 | [Globally configurable allowed tools](https://github.com/github/copilot-cli/issues/179) <sub>已开放 1.2 年</sub> | _暂无_ |
| 39 | [Feature request: Built-in git worktree lifecycle management](https://github.com/github/copilot-cli/issues/1613) <sub>已开放 10 个月</sub> | [claude-worktree-hooks](https://github.com/tfriedel/claude-worktree-hooks) ★29 |
| 37 | [Allow users to cancel or remove enqueued messages before they are executed](https://github.com/github/copilot-cli/issues/1857) <sub>已开放 9 个月</sub> | _暂无_ |
| 35 | [Allow /model to switch between multiple models, including BYOK/local providers, in one se…](https://github.com/github/copilot-cli/issues/3709) <sub>已开放 6 个月</sub> | _暂无_ |
| 33 | [Feature Request: Built-in PDF Reading Support](https://github.com/github/copilot-cli/issues/443) <sub>已开放 1.1 年</sub> | _暂无_ |
| 32 | [Per-Mode Model Configuration via `Shift+Tab`](https://github.com/github/copilot-cli/issues/1367) <sub>已开放 10 个月</sub> | _暂无_ |
| 31 | [Chinese Zhuyin IME preedit text accumulates in the lower-right corner on macOS](https://github.com/github/copilot-cli/issues/3502) <sub>已开放 7 个月</sub> | _暂无_ |
| 31 | [Add slash command '/tools' to list all tools available](https://github.com/github/copilot-cli/issues/407) <sub>已开放 1.2 年</sub> | _暂无_ |
| 30 | [Feature Request: Tool whitelist for Interactive Mode](https://github.com/github/copilot-cli/issues/1973) <sub>已开放 9 个月</sub> | _暂无_ |
| 30 | [Option for 1-hour prompt cache TTL for Claude models (5-minute cache expires during norma…](https://github.com/github/copilot-cli/issues/5220) <sub>已开放 2 个月</sub> | _暂无_ |
| 29 | [Feature Request: Add awaitingUserInput hook type](https://github.com/github/copilot-cli/issues/1128) <sub>已开放 11 个月</sub> | _暂无_ |

……另有 5 个，见[网站](https://tanbirramim.github.io/until-it-ships/)。

### 最近已上线：你可能不再需要这个变通方案

过去 45 天内以“已完成”关闭。先看更新日志，再移除变通方案。

| 👍 | 工具 | 问题 | 关闭于 |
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

### 官方不计划修复：变通方案是唯一办法

过去 120 天内以“不计划”关闭。

| 👍 | 工具 | 问题 | 讨论串里的社区修复 |
|---:|---|---|---|
| 547 | Codex | [Told to reboot a server, it destroyed systemd, destroyed containers, ran random…](https://github.com/openai/codex/issues/59060) | [ai-agents-sandbox](https://github.com/val4oss/ai-agents-sandbox) ★18 |
| 250 | opencode | [Auto-discover models from OpenAI-compatible provider endpoints](https://github.com/anomalyco/opencode/issues/6231) | [opencode-models-discovery](https://github.com/yuhp/opencode-models-discovery) ★251 · [opencode-lmstudio](https://github.com/agustif/opencode-lmstudio) ★157 · +5 |
| 195 | opencode | [Support for Cursor?](https://github.com/anomalyco/opencode/issues/2072) | [opencode-cursor](https://github.com/Nomadcxx/opencode-cursor) ★729 · [opencode-cursor-auth](https://github.com/POSO-PocketSolutions/opencode-cursor-auth) ★121 · +3 |
| 190 | opencode | [\[FEATURE\]: vim motions in input box](https://github.com/anomalyco/opencode/issues/1764) | [opencode.nvim](https://github.com/nickjvandyke/opencode.nvim) ★3,955 · [opencode.nvim](https://github.com/sudo-tee/opencode.nvim) ★995 · +1 |
| 168 | Codex | [Support 1M token context for GPT-5.5 in Codex](https://github.com/openai/codex/issues/19464) | _暂无_ |
| 140 | opencode | [Copy To Clipboard is not working](https://github.com/anomalyco/opencode/issues/4283) | _暂无_ |
| 122 | opencode | [\[FEATURE\]: Native Model Fallback / Failover Support](https://github.com/anomalyco/opencode/issues/7602) | [opencode-fallback](https://github.com/youngbinkim0/opencode-fallback) ★62 · [swobu](https://github.com/swobuforge/swobu) ★21 |
| 120 | opencode | [\[FEATURE\]: Add /skills command to list and quick-invoke skills](https://github.com/anomalyco/opencode/issues/7846) | _暂无_ |
| 86 | Codex | [Turn off whimsy effect (astra stars) by default](https://github.com/openai/codex/issues/44561) | _暂无_ |
| 83 | opencode | [\[FEATURE\]: VS Code Integration for Reviewing OpenCode Code Changes (Diff Previe…](https://github.com/anomalyco/opencode/issues/8003) | [hunkwise](https://github.com/molon/hunkwise) ★100 · [diffpane](https://github.com/Astro-Han/diffpane) ★43 · +2 |

### 呼声很高，但还没有修复

这些高票问题还没有人贴出工具。如果你做了一个，请贴在 issue 里，第二天就会出现在这里。

| 👍 | 工具 | 问题 |
|---:|---|---|
| 298 | Claude Code | [\[BUG\] In-progress Call causes Screen Flickering](https://github.com/anthropics/claude-code/issues/769) |
| 199 | Codex | [PDF support](https://github.com/openai/codex/issues/1797) |
| 199 | Codex | [CLI: make `daemon_auto_start` opt-in — a persistent, self-updating background daemon shouldn't be t…](https://github.com/openai/codex/issues/48195) |
| 193 | Claude Code | [\[FEATURE\] Menu Bar Only Mode (Hide Dock Icon Option)](https://github.com/anthropics/claude-code/issues/16082) |
| 131 | Codex | [Control over auto-compaction parameters](https://github.com/openai/codex/issues/4106) |
| 118 | Codex | [Feature request: support multiple named accounts per app/connector](https://github.com/openai/codex/issues/20500) |
| 99 | Codex | [Prevent Configuration Pollution: Separate `projects.xxxx.trusted_level` from `config.toml`](https://github.com/openai/codex/issues/14601) |
| 97 | Codex | [Feature Request: Native Azure DevOps (Azure Repos) Integration for Codex](https://github.com/openai/codex/issues/10665) |
| 89 | Codex | [Feature Request: Allow users to completely disable Pets and remove the "Show Pet" menu entry](https://github.com/openai/codex/issues/34349) |
| 49 | Copilot CLI | [Allow users to configure submit key (e.g., Ctrl+Enter) to prevent accidental submission with IME in…](https://github.com/github/copilot-cli/issues/1972) |
<!-- END INDEX -->

## 添加修复

修复会从 issue 讨论串里自动收集。最好的办法是**把你的工具贴到对应的 issue 里**，并用一句话说明它做什么。下一次每日更新后就会出现在这里。

如果漏掉了某个链接，或者列出的内容是垃圾信息或与问题无关，请提交 PR 修改 [`data/curated.json`](data/curated.json)。格式见[英文说明](README.md#add-a-fix)。

## 安装任何东西之前请先阅读

这里列出的工具都没有经过本仓库的测试或背书。星数不等于安全审查。很多工具以 hook 的形式运行在你的智能体里，能接触到你的文件和凭据。请先读代码、锁定版本，优先选择作者会在讨论串里回复的工具。

## 许可证

[MIT](LICENSE)。issue 标题和链接属于各自的项目，这个列表只是指向它们。
