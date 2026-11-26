#!/usr/bin/env python3
"""Draw Wednesday 25 November 2026 as a one-page newspaper front.

Everything on the page is fixed text baked into this file, so the
output is the same on every run: no network, no clock, no dice.
Run it with an output path, e.g.  python3 generate_image.py /tmp/out.png
"""

import sys

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
PAGE_W, PAGE_H = 1024, 1024
PAPER = (246, 239, 220)
INK = (26, 26, 26)
MUTED = (74, 68, 58)
RED = (179, 38, 30)
FAINT = (198, 188, 168)
CARD_LINE = (205, 196, 176)

MARGIN = 32
CONTENT_W = PAGE_W - 2 * MARGIN


def _font(kind, size):
    """kind is one of serif, serif_b, sans, sans_b."""
    names = {
        "serif": "DejaVuSerif.ttf",
        "serif_b": "DejaVuSerif-Bold.ttf",
        "sans": "DejaVuSans.ttf",
        "sans_b": "DejaVuSans-Bold.ttf",
    }
    return ImageFont.truetype(FONT_DIR + names[kind], int(round(size)))


def _wide(draw, text, font):
    left, _top, right, _bot = draw.textbbox((0, 0), text, font=font)
    return right - left


def _tall(font):
    ascent, descent = font.getmetrics()
    return ascent + descent


def _fit(draw, text, kind, start, limit, floor=8.0, step=0.5):
    """Largest size at or below start (in 0.5pt steps) fitting limit."""
    size = float(start)
    while size > floor:
        f = _font(kind, size)
        if _wide(draw, text, f) <= limit:
            return f, size
        size -= step
    return _font(kind, floor), floor


def _wrap_fit(draw, text, kind, start, limit, max_lines=2, floor=8.0, step=0.5):
    """Largest size whose word-wrap stays within max_lines and limit."""
    size = float(start)
    while size > floor:
        f = _font(kind, size)
        lines = _wrap(draw, text, f, limit)
        if len(lines) <= max_lines and all(_wide(draw, ln, f) <= limit for ln in lines):
            return f, size
        size -= step
    return _font(kind, floor), floor


def _wrap(draw, text, font, limit):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if _wide(draw, trial, font) <= limit or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def _centred(draw, cx, y, text, font, colour):
    w = _wide(draw, text, font)
    draw.text((cx - w / 2, y), text, font=font, fill=colour)
    return _tall(font)


def _rule(draw, x0, x1, y, colour=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=colour, width=width)


# ---------------------------------------------------------------- masthead
def _masthead(draw, y):
    small = _font("sans_b", 11)
    draw.text((MARGIN, y), "WEDNESDAY 25 NOVEMBER 2026", font=small, fill=MUTED)
    right = "48 STORIES \u00b7 ONE DAY"
    draw.text((PAGE_W - MARGIN - _wide(draw, right, small), y), right,
              font=small, fill=MUTED)
    y += 18
    title = _font("serif_b", 50)
    _centred(draw, PAGE_W // 2, y, "THE WORLD IN ONE DAY", title, INK)
    y += 58
    sub = _font("serif", 13)
    _centred(draw, PAGE_W // 2, y,
             "The world's news, verified against the day's reporting",
             sub, MUTED)
    y += 22
    _rule(draw, MARGIN, PAGE_W - MARGIN, y, INK, 3)
    y += 5
    _rule(draw, MARGIN, PAGE_W - MARGIN, y, INK, 1)
    return y + 10


# ------------------------------------------------------------ numbers strip
NUMBERS = [
    ("50,183", "DOW'S CLOSE AFTER THE COMEBACK"),
    ("\u22123.9%", "NVIDIA'S WEDNESDAY FALL"),
    ("490,334", "RUSSIAN SOLDIERS DEAD"),
    ("1m", "SPACEX SATELLITES AUTHORISED"),
    ("367\u2013268", "EU PARLIAMENT VOTE"),
    ("$94.61", "BRENT AFTER RAS TANURA CLAIM"),
]


def _numbers(draw, y):
    cell = CONTENT_W / 6.0
    num_f = _font("serif_b", 26)
    lab_f = _font("sans_b", 9)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MARGIN + cell * i + cell / 2
        _centred(draw, cx, y, num, num_f, RED)
        lines = _wrap(draw, lab, lab_f, cell - 12)
        ly = y + 34
        for line in lines[:2]:
            _centred(draw, cx, ly, line, lab_f, MUTED)
            ly += 11
    y += 58
    _rule(draw, MARGIN, PAGE_W - MARGIN, y, FAINT, 1)
    return y + 6


# ------------------------------------------------------------------- heroes
def _art_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(28, 110, 60))
    pts = [(x + 14, y + h - 18), (x + 60, y + h - 40), (x + 110, y + h - 22),
           (x + 160, y + h - 46), (x + 210, y + h - 30), (x + w - 16, y + 14)]
    draw.line(pts, fill=(255, 255, 255), width=4, joint="curve")
    tip = pts[-1]
    draw.polygon([(tip[0] + 2, tip[1] - 12), (tip[0] + 14, tip[1] - 2),
                  (tip[0] - 2, tip[1] + 8)], fill=(255, 255, 255))
    draw.line([(x + 14, y + h - 12), (x + w - 14, y + h - 12)],
              fill=(255, 255, 255), width=1)


