# botkits-nano-banana-video

Turn one AI-made photo into a vertical Short where the camera moves in depth and the objects in it jump, bounce, sag and pop.

For people who make "A or B" Shorts, Reels or product clips and want motion from a single image, without a video model.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-nano-banana-video
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it.

## What it does

- Plans the images: one photo, a depth map, a clean plate and one transparent layer per object, all from the same image conversation, puts back any layer the model moved ([scripts/align_layers.py](scripts/align_layers.py)), and checks they rebuild the photo ([scripts/check_layers.py](scripts/check_layers.py)).
- Renders the Short from one `scene.json` ([scripts/nb3_scene.py](scripts/nb3_scene.py)): per-pixel depth parallax, depth of field, eased camera keys, 17 object moves, bits that fly out of an object, an optional bar chart, big words and captions.
- Voices the lines with a local stock Kokoro voice, ducks music under it and mixes to -14 LUFS ([scripts/build.sh](scripts/build.sh)).
- Limit: objects move as flat cards. They never turn to show a side the photo does not have.

## Before and after (example)

Before: 6 images of one kitchen counter from Nano Banana 3 in Google Flow (the photo, depth, clean plate, a croissant layer, a popcorn layer, a few loose kernels). 0 credits.

After: a 1080x1920 Short. The croissant slides in and the popcorn pops in, each pulses on "Pick one", the camera zooms to the croissant as it wobbles, sags and dims, then whips to the popcorn as it jumps, grows and throws kernels. The rebuild check on that run printed a mean difference of 6.8/255. The 10.5 s example built in 2.5 minutes on a cloud CPU at -14.1 LUFS.

Settings for that run are in [example/scene.json](example/scene.json). The images are not included.

## Use it in

- Other agents that support the Agent Skills format can load it. We have run it with Claude Code only.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. The scripts need a machine with Python and ffmpeg. |
| Claude Code | `.claude/skills/botkits-nano-banana-video/` or `~/.claude/skills/botkits-nano-banana-video/` |
| Codex | `.agents/skills/botkits-nano-banana-video/` or `~/.agents/skills/botkits-nano-banana-video/` |
| Cursor | `.agents/skills/botkits-nano-banana-video/` or `.cursor/skills/botkits-nano-banana-video/` |
| Gemini CLI | `.gemini/skills/botkits-nano-banana-video/` or `.agents/skills/botkits-nano-banana-video/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-nano-banana-video/` or `.agents/skills/botkits-nano-banana-video/` |
| Grok Build | `.grok/skills/botkits-nano-banana-video/` or `~/.grok/skills/botkits-nano-banana-video/` |
| Claude apps | Turn on code execution. ZIP this folder and upload it in Customize, Skills. |

## License

MIT.
