from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color
from datetime import date
import calendar
import os

W, H = 5.1 * 72, 7.5 * 72  # notebook page: 367.2 x 540 pt
A4W, A4H = 595.27, 841.89
M = 28
GAP = 12

INK = Color(0, 0, 0)
LIGHT = Color(0.78, 0.78, 0.78)
FAINT = Color(0.90, 0.90, 0.90)
MID = Color(0.45, 0.45, 0.45)
WEEKEND = Color(0.955, 0.955, 0.955)

SEASON_START = date(2026, 12, 21)
SEASON_END = date(2027, 3, 20)
TOTAL_DAYS = (SEASON_END - SEASON_START).days + 1

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)


def season_day(d):
    return (d - SEASON_START).days + 1


def season_week(d):
    return (d - SEASON_START).days // 7 + 1


def draw_daily(c, d):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(M, H - M - 8, d.strftime("%A").upper())

    c.setFont("Helvetica-Bold", 32)
    c.drawString(M, H - M - 48, str(d.day))
    num_w = c.stringWidth(str(d.day), "Helvetica-Bold", 32)

    c.setFont("Helvetica-Bold", 11)
    c.drawString(M + num_w + 8, H - M - 30, d.strftime("%B").upper())
    c.setFont("Helvetica", 9)
    c.drawString(M + num_w + 8, H - M - 44, str(d.year))

    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, H - M - 8, "WINTER 2026-27")
    c.drawRightString(W - M, H - M - 20, "DAY %d / %d" % (season_day(d), TOTAL_DAYS))
    if d == SEASON_START:
        c.setFont("Helvetica-Bold", 7)
        c.drawRightString(W - M, H - M - 48, "WINTER SOLSTICE - SEASON START")
    elif d == SEASON_END:
        c.setFont("Helvetica-Bold", 7)
        c.drawRightString(W - M, H - M - 48, "SPRING EQUINOX - SEASON END")

    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.line(M, H - M - 58, W - M, H - M - 58)

    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.4)
    y = H - M - 80
    while y > 52:
        c.line(M, y, W - M, y)
        y -= 20

    c.setStrokeColor(INK)
    c.setLineWidth(0.6)
    c.line(M, 42, W - M, 42)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 7)
    c.drawString(M, 30, "WEEK %d - DAILY" % season_week(d))
    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, 30, "WINTER 2026-27")


def draw_month(c, year, month):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(M, H - M - 18, "%s %d" % (calendar.month_name[month].upper(), year))
    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, H - M - 10, "WINTER 2026-27")
    c.drawRightString(W - M, H - M - 22, "MONTHLY OVERVIEW")

    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.line(M, H - M - 30, W - M, H - M - 30)

    weeks = calendar.monthcalendar(year, month)
    rows = len(weeks)
    cols = 7
    grid_top = H - M - 56
    grid_bottom = 48
    grid_h = grid_top - grid_bottom
    row_h = grid_h / rows
    col_w = (W - 2 * M) / cols

    c.setFont("Helvetica-Bold", 6.5)
    for i, name in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]):
        cx = M + i * col_w + col_w / 2
        c.drawCentredString(cx, grid_top + 6, name)

    for r in range(rows):
        for col in range(5, cols):
            c.setFillColor(WEEKEND)
            c.rect(M + col * col_w, grid_top - (r + 1) * row_h, col_w, row_h, stroke=0, fill=1)

    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.5)
    for r in range(rows + 1):
        y = grid_top - r * row_h
        c.line(M, y, W - M, y)
    for col in range(cols + 1):
        x = M + col * col_w
        c.line(x, grid_top, x, grid_bottom)

    for r, week in enumerate(weeks):
        for col, day_num in enumerate(week):
            if day_num == 0:
                continue
            d = date(year, month, day_num)
            cx = M + col * col_w
            cell_top = grid_top - r * row_h
            cell_bottom = cell_top - row_h
            c.setFillColor(INK)
            c.setFont("Helvetica-Bold", 7.5)
            c.drawString(cx + 3, cell_top - 11, str(day_num))
            if d == SEASON_START:
                c.setFont("Helvetica-Bold", 5)
                c.drawString(cx + 3, cell_top - 20, "SOLSTICE")
            elif d == SEASON_END:
                c.setFont("Helvetica-Bold", 5)
                c.drawString(cx + 3, cell_top - 20, "EQUINOX")
            c.setStrokeColor(FAINT)
            c.setLineWidth(0.35)
            y = cell_top - 28
            while y > cell_bottom + 6:
                c.line(cx + 3, y, cx + col_w - 3, y)
                y -= 12

    c.setStrokeColor(INK)
    c.setLineWidth(0.6)
    c.line(M, 40, W - M, 40)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 7)
    c.drawString(M, 28, "MONTHLY CALENDAR")
    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, 28, "WINTER 2026-27")


