<picture><source media="(prefers-color-scheme: dark)" srcset="../../../assets/skills/header-botkits-thumbnail-maker-dark.png 1x, ../../../assets/skills/header-botkits-thumbnail-maker-dark@2x.png 2x"><img src="../../../assets/skills/header-botkits-thumbnail-maker-light.png" srcset="../../../assets/skills/header-botkits-thumbnail-maker-light.png 1x, ../../../assets/skills/header-botkits-thumbnail-maker-light@2x.png 2x" width="800" alt="BotKits botkits-thumbnail-maker skill header"></picture>

# botkits-thumbnail-maker

Make a YouTube thumbnail at 1280×720: pick a composition, write a tool-agnostic prompt, render it with the first image tool you have, and return an A/B pair with a pass/fail check.

Use this when a video needs a thumbnail image, or when a concept from botkits-youtube-title-thumbnail-set is ready to render.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-thumbnail-maker
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it. Copy the skill folder itself, not the category folder.

## What it does

- Asks for the topic, the promise the video keeps, any ready concept, and a per-channel brand lock the bot fills in. The skill itself holds no channel brand.
- Picks a composition from a fixed list (for example, an unlikely setup, two things about to meet, or a detail callout), then a second, different pattern for variant B.
- Writes 2 or 3 big words. It rejects a "NO ___?" question and any text that only repeats the title.
- Builds a tool-agnostic prompt spec: canvas, subject, contrast, text, safe zones. The bottom-right 256×130 px timestamp zone stays empty.
- Renders with the first available tool, in this order: the bot's own image tool, ChatGPT Images in the browser, Codex, Gemini (API or CLI), the Grok / xAI image API, or a connected image MCP. It records which one it used.
- Returns two 1280×720 variants and a pass/fail table, including a 320×180 phone-size read.
- It does not upload to YouTube and it does not write the title.

## Before / after (example)

### Before

A cooking video about why bread goes stale uses a screenshot of the first frame. The overlay is a full sentence. The loaf sits in the bottom-right corner.

### After

You get two 1280×720 images, each with a named composition, 2 or 3 large words (for example, STALE BREAD), a clear loaf as the only subject, an empty timestamp corner, and a pass/fail table. This is a made-up example.

## Use it in

- Built in Grok Bot. Not in daily use yet. Not run on a real channel yet.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- Other agents that support the Agent Skills format can load it. We have not run it there.
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

The method is the same on every agent. Rendering needs one image tool from the list in [SKILL.md](SKILL.md). If none is available, the skill stops and names the ones it looked for.

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. |
| Claude Code | `.claude/skills/botkits-thumbnail-maker/` or `~/.claude/skills/botkits-thumbnail-maker/` |
| Codex | `.agents/skills/botkits-thumbnail-maker/` or `~/.agents/skills/botkits-thumbnail-maker/` |
| Cursor | `.agents/skills/botkits-thumbnail-maker/` or `.cursor/skills/botkits-thumbnail-maker/` |
| Gemini CLI | `.gemini/skills/botkits-thumbnail-maker/` or `.agents/skills/botkits-thumbnail-maker/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-thumbnail-maker/` or `.agents/skills/botkits-thumbnail-maker/` |
| Grok Build | `.grok/skills/botkits-thumbnail-maker/` or `~/.grok/skills/botkits-thumbnail-maker/` |
| Claude apps | Turn on code execution. ZIP this folder and upload in Customize, Skills. |

Install tested is not run tested.

## Links

- [botkits.dev](https://botkits.dev)
- Instructions: [SKILL.md](SKILL.md)
- Titles and concepts (no image): [botkits-youtube-title-thumbnail-set](../botkits-youtube-title-thumbnail-set/)

License: MIT
