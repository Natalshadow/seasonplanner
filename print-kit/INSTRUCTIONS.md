# Winter 2026-27 Hobonichi refill — print kit

Season: **winter solstice Dec 21, 2026 → spring equinox Mar 20, 2027** (90 daily pages).
Notebook page size: **5.1 × 7.5 in** (exact Endless Explorer dimensions). Printed 2-up on A4 at 100%.

## Files
- `preview.pdf` — 8 sample notebook pages at exact page size (calendars + daily pages).
- `print_odd.pdf` — A4 sheets, front side (odd notebook pages).
- `print_even.pdf` — A4 sheets, back side (even notebook pages).
- `print_even_rot180.pdf` — same as even, rotated 180° (use if backs print upside down).
- `generate.py` — regenerates everything (requires reportlab).
- `print_guide.py` — interactive step-by-step printing guide. Run `python print_guide.py` and press Enter between steps; it walks you through the duplex test, cutting, stacking and binding.

## Printing (EcoTank, manual duplex)
1. Printer settings: A4, **Actual size / 100%**, single-sided, no "fit to page".
2. **Pass 1:** print all of `print_odd.pdf`.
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
3. Continue sheet by sheet.
4. Stack all leaves in that order and bind along the **left spine**: 2 staples (top + bottom) or thread through 3 punched holes.

For the full ~90+ page season, consider binding each month as its own section so the notebook stays easy to write in.
