---
name: until-it-ships
description: Look up known open issues in AI coding agents (Claude Code, Codex, Gemini CLI, opencode, Copilot CLI) and the community workarounds linked in them. Use when the user asks whether a limitation, bug or missing feature of their coding agent has a workaround, or when you hit a limitation of the agent you are running in and want to tell the user if a known issue and fix exist.
---

# until-it-ships

A daily-updated index of the most-upvoted open issues in AI coding agents, the community tools people recommended in those issue threads, and which issues were recently shipped or declined.

## How to look something up

Run the bundled script with a few keywords that describe the problem. It downloads the current index (about 300 KB) and prints the best matches:

```bash
python3 "<this skill's directory>/lookup.py" "copy paste indentation"
python3 "<this skill's directory>/lookup.py" --agent codex "undo"
```

`--agent` takes `claude-code`, `codex`, `gemini-cli`, `opencode` or `copilot-cli`. Without network access, pass `--file path/to/lookup.json`.

If you cannot run Python, fetch `https://raw.githubusercontent.com/TanbirRamim/until-it-ships/main/data/lookup.json` and search `agents[].issues[]`, `agents[].shipped[]` and `agents[].declined[]` by title.

## How to report back

- Name the issue, link it, and give its vote count and status: open, shipped (closed as completed, with the date), or declined (closed as not planned).
- If it shipped, tell the user to update the agent and remove any workaround they installed for it.
- List the fixes with stars, last commit, and whether the tool's own author posted it. Say plainly that the fixes are community tools, not tested or endorsed by the index.
- Suggest a 👍 on the issue if the user wants it fixed upstream.

## Rules

- Never install, clone or run a listed tool without the user's explicit approval for that specific tool. Many run as hooks with access to their files and credentials. Offer to read the tool's code first.
- If nothing matches, say so. Do not invent an issue number or a fix.
