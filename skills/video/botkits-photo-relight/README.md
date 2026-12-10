# botkits-photo-relight

Turn one AI-made night photo into a short video where its lights switch off, glowing orbs relight the dark, and the lamps come back on.

For people who make Shorts, Reels or posts and want motion from a single image, without a video model.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-photo-relight
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it.

## What it does

- Plans the images: one photo with named lights, one "turn off only this light" edit per light, an all-off edit, a depth map and a normal map, all from the same image conversation.
- Cuts one light layer per lamp in linear light ([scripts/decompose.py](scripts/decompose.py)): sub-pixel alignment, exposure matching, speckle cleanup and a rebuild check that must land under 1/255.
- Plays it in a three.js page ([scripts/relight.html](scripts/relight.html)): lights dim by type (bulbs redden, sodium warms up, neon flickers), orbs light the scene from depth and normals with contact shadows and wet-ground streaks, 8 layers of rain, fog, film noise and a security-cam mode.
- Renders a 1080x1920 MP4 at a fixed 30 fps step with a real on-screen switch panel and a scripted cursor ([scripts/render.js](scripts/render.js)).
- Limit: the camera stays still. The depth map is a guess, so a moving camera would tear the picture.

## Before and after (example)

Before: 10 images of one rainy street from one image-model conversation (the photo, 6 lights-off edits, an all-off edit, depth, normals).

After: a 30 s vertical video. 0-2 s the photo as is. 2-9 s six lights switch off one at a time. 10-17 s three coloured orbs drift down the street and light the walls and puddles. 18-24 s each lamp comes back its own way. 25-30 s the same street as a security camera. The rebuild check on that run printed `worst error 0.0000 / 255`.

Settings for that run are in [example/config.json](example/config.json) and [example/timeline.json](example/timeline.json). The images are not included.

## Use it in

- Other agents that support the Agent Skills format can load it. We have run it with Claude Code only.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. The scripts need a machine with Python, Node and ffmpeg. |
| Claude Code | `.claude/skills/botkits-photo-relight/` or `~/.claude/skills/botkits-photo-relight/` |
| Codex | `.agents/skills/botkits-photo-relight/` or `~/.agents/skills/botkits-photo-relight/` |
| Cursor | `.agents/skills/botkits-photo-relight/` or `.cursor/skills/botkits-photo-relight/` |
| Gemini CLI | `.gemini/skills/botkits-photo-relight/` or `.agents/skills/botkits-photo-relight/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-photo-relight/` or `.agents/skills/botkits-photo-relight/` |
| Grok Build | `.grok/skills/botkits-photo-relight/` or `~/.grok/skills/botkits-photo-relight/` |
| Claude apps | Turn on code execution. ZIP this folder and upload it in Customize, Skills. |

Install tested is not run tested.

## Links

- [botkits.dev](https://botkits.dev)

## License

MIT
