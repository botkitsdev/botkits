# botkits-shorts-studio

A bot that makes one vertical Short from what you already have: a photo it relights, a 16:9 clip it reframes, or a script it turns into a plan page first.

Use this when you want one bot for making the Short file, and you handle titles and posting yourself.

## Install

Copy this folder and the skill folders it names. Then paste [PACK.md](PACK.md) into your bot and ask it to take this job, or point an agent at the folder.

The pack names these skills, already in this repo:

- [botkits-photo-relight](../../skills/video/botkits-photo-relight/)
- [botkits-shorts-reframe](../../skills/video/botkits-shorts-reframe/)
- [botkits-city-reconstruction](../../skills/video/botkits-city-reconstruction/)
- [botkits-video-plan-page](../../skills/video/botkits-video-plan-page/)

## What it does

- Picks the route from the material: photo, clip or script.
- Runs that skill's steps and its checks before it calls a file done.
- Asks on a card when a choice is yours.
- Does not upload, post, or write titles and thumbnails.

## License

MIT