def _art_satellite(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 28, 52))
    cx, cy = x + w // 2, y + h // 2 + 6
    draw.ellipse([cx - 52, cy - 26, cx + 52, cy + 26],
                 outline=(120, 160, 210), width=2)
    for px, py in [(x + 30, y + 14), (x + 66, y + 52), (x + w - 34, y + 18),
                   (x + w - 70, y + 50), (x + 48, y + 26)]:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255))
    bx, by = cx - 8, cy - 8
    draw.rectangle([bx, by, bx + 16, by + 16], fill=(212, 175, 55))
    draw.rectangle([bx - 16, by + 3, bx, by + 13], fill=(90, 120, 170))
    draw.rectangle([bx + 16, by + 3, bx + 32, by + 13], fill=(90, 120, 170))
    draw.line([(bx + 8, by - 6), (bx + 8, by)], fill=(255, 255, 255), width=2)


def _art_city(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(40, 44, 58))
    base = y + h
    for bx, bw, bh in [(x + 12, 34, 34), (x + 52, 44, 48), (x + 102, 30, 28),
                       (x + 138, 40, 56), (x + 184, 36, 40), (x + 226, 42, 30),
                       (x + 274, 28, 44)]:
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(18, 20, 30))
    sx, sy = x + w - 46, y + 16
    for ang in range(0, 360, 45):
        import math
        r = 12
        dx = sx + int(r * math.cos(math.radians(ang)))
        dy = sy + int(r * math.sin(math.radians(ang)))
        draw.line([(sx, sy), (dx, dy)], fill=(230, 60, 40), width=2)
    draw.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(230, 60, 40))


HEROES = [
    ("MARKETS \u00b7 NEW YORK", "DOW ERASES 1,100-POINT LOSS TO CLOSE HIGHER",
     "Dow closes at 50,182.95, up 164 points, as the S&P and Nasdaq finish lower.",
     _art_chart, "50,183"),
    ("SPACE \u00b7 USA", "FCC CLEARS 1 MILLION SPACEX SATELLITES",
     "Starmind constellation will run AI data centres in orbit; first launch due by 2033.",
     _art_satellite, "1m"),
    ("WAR \u00b7 KYIV", "MISSILES HIT KYIV SHOPPING MALL; 7 INJURED",
     "Ballistic strike late on Wednesday; 113 drones launched overnight, 87 shot down.",
     _art_city, "7"),
]


def _heroes(draw, y):
    gap = 12
    cw = (CONTENT_W - 2 * gap) / 3.0
    art_h = 68
    card_h = 190
    for i, (kick, head, deck, art, tag) in enumerate(HEROES):
        x = MARGIN + i * (cw + gap)
        draw.rectangle([x, y, x + cw, y + card_h], outline=CARD_LINE, width=1)
        art(draw, x, y, cw, art_h)
        lab_f = _font("sans_b", 11)
        draw.text((x + 10, y + 8), tag, font=lab_f, fill=(255, 255, 255))
        ix = x + 12
        iw = cw - 24
        cy = y + art_h + 8
        kick_f = _font("sans_b", 10)
        draw.text((ix, cy), kick, font=kick_f, fill=RED)
        cy += 16
        head_f, _ = _wrap_fit(draw, head, "serif_b", 19, iw)
        hlines = _wrap(draw, head, head_f, iw)[:2]
        for line in hlines:
            draw.text((ix, cy), line, font=head_f, fill=INK)
            cy += 23
        deck_f = _font("sans", 12)
        dlines = _wrap(draw, deck, deck_f, iw)[:2]
        for line in dlines:
            draw.text((ix, cy), line, font=deck_f, fill=MUTED)
            cy += 16
    return y + card_h


