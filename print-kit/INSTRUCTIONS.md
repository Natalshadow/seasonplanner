# Winter 2026-27 Hobonichi refill — print kit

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
- `notebook.pdf` — all 128 pages at exact page size
- `preview.pdf` — one sample of each page type
- `print_odd.pdf` — **32 A4 sheets**, front side (odd notebook pages)
- `print_even.pdf` — **32 A4 sheets**, back side (even notebook pages)
- `print_even_rot180.pdf` — same as even, rotated 180° (use if backs print upside down)
- `print_guide.py` — interactive step-by-step printing guide. Run `python print_guide.py` and press Enter between steps; it walks you through the duplex test, cutting, stacking and binding.
- `generate.py` — regenerates all PDFs (requires reportlab)

## Printing (EcoTank, manual duplex)
1. Printer settings: A4, **Actual size / 100%**, single-sided, no "fit to page".
2. **Pass 1:** print all 32 sheets of `print_odd.pdf`.
3. **Pass 2 (test one sheet first):** reload one printed sheet and print page 1 of `print_even.pdf` on the back.
   - Back upside down → use `print_even_rot180.pdf` instead.
   - Back mirrored → flip the sheets the other way (over the top edge instead of the side) and retest.
   - Correct → print the remaining even sheets.
4. Each A4 sheet's top margin label says which notebook pages are in the top and bottom slots.

## Cutting
- Cut each notebook page out on the **crop marks**; cut the middle on the **dashed line** (there is a 12 pt gap so the cut never shaves a page).
- Each cut piece is **5.1 × 7.5 in once rotated 90° clockwise** — rotate every piece the same way so all headers are upright.

## Stacking and binding (staple or thread)
Because pages are cut into individual leaves and stacked (not folded signatures), reading order is simply 1, 2, 3, 4…:
1. Sheet 1: top-slot leaf (pages 1 front / 2 back), then bottom-slot leaf (pages 3 / 4).
2. Sheet 2: top-slot leaf (pages 5 / 6), then bottom-slot leaf (pages 7 / 8).
3. Continue sheet by sheet through all 32 sheets (64 leaves).
4. Stack all leaves in that order and bind along the **left spine**: 2 staples (top + bottom) or thread through 3 punched holes.

For easier writing, consider binding each month as its own section instead of one thick 128-page block.
