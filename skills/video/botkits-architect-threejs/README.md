# botkits-architect-threejs

Turn a 2D floorplan, blueprint, or property listing photos into a realistic Three.js 3D house and a deterministic flyover MP4 video.

For architects, real estate teams, builders, and solo founders who want interactive 3D house visualizations and crisp aerial flyovers from plans without manual 3D modeling.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-architect-threejs
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder (`skills/video/botkits-architect-threejs/`) into the skills folder your agent uses, and keep `SKILL.md` inside it.

## What it does

- **Calibrates the floorplan into `house.json`** ([references/floorplan-spec.md](references/floorplan-spec.md)): converts 2D plans, dimensions, and photos into metres with real wall thickness, window/door openings, roof geometry, materials, and explicit assumption markers.
- **Builds a photorealistic Three.js WebGL2 scene** ([references/threejs-realism.md](references/threejs-realism.md)): sets ACES Filmic tone mapping, PMREM sky IBL, tight sun shadows, PBR materials with procedural fallbacks, architectural glazing, landscaping, and morning/golden-hour/twilight presets.
- **Runs a 6-angle visual QA gate** ([references/qa-and-flyover.md](references/qa-and-flyover.md)): renders top-down plan overlay, front/rear hero, side elevation, eye-level entry, and interior stills plus a spline wall-clearance check before filming.
- **Renders a deterministic flyover MP4** ([scripts/render-flyover.mjs](scripts/render-flyover.mjs)): drives `window.renderAt(t)` frame by frame in headless Playwright Chromium across parallel workers and encodes with ffmpeg at 1080p or 4K with zero dropped frames.
- **Limit:** a 2D floorplan alone cannot prove roof pitch, ceiling heights, or hidden facades, so the skill flags those values as assumed and does not replace stamped architectural CAD drawings.

## Before and after (example)

Before: a 2D ground-floor and upper-floor blueprint image of a 220 m² Mediterranean villa plus 4 exterior/interior reference photos.

After: a validated `house.json` spec (see [example/house.json](example/house.json)), an interactive Three.js house scene with golden-hour and twilight lighting, 6 checked QA stills (including a top-down overlay that matches the source footprint), and a 24-second 1920x1080 30 fps H.264 flyover MP4 gliding from an aerial reveal around the pool terrace to the front entry.

## Use it in

Any agent that reads the open Agent Skills format (`SKILL.md`):

| Agent | Folder |
| --- | --- |
| Claude Code | `.claude/skills/botkits-architect-threejs/` or `~/.claude/skills/botkits-architect-threejs/` |
| Codex | `.agents/skills/botkits-architect-threejs/` or `~/.agents/skills/botkits-architect-threejs/` |
| Cursor | `.agents/skills/botkits-architect-threejs/` or `.cursor/skills/botkits-architect-threejs/` |
| Gemini CLI | `.gemini/skills/botkits-architect-threejs/` or `.agents/skills/botkits-architect-threejs/` |
| GitHub Copilot | `.github/skills/botkits-architect-threejs/` or `.agents/skills/botkits-architect-threejs/` |
| Grok Bot | Copy the folder into your skills library |

## Links

- Browse all skills: [botkits.dev](https://botkits.dev)
- Source repo: [github.com/botkitsdev/botkits](https://github.com/botkitsdev/botkits)
- Inspired by: X workflows shared by @venturetwins, @EhrlichMartin, @MSchwaibold, @MengTo ([3d-floorplan-intro](https://github.com/MengTo/Skills/tree/main/agent-skills/3d/3d-floorplan-intro) and [scroll-3d-scene-tour](https://github.com/MengTo/Skills/tree/main/agent-skills/3d/scroll-3d-scene-tour)), @anmoltukrel, and @semichenkko.

## License

MIT
