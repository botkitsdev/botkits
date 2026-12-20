---
name: botkits-kdp-book
description: >-
  Use this when planning, building, QA-checking, or preparing one print-ready
  Amazon KDP paperback from scratch: niche positioning, 7-keyword metadata,
  trim/bleed/spine PDF specs, 160px thumbnail and page-by-page visual QA, and
  pre-publish KDP upload guardrails.
license: MIT
---

# Amazon KDP paperback starter

Launch one clean, print-ready Amazon KDP paperback without print rejections, unreadable covers, or avoidable publishing mistakes.

Never upload, publish, change prices, or spend money on ads without explicit owner approval. Show final rendered PDFs and cover proofs before any KDP action.

## 1. Niche brief & single-audience rule

Lock a short brief before creating pages or artwork:

- **One reader, one promise:** target a single age band or reader level (for example, ages 6–7 rather than ages 4–10). Broad ranges dilute buyer trust and hurt search conversion.
- **Format & page count:** decide B&W interior (workbook, activity book, puzzle book, non-fiction) vs full-colour interior (picture book, illustrated guide), exact trim size, and target page count (even number; minimum 24 pages for paperback, 72 pages for colour with spine text).
- **Series angle:** note whether this title can expand into a sibling volume (next age level, season, or topic) so cover layout and branding stay consistent from book one.

## 2. KDP metadata & 7-keyword worksheet

Draft listing copy in one markdown file before opening KDP:

- **Title & Subtitle:** keep the main title short and readable at 160 px thumbnail width; put the audience, format, and primary benefit in the subtitle. Do not stuff keywords into the author name.
- **7 backend keyword boxes (50 chars max each):** use natural buyer phrases (reader age, skill, occasion, language). Never repeat words already in your title/subtitle, never include competitor brand names, and skip punctuation.
- **Categories (3 max):** pick the most specific leaf categories that match the book rather than broad top-level buckets.
- **HTML description:** use short bold hook, 4–6 easy-to-skim `<ul><li>` benefit bullets, and a clear "Who this book is for" closing line. Stick to KDP-safe tags (`<b>`, `<i>`, `<p>`, `<br>`, `<ul>`, `<li>`, `<h4>`).
- **AI disclosure:** record truthfully whether text, images, or translations were AI-generated vs AI-assisted so KDP's mandatory questionnaire is answered accurately.

## 3. Print-ready PDF spec checklist

Verify every physical dimension before exporting the final interior and cover PDFs:

- **Common trim sizes:** `8.5 x 11 in` or `A4 (8.27 x 11.69 in)` for workbooks and activity books; `8.5 x 8.5 in` for children's picture books; `6 x 9 in` for trade non-fiction.
- **Bleed math (0.125 in per outer edge):**
  - No-bleed interior: exact trim width × exact trim height. Keep all text and art inside safe margins (at least `0.375 in` outer, `0.5–0.75 in` inside gutter depending on page count).
  - Bleed interior: add `+0.125 in` to width (outer edge only) and `+0.25 in` to height (top + bottom). Example: `8.5 x 8.5 in` with bleed exports at `8.625 x 8.75 in`.
- **Spine width formula (paperback):**
  - White paper (B&W): `pages × 0.002252 in`
  - Cream paper (B&W): `pages × 0.0025 in`
  - Premium colour (white): `pages × 0.002347 in`
  - Standard colour (white): `pages × 0.002252 in`
  - Recalculate the full wrap cover whenever page count or paper type changes:
    `wrap_width = 0.125 + back_trim + spine_width + front_trim + 0.125`
    `wrap_height = 0.125 + trim_height + 0.125`
- **White vs cream paper:** use white paper for workbooks, activity books, and colour books (crisper contrast for writing and illustrations); reserve cream paper for text-heavy fiction/non-fiction.
- **Barcode safe zone:** keep the bottom-right area of the back cover (`2.0 x 1.2 in`, inset `0.25 in` from trim) clear of text and key artwork.
- **Resolution & fonts:** raster artwork at **300 DPI** at placed print size; embed 100% of fonts in the PDF; run a Unicode/diacritic glyph check for non-English scripts (accents, Polish/German/Spanish/French characters) so missing glyphs never print as tofu boxes.

## 4. Visual QA checklist (inspect by eye, never trust code alone)

Render every interior page and the cover wrap to PNGs (for example with `pdftoppm -png -r 150`) and inspect them before uploading:

1. **160 px thumbnail legibility test:** resize the front cover to `160 px` wide. The title and hero visual must read immediately at Amazon search-result size. Add a subtle dark stroke or contrast scrim behind light text if it blends into the background.
2. **Zero-text-in-art rule:** generate or commission illustrations with **no embedded text**. Render all titles, labels, captions, and page numbers from code or layout software so typography stays sharp and the same art set works for other languages.
3. **Label & face clearance:** text boxes, labels, and badges must never overlap a face, character body, or the object they describe. If a label could be ambiguous, add a small clean pointer arrow.
4. **Aspect-ratio no-crop check:** match layout frames to the artwork's aspect ratio instead of blind center-cropping heads, hands, or feet.
5. **Scene logic & continuity:** verify character clothing, lighting, and props match the scene (for example, winter snow scenes need full winter gear on every page including the cover).
6. **Page-by-page eye check:** scan a contact sheet and spot-check full-size PNGs for clipped bleed, stray margins, orphan headings, blank unintended pages, or broken diacritics.

## 5. Pre-publish KDP upload & pricing checklist

Before clicking Publish in KDP:

- **ISBN:** use KDP's free paperback ISBN unless you specifically need your own publisher imprint.
- **KDP Print Previewer gate:** open the official KDP Print Previewer, check every single spread for trim/gutter/bleed warnings, and fix root causes in the source PDF rather than ignoring alerts.
- **Pricing & royalties:** verify print cost per marketplace (US, UK, EU, etc.) and confirm a healthy net royalty after print cost and VAT before locking list prices.
- **2-paperbacks/week publishing limit:** KDP enforces a rolling new-paperback submission cap per period. Space launches across windows instead of batch-uploading 3+ new titles at once.
- **Human approval gate:** present the final interior PDF, cover wrap PDF, 160 px thumbnail check, listing copy, and price table to the owner and wait for explicit approval before publishing or starting any ad spend.

## What the Premium pack adds

This starter covers launching one clean paperback end-to-end. The Premium KDP Publisher pack adds:

- Parameterized Python build and preflight scripts (automated spine/wrap calculator, PDF page-size/bleed/font-embedding preflight, B&W workbook and full-colour picture-book specs, contact sheets, and guide overlays).
- Multi-language and character-consistent art pipeline (model sheets, zero-text art separation so one art set outputs multiple language editions, and automated QA gates).
- Automated Amazon A+ Content specs and series cross-link workflows (exact pixel sizes, cross-marketplace duplication shortcuts, and Author Central setup).
- Battle-tested Amazon Ads launch, harvest, and scale playbook (14-day Auto discovery to Manual Exact/Phrase/Competitor ASIN harvesting, CPC floor calibration, negative keyword lists, stripping Amazon's auto-checked high-traffic bid rules, and launch budget guardrails).
- Browser automation and human-in-the-loop approval SOP for KDP publishing and ad management.