def crop_marks(c, rx, ry, rw, rh):
    c.setStrokeColor(MID)
    c.setLineWidth(0.4)
    L = 8
    for x in (rx, rx + rw):
        for y in (ry, ry + rh):
            dx = -L if x == rx else L
            dy = -L if y == ry else L
            c.line(x, y, x + dx, y)
            c.line(x, y, x, y + dy)


def draw_slot(c, draw_fn, rx, ry):
    rw, rh = H, W  # rotated region: 540 wide x 367.2 tall
    c.saveState()
    c.translate(rx + rw, ry)
    c.rotate(90)
    draw_fn(c)
    c.restoreState()
    crop_marks(c, rx, ry, rw, rh)


def impose(path, pages, side_label, rotate180=False):
    # pages: list of (label, draw_fn) in notebook order for this pass.
    # Each A4 sheet carries 2 notebook pages: first in TOP slot, second in BOTTOM slot.
    c = canvas.Canvas(path, pagesize=(A4W, A4H))
    rx = (A4W - H) / 2
    total_h = W * 2 + GAP
    base = (A4H - total_h) / 2
    bottom_ry = base
    top_ry = base + W + GAP
    for k in range(0, len(pages), 2):
        sheet = k // 2 + 1
        pair = pages[k:k + 2]
        if rotate180:
            c.saveState()
            c.translate(A4W, A4H)
            c.rotate(180)
        c.setFillColor(INK)
        c.setFont("Helvetica", 6.5)
        label = "SHEET %d - %s - TOP SLOT = NOTEBOOK PAGE %s - BOTTOM SLOT = NOTEBOOK PAGE %s" % (
            sheet, side_label, pair[0][0], pair[1][0])
        c.drawString(rx, A4H - 28, label)
        c.setFont("Helvetica", 6)
        c.drawString(rx, 22, "Cut on crop marks and dashed line. Rotate each cut page 90 deg clockwise. Stack top slot, then bottom slot.")
        draw_slot(c, pair[0][1], rx, top_ry)
        draw_slot(c, pair[1][1], rx, bottom_ry)
        c.setStrokeColor(MID)
        c.setLineWidth(0.4)
        c.setDash(3, 3)
        cut_y = bottom_ry + W + GAP / 2
        c.line(rx, cut_y, rx + H, cut_y)
        c.setDash()
        if rotate180:
            c.restoreState()
        c.showPage()
    c.save()


def main():
    preview_pages = [
        lambda c: draw_month(c, 2026, 12),
        lambda c: draw_daily(c, date(2026, 12, 21)),
        lambda c: draw_daily(c, date(2026, 12, 22)),
        lambda c: draw_month(c, 2027, 1),
        lambda c: draw_daily(c, date(2027, 1, 1)),
        lambda c: draw_month(c, 2027, 2),
        lambda c: draw_month(c, 2027, 3),
        lambda c: draw_daily(c, date(2027, 3, 20)),
    ]

    c = canvas.Canvas(os.path.join(OUT, "preview.pdf"), pagesize=(W, H))
    for fn in preview_pages:
        fn(c)
        c.showPage()
    c.save()

    odd_numbered = [(str(i + 1), preview_pages[i]) for i in range(0, len(preview_pages), 2)]
    even_numbered = [(str(i + 2), preview_pages[i + 1]) for i in range(0, len(preview_pages), 2)]

    impose(os.path.join(OUT, "print_odd.pdf"), odd_numbered, "FRONT / ODD PASS")
    impose(os.path.join(OUT, "print_even.pdf"), even_numbered, "BACK / EVEN PASS")
    impose(os.path.join(OUT, "print_even_rot180.pdf"), even_numbered, "BACK / EVEN PASS", rotate180=True)

    print("TOTAL_DAYS", TOTAL_DAYS)
    for f in sorted(os.listdir(OUT)):
        print(f)


main()