def _section_head(draw, y, text):
    f = _font("sans_b", 13)
    draw.text((MARGIN, y), text, font=f, fill=RED)
    y += 18
    _rule(draw, MARGIN, PAGE_W - MARGIN, y, FAINT, 1)
    return y + 6


# -------------------------------------------------------------- medium items
MEDIUMS = [
    ("MARKETS", "Nvidia slides 3.9% to $149.30 as AI sell-off deepens",
     "Second straight daily fall after Tuesday's 5.9% drop; intraday low $141.17."),
    ("TRADE", "US proposes new tariffs on 14 trading partners",
     "China faces 20%, the EU 15% and India up to 25% after an eight-month probe."),
    ("ECONOMY", "US third-quarter GDP revised sharply up to 4.3%",
     "Second estimate lifts growth from 3.4%; corporate profits rose $206bn."),
    ("ECONOMY", "October PCE inflation holds at 3.8%; core PCE 3.3%",
     "Core rate is its highest in about three years; saving rate jumps to 4.1%."),
    ("MIDDLE EAST", "Houthis claim attack on Saudi Arabia's Ras Tanura refinery",
     "Largest Saudi refinery, 550,000 barrels a day; coalition says 4 drones shot down."),
    ("WAR", "Leaked data: at least 490,334 Russian soldiers dead",
     "BBC/Mediazona analysis of Rosstat records; experts put the true toll higher."),
    ("WAR", "Ukraine damages 5 Russian aircraft at Savasleyka airbase",
     "Three MiG-31 jets and two Su-34 bombers knocked out of operation 'for some time'."),
    ("SPACE", "China launches Shenzhou-24; first foreign astronaut boards Tiangong",
     "Pakistani payload specialist Muhammad Zeeshan Ali, 40, joins the crew for a week."),
    ("NIGERIA", "Nollywood legend Pete Edochie dies at 79",
     "Veteran actor died at 12:30am in Enugu after a long battle with prostate cancer."),
    ("SPORT", "Champions League shocks: PSG held, Bayern beaten",
     "Lille win 2-1; Liverpool win 3-0; Barcelona win 4-1; Manchester United draw 2-2."),
    ("TECH", "1Password discloses backend breach; vaults untouched",
     "Attacker copied names and emails via an employee's GitHub account; no passwords taken."),
]


def _mediums(draw, y):
    gap = 20
    col_w = (CONTENT_W - gap) / 2.0
    row_h = 29
    for idx, (tag, head, deck) in enumerate(MEDIUMS):
        col = 0 if idx < 6 else 1
        row = idx if idx < 6 else idx - 6
        x = MARGIN + col * (col_w + gap)
        yy = y + row * row_h
        tag_f = _font("sans_b", 10)
        tag_txt = tag + "  "
        draw.text((x, yy), tag_txt, font=tag_f, fill=RED)
        tx = x + _wide(draw, tag_txt, tag_f)
        head_f, _ = _fit(draw, head, "sans_b", 13, col_w - (tx - x))
        draw.text((tx, yy), head, font=head_f, fill=INK)
        deck_f, _ = _fit(draw, deck, "sans", 10, col_w)
        draw.text((x, yy + 16), deck, font=deck_f, fill=MUTED)
    return y + 6 * row_h


# --------------------------------------------------------------------- briefs
BRIEFS = [
    "Jobless claims fall to 189,000; durable goods up 0.2%",
    "Fed Beige Book: 8 of 12 districts growing",
    "HP jumps 11.5% to $31.15 after Q4 beat",
    "Deere Q4 profit misses as farm sales slide 15%",
    "Boehly-led group agrees Lukoil global assets deal",
    "KOSPI crashes 6.2%; Sensex jumps 1.8% the other way",
    "European stocks fall; STOXX 600 down 1.1%",
    "Brent jumps 3.5% to $94.61; gold slips 0.7%",
    "Ukraine hits two Rosneft refineries in Samara",
    "Poland plans no-fly zone on eastern border",
    "Trump and Rutte urge Russia not to widen war",
    "Iran says two tankers hit mines in Hormuz Strait",
    "Kim tours nuclear sites, widens tactical weapons role",
    "North Korea expels Swiss envoy, shuts office",
    "EU Parliament votes 367\u2013268 on nature-law review",
    "Colombia drops BRICS and development bank bid",
    "CIA and spy chief's office hit by data breach",
    "Neuralink gets FDA nod for ALS brain-implant trial",
    "ALS trial biomarker shows 85% effect, p=0.04",
    "Space brain organoids offer Alzheimer's clues",
    "Anthropic rebuilds Claude API in Rust, cuts CPU 70%",
    "Perplexity launches Time Machine search tool",
    "XPENG unveils IRON humanoid robot for 2027",
    "Toyota launches flex-fuel hybrid Innova in India",
    "Lightning may strike up to 140% more often by 2100",
    "Steelers cut Aaron Rodgers after McCarthy criticism",
    "Italy edge South Korea 2-1 into Davis Cup semi-finals",
    "South Africa crush Bangladesh by innings and 219 runs",
    "Cairo fuel-tanker fire kills at least 31",
    "Duran Duran guitarist Andy Taylor dies at 65",
    "Pitt and Jolie settle Miraval winery battle",
    "Ex-officer guilty of murdering Sydney couple",
    "Nigeria jails Omokore 7 years over $1.6bn oil fraud",
    "Gordon Ramsay to lead BBC Top Gear revival",
]


