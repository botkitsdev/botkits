# botkits-kdp-book

Launch one clean, print-ready Amazon KDP paperback from brief to pre-publish check: niche positioning, 7-keyword metadata, exact trim/bleed/spine math, 160 px thumbnail and page-by-page visual QA, and KDP upload guardrails.

Use this when planning, building, QA-checking, or preparing a single print-ready Amazon KDP paperback.

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-kdp-book
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it.

## What it does

- Locks a focused single-audience book brief, format, trim size, and page count before you generate art or layouts.
- Walks through KDP metadata: title/subtitle split, 7 backend keyword boxes, leaf categories, KDP-safe HTML description, and truthful AI disclosure.
- Gives exact KDP print specs: 0.125" bleed math, white vs cream vs colour spine-width formulas, barcode safe zone, 300 DPI raster rule, font embedding, and Unicode diacritic checks.
- Enforces visual QA by eye: 160 px Amazon thumbnail legibility test, zero-text-in-art rule, label/face clearance, aspect-ratio no-crop check, and page-by-page `pdftoppm` inspection.
- Catches common launch traps before publishing: KDP Print Previewer gate, free ISBN choice, marketplace royalty math, the rolling 2-paperbacks/week limit, and explicit human approval gates.

## Quick example

```text
Use botkits-kdp-book to prepare a 32-page 8.5x8.5 full-colour children's picture book for Amazon KDP:
1. Draft the niche brief and 7-keyword metadata sheet.
2. Calculate exact interior bleed dimensions and full wraparound cover size (premium colour, white paper).
3. Give me the visual QA and pre-publish checklist before I upload to KDP.
```

## Upgrade to Premium

Want the full repeatable KDP publishing studio? **[BotKits Premium](https://botkits.dev/premium)** includes the standalone `botkits-kdp-publisher@botkits-premium` Claude Code plugin (1 self-contained skill with modular `references/` playbooks and Python utilities):

- Automated Python spine/wrap calculator and PDF preflight validator (`scripts/spine_calc.py`, `scripts/preflight_pdf.py`)
- B&W workbook and full-colour picture-book production specs with `-guides` overlays and contact sheets
- Character-consistent, zero-text art pipeline for multi-language editions
- Amazon A+ Content exact pixel specs (970×600, 300×300, 220×220), cross-marketplace duplication SOP, and Author Central setup
- Amazon Ads launch → harvest → scale playbook (14-day Auto discovery, Manual Exact/Phrase/ASIN CPC calibration, stripping auto-checked high-traffic bid rules, negative keywords, and launch guardrails)

Get access at **[botkits.dev/premium](https://botkits.dev/premium)**.

## License

MIT. See [LICENSE](../../../LICENSE).
