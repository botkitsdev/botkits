# botkits-youtube-search-catalog

Plan, title and score short YouTube videos that answer a query people already type. Score them at day 28 and day 90 instead of day 7.

Use this when one video on an adult channel answers a search query. Also use it when a slow-starting search video looks like a flop after 7 days. Not for made-for-kids videos.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-youtube-search-catalog
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it. Copy the skill folder itself, not the category folder.

## What it does

- Checks if the video belongs in the search lane: a typed query, a title that matches it, 2 to 4 minutes.
- Finds queries from YouTube autocomplete, YouTube Studio search terms and Google Trends. No invented volume numbers.
- Gates the title so it matches the query word for word, and stays accurate and within 100 characters.
- Gates each video for uniqueness, to stay clear of YouTube's rules on mass-produced or repetitive content.
- Adds a keep-alive gate: a public upload or Posts-tab post at least once every 180 days.
- Scores at day 28 and day 90 on `search_share` (YouTube Search plus External traffic). Log views and RPM, but do not grade them, until the channel has its own 90-day baseline.
- It does not read live YouTube data. All numbers come from your Studio.

## Before / after (example)

### Before

A 3-minute tutorial that answers "how to export subtitles from a video editor" has 180 views after 7 days. A 7-day view score calls it a flop.

### After

You tag the video `lane=search`. At day 7 you log views only. At day 28 you read `search_share`. If it is 70% or more, the search lane works for this video, even with low early views. This is a made-up example.

## Use it in

- Built in Grok Bot. Not in daily use yet. Not run on a real channel yet.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- Other agents that support the Agent Skills format can load it. We have not run it there.
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

The agent needs no tools. For the exact-match title rule, use [botkits-exact-match-intent-seo](../../seo/botkits-exact-match-intent-seo/). For the accuracy and length checks on the title, use [botkits-youtube-title-formats](../botkits-youtube-title-formats/).

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. |
| Claude Code | `.claude/skills/botkits-youtube-search-catalog/` or `~/.claude/skills/botkits-youtube-search-catalog/` |
| Codex | `.agents/skills/botkits-youtube-search-catalog/` or `~/.agents/skills/botkits-youtube-search-catalog/` |
| Cursor | `.agents/skills/botkits-youtube-search-catalog/` or `.cursor/skills/botkits-youtube-search-catalog/` |
| Gemini CLI | `.gemini/skills/botkits-youtube-search-catalog/` or `.agents/skills/botkits-youtube-search-catalog/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-youtube-search-catalog/` or `.agents/skills/botkits-youtube-search-catalog/` |
| Grok Build | `.grok/skills/botkits-youtube-search-catalog/` or `~/.grok/skills/botkits-youtube-search-catalog/` |
| Claude apps | Turn on code execution. ZIP this folder and upload in Customize, Skills. |

Install tested is not run tested.

## Links

- [botkits.dev](https://botkits.dev)
- Instructions: [SKILL.md](SKILL.md)
- Inspired by: Harvey ([@YTAvision](https://x.com/YTAvision/status/2097537945620435389), YouTube [@HarveyYTAutomation](https://www.youtube.com/@HarveyYTAutomation)), YouTube Help ([Partner Program](https://support.google.com/youtube/answer/72851), [monetization policies](https://support.google.com/youtube/answer/1311392), [thumbnail and title tips](https://support.google.com/youtube/answer/12340300)), and the exact-match idea in [botkits-exact-match-intent-seo](../../seo/botkits-exact-match-intent-seo/).

License: MIT
