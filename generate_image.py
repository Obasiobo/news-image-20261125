#!/usr/bin/env python3
"""Render the front page for Wednesday 25 November 2026.

Draws a 1024x1024 newspaper front page, "The World in One Day",
covering 48 stories verified for that day: 3 heroes, 11 mediums and
34 briefs, plus a numbers strip, a timeline and a date-check box.
Run:  python3 generate_image.py   (writes entry.png next to this file)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 30
CONTENT = W - 2 * MARGIN  # 964

CREAM = (244, 236, 220)
INK = (26, 26, 26)
RED = (160, 28, 28)
MUTED = (96, 86, 72)
GREEN = (30, 92, 58)
NAVY = (22, 35, 63)
DARK = (38, 38, 38)
PANEL_LINE = (120, 110, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


# ---------------------------------------------------------------- data

STRIP = [
    ("50,183", "DOW'S CLOSE AFTER THE COMEBACK"),
    ("-3.9%", "NVIDIA'S WEDNESDAY FALL"),
    ("490,334", "RUSSIAN SOLDIERS DEAD"),
    ("1m", "SPACEX SATELLITES AUTHORISED"),
    ("367-268", "EU PARLIAMENT VOTE"),
    ("$94.61", "BRENT AFTER RAS TANURA CLAIM"),
]

HEROES = [
    {
        "art": "chart",
        "kicker": "MARKETS \u00b7 NEW YORK",
        "headline": "Dow erases 1,100-point loss to close higher",
        "deck": "Dow closes at 50,182.95, up 164 points, as the S&P and Nasdaq finish lower.",
    },
    {
        "art": "orbit",
        "kicker": "SPACE \u00b7 USA",
        "headline": "FCC clears 1 million SpaceX satellites",
        "deck": "Starmind constellation will run AI data centres in orbit; first launch due by 2033.",
    },
    {
        "art": "city",
        "kicker": "WAR \u00b7 KYIV",
        "headline": "Missiles hit Kyiv shopping mall; 7 injured",
        "deck": "Ballistic strike late on Wednesday; 113 drones launched overnight, 87 shot down.",
    },
]

MEDIUMS = [
    ("MARKETS", "Nvidia slides 3.9% to $149.30 as AI sell-off deepens",
     "Second straight daily fall after Tuesday's 5.9% drop; intraday low $141.17."),
    ("TRADE", "US proposes new tariffs on 14 trading partners",
     "China faces 20%, the EU 15% and India up to 25% after an eight-month probe."),
    ("ECONOMY", "US third-quarter GDP revised sharply up to 4.3%",
     "Second estimate lifts growth from 3.4%; corporate profits rose $206bn."),
    ("ECONOMY", "October PCE inflation holds at 3.8%; core PCE 3.3%",
     "Core rate is its highest in about three years; saving rate jumps to 4.1%."),
    ("MIDDLE EAST", "Houthis claim attack on Ras Tanura refinery",
     "Largest Saudi refinery, 550,000 barrels a day; 4 drones shot down."),
    ("WAR", "Leaked data: at least 490,334 Russian soldiers dead",
     "BBC/Mediazona analysis of Rosstat records; true toll put higher."),
    ("WAR", "Ukraine damages 5 Russian aircraft at Savasleyka airbase",
     "Three MiG-31 jets and two Su-34 bombers knocked out 'for some time'."),
    ("SPACE", "Shenzhou-24 launches; first foreigner boards Tiangong",
     "Muhammad Zeeshan Ali, 40, is the first Pakistani in orbit."),
    ("NIGERIA", "Nollywood legend Pete Edochie dies at 79",
     "Veteran actor died at 12:30am in Enugu after a battle with prostate cancer."),
    ("SPORT", "Champions League shocks: PSG held, Bayern beaten",
     "Lille beat Bayern 2-1; Liverpool won 3-0; Barcelona won 4-1; Utd drew 2-2."),
    ("TECH", "1Password discloses backend breach; vaults untouched",
     "Attacker copied names and emails via an employee's GitHub account."),
]

BRIEFS = [
    "Jobless claims fall to 189,000; durable goods up 0.2%",
    "Fed Beige Book: 8 of 12 districts growing",
    "HP jumps 11.5% to $31.15 after Q4 beat",
    "Deere Q4 profit misses as large-ag sales slide 15%",
    "Boehly-led group agrees Lukoil global assets deal",
    "KOSPI crashes 6.2%; Sensex jumps 1.8% the other way",
    "European stocks fall; STOXX 600 down 1.1%",
    "Brent jumps 3.5% to $94.61; gold slips 0.7%",
    "Ukraine hits two Rosneft refineries in Samara",
    "Poland plans no-fly zone on eastern border",
    "Trump and Rutte urge Russia not to widen Ukraine war",
    "Iran says two more tankers hit mines in Hormuz",
    "Kim tours nuclear sites, orders wider tactical use",
    "North Korea expels Swiss envoy, closes Pyongyang office",
    "EU Parliament votes 367-268 to speed up assessments",
    "Colombia abandons BRICS / New Development Bank bid",
    "CIA and ODNI suffer breach of unclassified data",
    "Neuralink gets FDA approval for LINK ALS brain trial",
    "ALS trial biomarkers show 85% effect size, p=0.04",
    "Brain organoids in space reveal Alzheimer's clues",
    "Anthropic rebuilds Claude API in Rust; CPU down 70%",
    "Perplexity launches Time Machine search tool",
    "XPENG unveils mass-production IRON humanoid robot",
    "Toyota launches India's first flex-fuel strong hybrid",
    "Lightning may strike 76% to 140% more often by 2100",
    "Steelers cut Aaron Rodgers after McCarthy criticism",
    "Italy beat South Korea 2-1 to reach Davis Cup semis",
    "South Africa crush Bangladesh by innings and 219 runs",
    "Cairo fuel-tanker fire kills at least 31",
    "Duran Duran guitarist Andy Taylor dies at 65",
    "Pitt and Jolie settle Ch\u00e2teau Miraval winery battle",
    "Ex-police officer guilty of murdering Sydney couple",
    "Nigeria jails Omokore 7 years over $1.6bn oil fraud",
    "Gordon Ramsay to lead BBC's Top Gear revival",
]

TIMELINE = [
    ("00:18", "Shenzhou-24 launches"),
    ("14:30", "US GDP revised to 4.3%"),
    ("22:00", "Dow closes at 50,182.95"),
    ("LATE", "Missiles hit Kyiv mall"),
]

# Dotted world map: land spans (start_col, end_col) per row, 62 cols.
LAND = {
    1: [(3, 11), (38, 56)],
    2: [(2, 13), (30, 34), (37, 58)],
    3: [(2, 14), (29, 35), (37, 57)],
    4: [(3, 13), (38, 56)],
    5: [(4, 12), (29, 36), (39, 55)],
    6: [(5, 11), (29, 37), (40, 54)],
    7: [(9, 13), (30, 37), (41, 52)],
    8: [(9, 13), (30, 36), (42, 50), (52, 55)],
    9: [(10, 12), (31, 35), (44, 48)],
    10: [(10, 12), (31, 34)],
    11: [(10, 11), (32, 33), (50, 56)],
    12: [(32, 32), (50, 55)],
    13: [(51, 54)],
}

PINS = {
    1: (11, 3), 2: (43, 6), 3: (35, 3), 4: (38, 2), 5: (41, 2),
    6: (50, 4), 7: (45, 7), 8: (29, 3), 9: (32, 2), 10: (31, 8),
    11: (34, 6), 12: (55, 4), 13: (11, 8),
}

MAP_LEGEND = [
    "1 New York \u00b7 2 Ras Tanura \u00b7 3 Kyiv \u00b7 4 Savasleyka \u00b7 5 Samara \u00b7 6 Jiuquan",
    "7 Mumbai \u00b7 8 Strasbourg \u00b7 9 Warsaw \u00b7 10 Enugu \u00b7 11 Cairo \u00b7 12 Pyongyang \u00b7 13 Bogot\u00e1",
]


# ---------------------------------------------------------------- helpers

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_font(draw, text, path, sizes, max_w):
    """Largest font (from sizes, descending) in which text fits max_w."""
    for size in sizes:
        fnt = font(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
    return font(path, sizes[-1])


def flow_kicker_headline(draw, x, y, kicker, headline, kf, hf, width, lead):
    """Red kicker followed by the headline flowing on the same line(s)."""
    gap = 8
    kw = draw.textlength(kicker, font=kf) + gap
    words, lines, cur, first = headline.split(), [], "", True
    for word in words:
        trial = (cur + " " + word).strip()
        limit = width - kw if first else width
        if draw.textlength(trial, font=hf) <= limit:
            cur = trial
        else:
            lines.append(cur)
            cur, first = word, False
    if cur:
        lines.append(cur)
    draw.text((x, y), kicker, font=kf, fill=RED)
    for i, line in enumerate(lines):
        lx = x + kw if i == 0 else x
        draw.text((lx, y + i * lead), line, font=hf, fill=INK)
    return y + len(lines) * lead


def rule(draw, y, weight=2):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=weight)
    return y + weight


# ---------------------------------------------------------------- hero art

def draw_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=GREEN)
    pts = [(x + 10, y + 52), (x + 45, y + 38), (x + 80, y + 46),
           (x + 115, y + 28), (x + 155, y + 36), (x + 195, y + 20),
           (x + 235, y + 26), (x + 272, y + 12)]
    draw.line(pts, fill=(255, 255, 255), width=3, joint="curve")
    tip = pts[-1]
    draw.polygon([(tip[0] + 14, tip[1] - 2), (tip[0] + 2, tip[1] - 7),
                  (tip[0] + 2, tip[1] + 3)], fill=(255, 255, 255))
    draw.text((x + 10, y + 6), "50,183", font=font(SANS_B, 14),
              fill=(255, 255, 255))


def draw_orbit(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    for sx, sy in [(22, 14), (42, 48), (262, 18), (286, 50), (32, 52), (250, 52)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(255, 255, 255))
    draw.ellipse([x + 70, y + 8, x + 240, y + 54], outline=(143, 184, 232),
                 width=2)
    cx, cy = x + 155, y + 18
    draw.rectangle([cx - 12, cy - 4, cx - 4, cy + 4], fill=(90, 140, 210))
    draw.rectangle([cx + 4, cy - 4, cx + 12, cy + 4], fill=(90, 140, 210))
    draw.rectangle([cx - 4, cy - 6, cx + 4, cy + 6], fill=(240, 200, 60))
    draw.text((x + 10, y + 6), "1m", font=font(SANS_B, 14),
              fill=(255, 255, 255))


def draw_city(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=DARK)
    towers = [(15, 35), (40, 25), (68, 40), (95, 30), (130, 45),
              (165, 32), (200, 42), (235, 35), (270, 45)]
    for bx, top in towers:
        draw.rectangle([x + bx, y + top, x + bx + 24, y + h], fill=(61, 61, 61))
    for wx, wy in [(48, 34), (76, 48), (103, 38), (138, 52), (173, 40),
                   (208, 50), (243, 44), (278, 52)]:
        draw.rectangle([x + wx, y + wy, x + wx + 3, y + wy + 3],
                       fill=(240, 200, 90))
    bx, by = x + 268, y + 16
    for dx, dy in [(0, -13), (9, -9), (13, 0), (9, 9), (0, 13),
                   (-9, 9), (-13, 0), (-9, -9)]:
        draw.line([(bx, by), (bx + dx, by + dy)], fill=(220, 60, 40), width=3)
    draw.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(255, 140, 60))
    draw.text((x + 10, y + 6), "7", font=font(SANS_B, 14),
              fill=(255, 255, 255))


ART = {"chart": draw_chart, "orbit": draw_orbit, "city": draw_city}


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    y = 12

    # top bar
    d.text((MARGIN, y), "WEDNESDAY 25 NOVEMBER 2026",
           font=font(SANS_B, 12), fill=INK)
    right = "48 STORIES \u00b7 ONE DAY"
    d.text((W - MARGIN - d.textlength(right, font=font(SANS_B, 12)), y),
           right, font=font(SANS_B, 12), fill=INK)
    y += 20

    # masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 52)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf, fill=INK)
    y += 60
    tag = "The world's news, verified against the day's reporting"
    tagf = font(SERIF, 15)
    d.text(((W - d.textlength(tag, font=tagf)) / 2, y), tag, font=tagf, fill=MUTED)
    y += 24

    # double rule
    y = rule(d, y, 2)
    y += 3
    y = rule(d, y, 1)
    y += 8

    # numbers strip
    col_w = CONTENT / len(STRIP)
    num_f = font(SANS_B, 28)
    lab_f = font(SANS_B, 9)
    for i, (num, label) in enumerate(STRIP):
        cx = MARGIN + i * col_w
        nw = d.textlength(num, font=num_f)
        d.text((cx + (col_w - nw) / 2, y), num, font=num_f, fill=RED)
        lab_lines = wrap(d, label, lab_f, col_w - 8)
        ly = y + 34
        for line in lab_lines:
            lw = d.textlength(line, font=lab_f)
            d.text((cx + (col_w - lw) / 2, ly), line, font=lab_f, fill=INK)
            ly += 10
    y += 54
    y = rule(d, y, 1)
    y += 8

    # hero cards
    card_w = (CONTENT - 2 * 16) // 3
    card_h = 156
    art_h = 58
    for i, hero in enumerate(HEROES):
        cx = MARGIN + i * (card_w + 16)
        d.rectangle([cx, y, cx + card_w, y + card_h], outline=PANEL_LINE, width=1)
        ART[hero["art"]](d, cx + 1, y + 1, card_w - 2, art_h)
        tx = cx + 9
        ty = y + art_h + 6
        d.text((tx, ty), hero["kicker"], font=font(SANS_B, 10), fill=RED)
        ty += 15
        head_lines = wrap(d, hero["headline"], font(SERIF_B, 18), card_w - 18)
        ty = draw_lines(d, tx, ty, head_lines, font(SERIF_B, 18), INK, 21)
        ty += 3
        deck_lines = wrap(d, hero["deck"], font(SANS, 11), card_w - 18)
        draw_lines(d, tx, ty, deck_lines, font(SANS, 11), INK, 14)
    y += card_h + 8
    y = rule(d, y, 1)
    y += 8

    # the day's top stories (mediums, two columns)
    d.text((MARGIN, y), "THE DAY'S TOP STORIES", font=font(SANS_B, 13), fill=RED)
    y += 16
    col2_w = (CONTENT - 20) // 2
    kf = font(SANS_B, 12)
    hf = font(SANS_B, 13)
    df = font(SANS, 11)
    for row in range(0, len(MEDIUMS), 2):
        heights = []
        for side in range(2):
            idx = row + side
            if idx >= len(MEDIUMS):
                heights.append(0)
                continue
            kicker, headline, deck = MEDIUMS[idx]
            kw = d.textlength(kicker, font=kf) + 8
            # count wrapped headline lines the same way the flow draws them
            n_head = 1
            cur = ""
            first = True
            for word in headline.split():
                trial = (cur + " " + word).strip()
                limit = col2_w - kw if first else col2_w
                if d.textlength(trial, font=hf) <= limit:
                    cur = trial
                else:
                    n_head += 1
                    cur, first = word, False
            dl = wrap(d, deck, df, col2_w)
            heights.append(n_head * 15 + 2 + len(dl) * 13)
        row_h = max(heights) + 4
        for side in range(2):
            idx = row + side
            if idx >= len(MEDIUMS):
                continue
            kicker, headline, deck = MEDIUMS[idx]
            sx = MARGIN + side * (col2_w + 20)
            sy = flow_kicker_headline(d, sx, y, kicker, headline, kf, hf,
                                      col2_w, 15)
            dl = wrap(d, deck, df, col2_w)
            draw_lines(d, sx, sy + 2, dl, df, INK, 13)
        y += row_h
    y += 2
    y = rule(d, y, 1)
    y += 8

    # more of the day in brief (34 items, three columns)
    d.text((MARGIN, y), "MORE OF THE DAY \u2014 IN BRIEF",
           font=font(SANS_B, 13), fill=RED)
    y += 16
    col3_w = (CONTENT - 2 * 16) // 3
    rows = (len(BRIEFS) + 2) // 3
    row_h = 14
    for r in range(rows):
        for c in range(3):
            idx = r + c * rows
            if idx >= len(BRIEFS):
                continue
            bx = MARGIN + c * (col3_w + 16)
            by = y + r * row_h
            bf = fit_font(d, "\u2022  " + BRIEFS[idx], SANS, [11, 10, 9], col3_w)
            d.text((bx, by), "\u2022  " + BRIEFS[idx], font=bf, fill=INK)
    y += rows * row_h + 2
    y = rule(d, y, 1)
    y += 6

    # timeline
    line_y = y + 18
    d.line([(MARGIN + 30, line_y), (W - MARGIN - 30, line_y)], fill=MUTED, width=1)
    xs = [100, 380, 660, 920]
    for (when, what), ex in zip(TIMELINE, xs):
        wf = font(SANS_B, 12)
        ww = d.textlength(when, font=wf)
        d.text((ex - ww / 2, y), when, font=wf, fill=RED)
        d.ellipse([ex - 5, line_y - 5, ex + 5, line_y + 5], fill=RED)
        cf = font(SANS, 11)
        cw = d.textlength(what, font=cf)
        d.text((ex - cw / 2, line_y + 9), what, font=cf, fill=INK)
    y = line_y + 24
    y = rule(d, y, 1)
    y += 6

    # bottom: dotted map (left) and date-check box (right)
    map_x, map_w = MARGIN, 560
    box_x, box_w = MARGIN + 580, CONTENT - 580
    d.text((map_x, y), "WHERE THE DAY HAPPENED", font=font(SANS_B, 11), fill=RED)
    my = y + 18
    dx, dy = 8, 4
    for row, spans in LAND.items():
        for start, end in spans:
            for col in range(start, end + 1):
                px, py = map_x + col * dx, my + row * dy
                d.ellipse([px - 1, py - 1, px + 1, py + 1], fill=(120, 110, 95))
    pf = font(SANS_B, 9)
    for num, (col, row) in PINS.items():
        px, py = map_x + col * dx, my + row * dy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        label = str(num)
        lw = d.textlength(label, font=pf)
        d.text((px - lw / 2, py - 5), label, font=pf, fill=(255, 255, 255))
    leg_y = my + 14 * dy + 8
    for line in MAP_LEGEND:
        lf = fit_font(d, line, SANS, [9, 8], map_w)
        d.text((map_x, leg_y), line, font=lf, fill=MUTED)
        leg_y += 12

    # date-check box (height sized to its contents)
    body = ("Every story on this page happened or was first reported on "
            "Wednesday 25 November 2026, checked against the day's "
            "reporting. Nothing here is from another day.")
    body_lines = wrap(d, body, font(SANS, 11), box_w - 24)
    box_h = 9 + 19 + len(body_lines) * 14 + 4 + 15 + 3 * 13 + 2 + 1 + 5 + 12 + 9
    d.rectangle([box_x, y, box_x + box_w, y + box_h], outline=INK, width=2)
    bx = box_x + 12
    by = y + 9
    d.text((bx, by), "DATE CHECK", font=font(SANS_B, 13), fill=RED)
    by += 19
    by = draw_lines(d, bx, by, body_lines, font(SANS, 11), INK, 14)
    by += 4
    d.text((bx, by), "HOW SURE", font=font(SANS_B, 11), fill=RED)
    by += 15
    for mark, text in [("\u25cf", "CONFIRMED \u2014 official or on the record"),
                       ("\u25cf", "REPORTED \u2014 major outlet, same day"),
                       ("\u25cb", "DEVELOPING \u2014 tolls and counts may rise")]:
        d.text((bx, by), mark, font=font(SANS_B, 10), fill=RED)
        d.text((bx + 14, by), text, font=font(SANS, 10), fill=INK)
        by += 13
    by += 2
    d.line([(bx, by), (box_x + box_w - 12, by)], fill=MUTED, width=1)
    by += 5
    d.text((bx, by), "Entry for make.fun bounty news-image-20261125 \u00b7 @obasiobo",
           font=font(SANS, 10), fill=MUTED)

    y = max(leg_y, y + box_h) + 6
    img.save(OUT, optimize=True)
    print("saved:", OUT)
    print("size:", img.size)
    print("stories: heroes=%d mediums=%d briefs=%d total=%d"
          % (len(HEROES), len(MEDIUMS), len(BRIEFS),
             len(HEROES) + len(MEDIUMS) + len(BRIEFS)))
    print("final y cursor:", y, "(canvas height %d)" % H)
    return OUT


if __name__ == "__main__":
    build()
