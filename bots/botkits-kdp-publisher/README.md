# botkits-kdp-publisher

A focused KDP paperback publishing bot pack built on [botkits-kdp-book](../../skills/publishing/botkits-kdp-book/).

## Skills included

- [botkits-kdp-book](../../skills/publishing/botkits-kdp-book/) — niche brief, 7-keyword metadata, exact trim/bleed/spine PDF specs, 160 px thumbnail and page-by-page visual QA, and pre-publish KDP guardrails.

## What it does

- Locks a single-audience book brief, trim size, paper choice, and page count before layout starts.
- Prepares KDP metadata (title/subtitle, 7 backend keywords, leaf categories, KDP-safe HTML description, AI disclosure).
- Calculates exact bleed interior and wraparound cover dimensions and checks 300 DPI, embedded fonts, and Unicode diacritics.
- Enforces visual QA by eye (160 px thumbnail test, zero-text-in-art, label/face clearance, page-by-page `pdftoppm` check).
- Stops at explicit human approval gates before any KDP upload, price change, or ad spend.

## Use it in

| Agent | How to load it |
| --- | --- |
| Claude Code / Codex / Cursor | Install the skill with `npx skills add botkitsdev/botkits --skill botkits-kdp-book` and load [PACK.md](PACK.md) as instructions. |
| Grok Bot | Paste [PACK.md](PACK.md) in a 1:1 chat and ask the Bot to take this job and save `botkits-kdp-book`. |

Need automated Python build/preflight scripts, multi-language art separation, A+ Content pixel specs, and the Amazon Ads harvest/scale playbook? See **[BotKits Premium](https://botkits.dev/premium)** (`botkits-kdp-publisher@botkits-premium`).

License: MIT. See [LICENSE](../../LICENSE).
