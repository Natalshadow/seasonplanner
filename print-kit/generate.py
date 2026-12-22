from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color
from datetime import date, timedelta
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
DAYS = [SEASON_START + timedelta(days=i) for i in range(TOTAL_DAYS)]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)


def season_day(d):
    return (d - SEASON_START).days + 1


def season_week(d):
    return (d - SEASON_START).days // 7 + 1


def week_bounds(n):
    start = SEASON_START + timedelta(weeks=n - 1)
    end = min(start + timedelta(days=6), SEASON_END)
    return start, end


def page_header(c, title, right2, title_font=18):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", title_font)
    c.drawString(M, H - M - 18, title)
    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, H - M - 10, "WINTER 2026-27")
    c.drawRightString(W - M, H - M - 22, right2)
    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.line(M, H - M - 30, W - M, H - M - 30)


def footer(c, left):
    c.setStrokeColor(INK)
    c.setLineWidth(0.6)
    c.line(M, 42, W - M, 42)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 7)
    c.drawString(M, 30, left)
    c.setFont("Helvetica", 7)
    c.drawRightString(W - M, 30, "WINTER 2026-27")


def section(c, label, top_y, n_lines, step=22, numbered=False):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(M, top_y, label)
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.4)
    y = top_y - 16
    for i in range(n_lines):
        x0 = M
        if numbered:
            c.setFillColor(INK)
            c.setFont("Helvetica", 8)
            c.drawString(M, y, "%d." % (i + 1))
            x0 = M + 16
        c.line(x0, y, W - M, y)
        y -= step
    return y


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

    footer(c, "WEEK %d - DAILY" % season_week(d))


def draw_month(c, year, month):
    page_header(c, "%s %d" % (calendar.month_name[month].upper(), year), "MONTHLY OVERVIEW")

    weeks = calendar.monthcalendar(year, month)
    rows = len(weeks)
    cols = 7
    grid_top = H - M - 56
    grid_bottom = 48
    grid_h = grid_top - grid_bottom
    row_h = grid_h / rows
    col_w = (W - 2 * M) / cols

    c.setFillColor(INK)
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

    footer(c, "MONTHLY CALENDAR")


def draw_objectives(c, year, month):
    title = "%s %d" % (calendar.month_name[month].upper(), year)
    page_header(c, title, "MONTHLY OBJECTIVES")
    y = H - M - 48
    y = section(c, "INTENTION / THEME", y, 2, step=24)
    y = section(c, "TOP 3 OBJECTIVES", y - 12, 3, step=26, numbered=True)
    y = section(c, "KEY DATES & COMMITMENTS", y - 12, 4)
    section(c, "HABITS TO TRACK", y - 12, 3)
    footer(c, "MONTHLY OBJECTIVES")


def draw_month_debrief(c, year, month):
    title = "%s %d" % (calendar.month_name[month].upper(), year)
    page_header(c, title, "MONTHLY DEBRIEF")
    y = H - M - 48
    y = section(c, "OBJECTIVES SCORECARD", y, 3, step=24, numbered=True)
    y = section(c, "HIGHLIGHTS & LOWLIGHTS", y - 12, 3)
    y = section(c, "LESSONS LEARNED", y - 12, 3)
    section(c, "CARRY INTO NEXT MONTH", y - 12, 3)
    footer(c, "MONTHLY DEBRIEF")


def week_strip(c, start):
    col_w = (W - 2 * M) / 7
    x = M
    for i in range(7):
        d = start + timedelta(days=i)
        if d > SEASON_END:
            break
        c.setStrokeColor(LIGHT)
        c.setLineWidth(0.5)
        c.rect(x, 442, col_w, 22, stroke=1, fill=0)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 6.5)
        c.drawCentredString(x + col_w / 2, 450, "%s %d" % (d.strftime("%a").upper(), d.day))
        x += col_w


def draw_briefing(c, n):
    start, end = week_bounds(n)
    title = "WEEK %d - %s TO %s" % (n, start.strftime("%b %d").upper(), end.strftime("%b %d").upper())
    page_header(c, title, "WEEKLY BRIEFING", title_font=16)
    week_strip(c, start)
    y = 428
    y = section(c, "WEEK INTENTION", y, 2)
    y = section(c, "LINK TO MONTHLY OBJECTIVES", y - 12, 2)
    y = section(c, "TOP 3 THIS WEEK", y - 12, 3, step=24, numbered=True)
    section(c, "APPOINTMENTS & KEY DATES", y - 12, 3)
    footer(c, "WEEK %d - WEEKLY BRIEFING" % n)


def draw_weekly_debrief(c, n):
    start, end = week_bounds(n)
    title = "WEEK %d - %s TO %s" % (n, start.strftime("%b %d").upper(), end.strftime("%b %d").upper())
    page_header(c, title, "WEEKLY DEBRIEF", title_font=16)
    week_strip(c, start)
    y = 428
    y = section(c, "WINS", y, 3)
    y = section(c, "WHAT DIDN'T WORK", y - 12, 3)
    y = section(c, "OBJECTIVES CHECK", y - 12, 3, numbered=True)
    section(c, "CARRY INTO NEXT WEEK", y - 12, 3)
    footer(c, "WEEK %d - WEEKLY DEBRIEF" % n)


