<picture><source media="(prefers-color-scheme: dark)" srcset="../../../assets/skills/header-botkits-youtube-title-formats-dark.png 1x, ../../../assets/skills/header-botkits-youtube-title-formats-dark@2x.png 2x"><img src="../../../assets/skills/header-botkits-youtube-title-formats-light.png" srcset="../../../assets/skills/header-botkits-youtube-title-formats-light.png 1x, ../../../assets/skills/header-botkits-youtube-title-formats-light@2x.png 2x" width="800" alt="BotKits botkits-youtube-title-formats skill header"></picture>

# botkits-youtube-title-formats

Write a YouTube title from a format family, then check it against YouTube's own rules for accuracy, length and tests.

Use this when one video needs a title drafted or rewritten, or when you want 2 or 3 title options for a Studio A/B test.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-youtube-title-formats
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it. Copy the skill folder itself, not the category folder.

## What it does

- Starts from one promise line: what the viewer knows or can do after the video.
- Picks a search lane or a browse lane, then 2 or 3 format families that the video can actually deliver.
- Drafts 6 to 10 original titles, with the 100-character limit and important words first.
- Gates every title for accuracy, no malicious clickbait, and an opening that matches the title and thumbnail.
- Returns a lead title, a spare, and (for browse titles) a searchable alternate, plus one line on what the thumbnail must show.
- Explains YouTube Studio A/B tests: up to 3 options, winner by watch time, not available for Shorts or made-for-kids videos.
- It does not make the thumbnail image and it does not read live YouTube data. Click-through rates come from your Studio.

## Before / after (example)

### Before

You have a long video that shows how a small shop actually makes money. The working title is "Shop business facts".

### After

You get a promise line, a browse-lane pick (hidden system), a shortlist of original titles with character counts, a lead and a spare, and a note that the thumbnail should show the proof object, not a repeat of the title. This is a made-up example.

## Use it in

- Built in Grok Bot. Not in daily use yet. Not run on a real channel yet.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- Other agents that support the Agent Skills format can load it. We have not run it there.
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

The agent needs no tools. To make the thumbnail from the note this skill returns, use [botkits-thumbnail-maker](../botkits-thumbnail-maker/). To score a title-and-thumbnail pair, use [botkits-youtube-title-thumbnail-set](../botkits-youtube-title-thumbnail-set/).

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. |
| Claude Code | `.claude/skills/botkits-youtube-title-formats/` or `~/.claude/skills/botkits-youtube-title-formats/` |
| Codex | `.agents/skills/botkits-youtube-title-formats/` or `~/.agents/skills/botkits-youtube-title-formats/` |
| Cursor | `.agents/skills/botkits-youtube-title-formats/` or `.cursor/skills/botkits-youtube-title-formats/` |
| Gemini CLI | `.gemini/skills/botkits-youtube-title-formats/` or `.agents/skills/botkits-youtube-title-formats/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-youtube-title-formats/` or `.agents/skills/botkits-youtube-title-formats/` |
| Grok Build | `.grok/skills/botkits-youtube-title-formats/` or `~/.grok/skills/botkits-youtube-title-formats/` |
| Claude apps | Turn on code execution. ZIP this folder and upload in Customize, Skills. |

Install tested is not run tested.

## Links

- [botkits.dev](https://botkits.dev)
- Instructions: [SKILL.md](SKILL.md)

License: MIT
