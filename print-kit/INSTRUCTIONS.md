# Winter 2026-27 Hobonichi refill — single-file print kit

Season: **winter solstice Dec 21, 2026 → spring equinox Mar 20, 2027** (90 daily pages).
Notebook page size: **5.1 × 7.5 in** (exact Endless Explorer dimensions). Printed 2-up on A4 at 100%.

## Contents — 128 notebook pages in reading order
- 4 monthly calendar pages (Dec 2026, Jan/Feb/Mar 2027), full 1–31 grids
- 4 monthly objectives pages (intention, top 3 objectives, key dates, habits)
- 4 monthly debrief pages (scorecard, highlights, lessons, carry-over)
- 13 weekly briefing pages + 13 weekly debrief pages (season weeks run Mon–Sun from Dec 21; week 13 is Mar 15–20)
- 90 daily pages (no vertical timeline)

Monthly pages are inserted at each calendar-month boundary; each weekly briefing opens its week and each weekly debrief closes it.

## Files
- `notebook.pdf` — all 128 pages at exact page size (for digital reading/reference)
- `preview.pdf` — one sample of each page type
- `print_all.pdf` — **the single file to print**: 64 A4 pages = 32 sheets × 2 sides, interleaved front/back
- `print_all_rot180.pdf` — same file with the back sides rotated 180° (only if backs print upside down)
- `print_guide.py` — interactive step-by-step guide. Run `python print_guide.py` and press Enter between steps.
- `generate.py` — regenerates all PDFs (requires reportlab)

## How the single file works
The file alternates **front, back, front, back** per sheet:
- File page 1 = sheet 1 front, file page 2 = sheet 1 back, file page 3 = sheet 2 front, …
- So **odd file pages = all front sides**, **even file pages = all back sides**.

**Reading direction on each side:** once a cut page is rotated upright (90° clockwise), the **bottom slot is on the left** and the **top slot on the right**. The slots are assigned so every printed side reads **chronologically left to right**. Each side shows every other notebook page (fronts: odd pages, backs: even pages) — that is expected, because each cut leaf needs consecutive front/back pages.

## Printing (manual odd/even, same stack)
1. Printer settings: A4, **Actual size / 100%**, single-sided, no "fit to page".
2. **Pass 1:** open `print_all.pdf` and choose **odd pages** in the printer dialog.
   This prints file pages 1, 3, 5, … 63 = all 32 front sides.
3. **Pass 2:** keep the **same stack** and choose **even pages**, printing `print_all.pdf` again.
   This prints file pages 2, 4, 6, … 64 = all 32 back sides, each onto the matching front.
4. **Check the back of sheet 1:**
   - Upside down → redo pass 2 using the **even pages of `print_all_rot180.pdf`** (its fronts are identical).
   - Mirrored → flip the whole stack the other way (over the top edge instead of the side) and redo pass 2.
5. Each sheet's top margin label shows the file page number, sheet number, and which notebook pages are in the top and bottom slots.

## Cutting
- Cut each notebook page out on the **crop marks**; cut the middle on the **dashed line** (there is a 12 pt gap so the cut never shaves a page).
- Each cut piece is **5.1 × 7.5 in once rotated 90° clockwise** — rotate every piece the same way so all headers are upright.

## Stacking and binding (staple or thread)
Because pages are cut into individual leaves and stacked (not folded signatures), reading order is simply 1, 2, 3, 4…:
1. Sheet 1: **bottom-slot leaf first** (pages 1 front / 2 back), then **top-slot leaf** (pages 3 / 4).
2. Sheet 2: bottom-slot leaf (pages 5 / 6), then top-slot leaf (pages 7 / 8).
3. Continue sheet by sheet through all 32 sheets (64 leaves).
4. Stack all leaves in that order and bind along the **left spine**: 2 staples (top + bottom) or thread through 3 punched holes.

Example, sheet 24: front side shows 24 Feb (bottom slot, left) and 26 Feb (top slot, right); back side shows 25 Feb (bottom slot, left) and 27 Feb (top slot, right). After cutting, the bottom-slot leaf (24/25 Feb) goes before the top-slot leaf (26/27 Feb), so the bound spreads read 25 Feb | 26 Feb and 27 Feb | 28 Feb — always forward in time.

For easier writing, consider binding each month as its own section instead of one thick 128-page block.