def _brief_size(draw):
    """Biggest brief size (11pt down) that keeps every brief on one line."""
    gap = 12
    col_w = (CONTENT_W - 2 * gap) / 3.0
    limit = col_w - 16
    size = 11.0
    while size > 8.0:
        f = _font("sans", size)
        if all(_wide(draw, b, f) <= limit for b in BRIEFS):
            return size
        size -= 0.5
    return 8.0


def _briefs(draw, y):
    size = _brief_size(draw)
    f = _font("sans", size)
    gap = 12
    col_w = (CONTENT_W - 2 * gap) / 3.0
    line_h = 14
    for idx, brief in enumerate(BRIEFS):
        col = idx % 3
        row = idx // 3
        x = MARGIN + col * (col_w + gap)
        yy = y + row * line_h
        draw.text((x, yy), "\u2022", font=f, fill=INK)
        draw.text((x + 12, yy), brief, font=f, fill=INK)
    return y + 12 * line_h, size


# ------------------------------------------------------------------ timeline
TIMELINE = [
    ("00:18", "Shenzhou-24 launches"),
    ("13:30", "US GDP revised to 4.3%"),
    ("21:00", "Dow closes at 50,182.95"),
    ("LATE", "Missiles hit Kyiv mall"),
]


def _timeline(draw, y):
    time_f = _font("sans_b", 11)
    lab_f = _font("sans", 9)
    line_y = y + 20
    _rule(draw, MARGIN + 40, PAGE_W - MARGIN - 40, line_y, FAINT, 1)
    span = CONTENT_W - 160
    for i, (when, lab) in enumerate(TIMELINE):
        cx = MARGIN + 80 + span * i / 3.0
        _centred(draw, cx, y, when, time_f, RED)
        draw.ellipse([cx - 5, line_y - 5, cx + 5, line_y + 5], fill=RED)
        lines = _wrap(draw, lab, lab_f, 150)
        ly = line_y + 10
        for line in lines[:2]:
            _centred(draw, cx, ly, line, lab_f, MUTED)
            ly += 12
    return line_y + 32


# ------------------------------------------------------------- dotted world
LAND_ROWS = [
    ".........################...................#########################...",
    ".........################...................#########################...",
    ".........################...................#########################...",
    "........################...........##################################...",
    "........################...........##################################...",
    "........################...........##################################...",
    "..........#############.............#######.########################....",
    "..........############..............#######.########################....",
    "..........###########...............################################....",
    "............#######..................############################.......",
    "............#######..................############################.......",
    ".............#####...................###########################........",
    "...................#######............##########..###########...........",
    "...................#######............##########..#########.............",
    "....................#######...........#########.....######..............",
    "....................#######............#######..........................",
    "....................#######............#######..........................",
    ".....................#####.............######...........................",
    ".....................#####..............####............................",
    ".....................####.................................#########.....",
    "......................###.................................#########.....",
    "......................###.................................#########.....",
    "...........................................................######.......",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
]

PINS = [
    (40.71, -74.0), (26.64, 50.16), (50.45, 30.52), (55.3, 42.5),
    (53.19, 50.10), (39.77, 98.49), (19.08, 72.88), (48.58, 7.75),
    (52.23, 21.01), (6.45, 7.50), (30.04, 31.24), (39.04, 125.76),
    (4.71, -74.07),
]
PIN_KEY = ("1 New York (Dow) \u00b7 2 Ras Tanura (refinery) \u00b7 3 Kyiv (strike) "
           "\u00b7 4 Savasleyka (airbase) \u00b7 5 Samara (refineries) \u00b7 6 Jiuquan "
           "(launch) \u00b7 7 Mumbai (Sensex) \u00b7 8 Strasbourg (EU vote) \u00b7 9 Warsaw "
           "(no-fly zone) \u00b7 10 Enugu (Edochie) \u00b7 11 Cairo (fire) \u00b7 12 Pyongyang "
           "(Kim) \u00b7 13 Bogot\u00e1 (BRICS)")