def build_full_pages():
    pages = []
    total_weeks = season_week(SEASON_END)
    for d in DAYS:
        if d == SEASON_START or d.day == 1:
            pages.append(("calendar", (lambda c, y=d.year, m=d.month: draw_month(c, y, m))))
            pages.append(("objectives", (lambda c, y=d.year, m=d.month: draw_objectives(c, y, m))))
        if (d - SEASON_START).days % 7 == 0:
            n = season_week(d)
            pages.append(("briefing", (lambda c, n=n: draw_briefing(c, n))))
        pages.append(("daily", (lambda c, d=d: draw_daily(c, d))))
        if (d - SEASON_START).days % 7 == 6 or d == SEASON_END:
            n = season_week(d)
            pages.append(("weekly_debrief", (lambda c, n=n: draw_weekly_debrief(c, n))))
        if d.day == calendar.monthrange(d.year, d.month)[1] or d == SEASON_END:
            pages.append(("month_debrief", (lambda c, y=d.year, m=d.month: draw_month_debrief(c, y, m))))
    assert len([p for p in pages if p[0] == "briefing"]) == total_weeks
    return pages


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


def impose_all(path, full_pages, rotate_back=False):
    # File order: sheet 1 front, sheet 1 back, sheet 2 front, sheet 2 back, ...
    # Odd file pages = all fronts, even file pages = all backs.
    # Printing this file twice (odd pages, then even pages, same stack) gives the full notebook.
    fronts = [(str(i + 1), full_pages[i][1]) for i in range(0, len(full_pages), 2)]
    backs = [(str(i + 2), full_pages[i + 1][1]) for i in range(0, len(full_pages), 2)]
    c = canvas.Canvas(path, pagesize=(A4W, A4H))
    rx = (A4W - H) / 2
    total_h = W * 2 + GAP
    base = (A4H - total_h) / 2
    bottom_ry = base
    top_ry = base + W + GAP
    n_sheets = len(fronts) // 2
    for k in range(n_sheets):
        for side in ("FRONT", "BACK"):
            source = fronts if side == "FRONT" else backs
            # After cutting and rotating upright, the bottom slot is on the LEFT
            # and the top slot on the RIGHT. Put the earlier page in the bottom
            # slot so every printed side reads chronologically left to right.
            # Leaves: bottom slot = earlier leaf, top slot = later leaf.
            # Stack bottom-slot leaf first, then top-slot leaf.
            top = source[2 * k + 1]
            bottom = source[2 * k]
            file_page = 2 * k + (1 if side == "FRONT" else 2)
            rotate = rotate_back and side == "BACK"
            if rotate:
                c.saveState()
                c.translate(A4W, A4H)
                c.rotate(180)
            c.setFillColor(INK)
            c.setFont("Helvetica", 6.5)
            label = "FILE PAGE %d - SHEET %d - %s / %s PASS - TOP SLOT = NOTEBOOK PAGE %s - BOTTOM SLOT = NOTEBOOK PAGE %s" % (
                file_page, k + 1, side, "ODD" if side == "FRONT" else "EVEN", top[0], bottom[0])
            c.drawString(rx, A4H - 28, label)
            c.setFont("Helvetica", 6)
            c.drawString(rx, 22, "Cut on crop marks and dashed line. Rotate each cut page 90 deg clockwise. Stack bottom slot, then top slot.")
            draw_slot(c, top[1], rx, top_ry)
            draw_slot(c, bottom[1], rx, bottom_ry)
            c.setStrokeColor(MID)
            c.setLineWidth(0.4)
            c.setDash(3, 3)
            cut_y = bottom_ry + W + GAP / 2
            c.line(rx, cut_y, rx + H, cut_y)
            c.setDash()
            if rotate:
                c.restoreState()
            c.showPage()
    c.save()


def main():
    full_pages = build_full_pages()
    print("TOTAL NOTEBOOK PAGES:", len(full_pages))
    kinds = {}
    for kind, _ in full_pages:
        kinds[kind] = kinds.get(kind, 0) + 1
    print("PAGE TYPES:", kinds)

    c = canvas.Canvas(os.path.join(OUT, "notebook.pdf"), pagesize=(W, H))
    for _, fn in full_pages:
        fn(c)
        c.showPage()
    c.save()

    preview_fns = []
    seen = set()
    for kind, fn in full_pages:
        if kind not in seen:
            preview_fns.append(fn)
            seen.add(kind)
    preview_fns.append((lambda c: draw_daily(c, SEASON_END)))
    c = canvas.Canvas(os.path.join(OUT, "preview.pdf"), pagesize=(W, H))
    for fn in preview_fns:
        fn(c)
        c.showPage()
    c.save()
    print("PREVIEW PAGES:", len(preview_fns))

    impose_all(os.path.join(OUT, "print_all.pdf"), full_pages)
    impose_all(os.path.join(OUT, "print_all_rot180.pdf"), full_pages, rotate_back=True)

    for f in sorted(os.listdir(OUT)):
        print(f)


main()
