# Winter 2026-27 Hobonichi refill — saddle-stitch booklet print kit

Season: **winter solstice Dec 21, 2026 → spring equinox Mar 20, 2027** (90 daily pages).
Notebook page size: **5.1 × 7.5 in** (exact Endless Explorer dimensions).
128 pages → **32 A4 landscape sheets**, each folded in half, nested, and **stapled through the middle fold**. You add your own covers.

## Contents — 128 notebook pages in reading order
- 4 monthly calendar pages (Dec 2026, Jan/Feb/Mar 2027), full 1–31 grids
- 4 monthly objectives pages (intention, top 3 objectives, key dates, habits)
- 4 monthly debrief pages (scorecard, highlights, lessons, carry-over)
- 13 weekly briefing pages + 13 weekly debrief pages (season weeks run Mon–Sun from Dec 21; week 13 is Mar 15–20)
- 90 daily pages (no vertical timeline)

## Files
- `notebook.pdf` — all 128 pages at exact page size (for digital reading/reference)
- `preview.pdf` — one sample of each page type
- `print_all.pdf` — **the single file to print**: 64 A4 **landscape** pages = 32 sheets × 2 sides (outer/inner), interleaved
- `print_all_rot180.pdf` — same file with the inner sides rotated 180° (only if inner sides print upside down)
- `print_guide.py` — interactive step-by-step guide. Run `python print_guide.py` and press Enter between steps.
- `generate.py` — regenerates all PDFs (requires reportlab)

## How the single file works
The file alternates **OUTER, INNER** per sheet:
- File page 1 = sheet 1 outer, file page 2 = sheet 1 inner, file page 3 = sheet 2 outer, …
- So **odd file pages = all outer sides**, **even file pages = all inner sides**.

Sheet page assignment (left | right on each side):
- Sheet 1: outer 128 | 1, inner 2 | 127
- Sheet 2: outer 126 | 3, inner 4 | 125
- …
- Sheet 32 (innermost): outer 66 | 63, inner 64 | 65

## Printing (manual odd/even, same stack)
1. Printer settings: **A4 landscape**, **Actual size / 100%**, single-sided, no "fit to page".
2. **Pass 1:** open `print_all.pdf` and choose **odd pages**. This prints file pages 1, 3, … 63 = all 32 outer sides.
3. **Pass 2:** keep the **same stack** and choose **even pages**, printing `print_all.pdf` again. This prints file pages 2, 4, … 64 = all 32 inner sides.
4. **Test by folding sheet 1:** outside should show 128 | 1, inside 2 | 127, all upright.
   - Inner side upside down → redo pass 2 using the **even pages of `print_all_rot180.pdf`**.
   - Mirrored → flip the whole stack the other way (over the top edge instead of the side) and redo pass 2.
5. Each sheet's top margin label shows the file page number, sheet number, and the left/right notebook pages.

## Folding, nesting and binding
1. **Fold** each sheet on the **dashed middle line**.
2. **Trim** each folded sheet to **5.1 × 7.5 in** on the **crop marks** (the excess margins are cut away).
3. **Nest** the sheets in order: sheet 1 outermost → sheet 32 innermost.
4. **Staple through the middle fold**: 2 staples (near the top and bottom of the fold), or thread through 3 holes along the fold.
5. Add your own covers.

For easier writing, you can also fold and bind each month's sheets as a separate section.