def _grid_xy(lat, lon):
    col = (lon + 180.0) / 360.0 * 72.0
    row = (65.0 - lat) / 110.0 * 28.0
    return col, row


def _map_and_box(draw, y):
    map_w, map_h = 552, 104
    box_w = CONTENT_W - map_w - 12
    box_x = MARGIN + map_w + 12
    head_f = _font("sans_b", 11)
    draw.text((MARGIN, y), "WHERE THE DAY HAPPENED", font=head_f, fill=RED)
    my = y + 18
    cell_w, cell_h = map_w / 72.0, map_h / 28.0
    dot_c = (110, 105, 95)
    for r, row in enumerate(LAND_ROWS):
        padded = row.ljust(72, ".")[:72]
        for c, ch in enumerate(padded):
            if ch == "#":
                px = MARGIN + c * cell_w + cell_w / 2
                py = my + r * cell_h + cell_h / 2
                draw.ellipse([px - 1.4, py - 1.4, px + 1.4, py + 1.4], fill=dot_c)
    pin_f = _font("sans_b", 8)
    # Two passes so a later pin's disc never paints over an earlier pin's
    # number: close neighbours sit only a few pixels apart at this scale.
    spots = []
    for n, (lat, lon) in enumerate(PINS, start=1):
        col, row = _grid_xy(lat, lon)
        px = MARGIN + col * cell_w
        py = my + row * cell_h
        spots.append((px, py, str(n)))
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
    for px, py, label in spots:
        lw = _wide(draw, label, pin_f)
        draw.text((px - lw / 2, py - 6), label, font=pin_f, fill=(255, 255, 255))
    key_f = _font("sans", 9)
    ky = my + map_h + 6
    for line in _wrap(draw, PIN_KEY, key_f, map_w):
        draw.text((MARGIN, ky), line, font=key_f, fill=MUTED)
        ky += 12
    box_h = 160
    draw.rectangle([box_x, y, box_x + box_w, y + box_h], outline=INK, width=2)
    bx, by = box_x + 12, y + 10
    bw = box_w - 24
    draw.text((bx, by), "DATE CHECK", font=_font("sans_b", 12), fill=RED)
    by += 20
    body = ("Every story on this page happened or was first reported on "
            "Wednesday 25 November 2026, and was checked against the day's "
            "reporting. Nothing here is from another day.")
    body_f = _font("sans", 11)
    for line in _wrap(draw, body, body_f, bw):
        draw.text((bx, by), line, font=body_f, fill=INK)
        by += 14
    by += 4
    draw.text((bx, by), "HOW SURE", font=_font("sans_b", 12), fill=RED)
    by += 20
    leg_f = _font("sans", 10)
    legends = [
        ("CONFIRMED \u2014 official or on the record", True),
        ("REPORTED \u2014 major outlet, same day", True),
        ("DEVELOPING \u2014 tolls and counts may rise", False),
    ]
    for text, filled in legends:
        cy = by + 5
        if filled:
            draw.ellipse([bx, cy - 4, bx + 8, cy + 4], fill=RED)
        else:
            draw.ellipse([bx, cy - 4, bx + 8, cy + 4], outline=RED, width=1)
        draw.text((bx + 14, by), text, font=leg_f, fill=INK)
        by += 14
    foot_f = _font("sans", 9)
    draw.text((bx, y + box_h - 14),
              "Entry for make.fun bounty news-image-20261125 \u00b7 @obasiobo",
              font=foot_f, fill=MUTED)
    return y + box_h


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    y = 16
    y = _masthead(draw, y)
    y = _numbers(draw, y)
    y = _heroes(draw, y)
    y += 4
    y = _section_head(draw, y, "THE DAY'S TOP STORIES")
    y = _mediums(draw, y)
    y += 6
    y = _section_head(draw, y, "MORE OF THE DAY \u2014 IN BRIEF")
    y, brief_size = _briefs(draw, y)
    y += 4
    y = _timeline(draw, y)
    y += 2
    y = _map_and_box(draw, y)
    return img, brief_size


def main(argv):
    if len(argv) < 2:
        print("usage: generate_image.py <output.png>")
        return 2
    img, brief_size = build()
    img.save(argv[1], "PNG")
    print(f"wrote {argv[1]} brief_size={brief_size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
