#!/usr/bin/env python3
"""The Day in World News: Saturday 5 December 2026.

Draws a one-page newspaper front page (1024x1024 PNG) summing up the
world news of Saturday 5 December 2026: 46 verified stories, 7 regions.
Standard library + Pillow only, no network, fully deterministic.
Writes entry.png to $MAKEFUN_OUTPUT_DIR (default: ./out).
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(BASE, "fonts")

NAVY = (22, 35, 63)
NAVY2 = (30, 48, 84)
PAPER = (248, 244, 236)
INK = (26, 26, 26)
GREY = (90, 88, 82)
RULE = (180, 172, 156)
GOLD = (217, 164, 65)
RED = (158, 43, 37)
TEAL = (18, 110, 105)
BLUE = (36, 84, 138)
ORANGE = (196, 94, 26)
GREEN = (46, 110, 62)
PURPLE = (96, 62, 128)

# ---------------------------------------------------------------- stories

HEADLINES = [
    {
        "tag": "UKRAINE \u00b7 CONFLICT",
        "color": RED,
        "art": "ukraine",
        "title": "Russian strikes kill at least 12 across Ukraine",
        "body": "An overnight barrage of 123 drones and 25 cruise missiles hits "
                "cities; four are killed in Kyiv and Kaniv, and a dam near "
                "Kharkiv is damaged.",
    },
    {
        "tag": "PAKISTAN \u00b7 ATTACK",
        "color": ORANGE,
        "art": "mine",
        "title": "Reko Diq mine siege ends: 8 hostages dead",
        "body": "Militants seized about 30 workers at the Reko Diq mine in "
                "Balochistan. Eight hostages died; troops killed all seven "
                "gunmen and evacuated 1,000 staff.",
    },
    {
        "tag": "UNITED STATES \u00b7 JUSTICE",
        "color": BLUE,
        "art": "flag",
        "title": "Firing squad executes Fort Hood gunman",
        "body": "Nidal Hasan is executed in Texas for the 2009 Fort Hood attack "
                "that killed 13 \u2014 the US military\u2019s first execution in "
                "more than six decades.",
    },
]

SECONDARY = [
    ("MIDDLE EAST \u00b7 GULF", RED,
     "F-16 goes down over Hormuz; pilot rescued",
     "A US jet crashes near the Strait of Hormuz; the pilot is rescued. "
     "Iran claims a shootdown \u2014 unverified."),
    ("CHINA \u00b7 DISASTER", ORANGE,
     "Tunnel fire in Fujian kills 26",
     "A truck fire in the Jikeng tunnel on the Shenyang\u2013Haikou "
     "expressway traps drivers; at least 26 people die."),
    ("GAMBIA \u00b7 VOTE", GREEN,
     "Gambians vote with marbles for president",
     "Voters drop marbles into drums. Incumbent Adama Barrow seeks a "
     "third term against six challengers."),
    ("NIGERIA \u00b7 VIOLENCE", RED,
     "Gunmen kill 50+ in Plateau villages",
     "Raiders hit five villages in Barkin Ladi; responders recover 50+ "
     "bodies. Amnesty later puts the toll at 72."),
    ("MARKETS \u00b7 TECH", TEAL,
     "Nvidia slides 8% as filing is delayed",
     "Wall Street falls: S&P 500 \u22121.5%, Nasdaq \u22122.4%. Nvidia says "
     "its quarterly filing will be late \u2014 a first since 2006."),
    ("EUROPE \u00b7 POLITICS", BLUE,
     "Lagarde chosen to chair World Economic Forum",
     "The WEF board unanimously offers the chair to Christine Lagarde, "
     "the European Central Bank president."),
    ("SOUTH KOREA \u00b7 COURTS", PURPLE,
     "Seoul court cuts Yoon\u2019s term to 23 years",
     "An appeals court reduces ex-president Yoon Suk Yeol\u2019s sentence "
     "from 30 years in the Pyongyang drone case."),
    ("SPORT \u00b7 FOOTBALL", GREEN,
     "Chelsea rout Liverpool 3\u20130",
     "Chelsea win big at home while Manchester United beat Coventry 3\u20131 "
     "and Barcelona thrash Celta Vigo 4\u20131."),
    ("GAZA \u00b7 WEATHER", TEAL,
     "Storms flood Gaza tent camps",
     "Heavy rain floods tents sheltering displaced families, raising "
     "disease risks; health officials warn of meningitis."),
]

BRIEFS = [
    "UK spy chief: 600,000+ Russian troops killed in Ukraine, MI6 says",
    "EU: Russian attacks on Ukrainian civilians could be war crimes",
    "Putin to skip the Trump-hosted G20 summit in Florida",
    "Britain and France deny a purported call on Ukraine",
    "Trump names UN envoy Mike Waltz as White House press secretary",
    "Trump renames a California national forest after John Wayne",
    "Ex-Trump adviser John Bolton gets six months in prison",
    "Trump posthumously pardons jazz singer Billie Holiday",
    "US immigration agent shoots a man in Texas; he is critical",
    "US jobs: payrolls fall 6,000 in November; jobless rate 4.0%",
    "Trump seeks a $1.5 trillion defence budget",
    "US forces destroy a second Iranian sea drone near Hormuz",
    "Iran claims five tankers were hit near Hormuz \u2014 unverified",
    "Saudi forces down a Houthi missile; another hits a port pier",
    "Blast at Russia\u2019s Sarov nuclear centre kills five",
    "Belgium calls coalition talks for Monday to avert collapse",
    "Germany\u2019s AfD seeks its first state premier, in Saxony-Anhalt",
    "King Charles gathers tech giants for \u2018human-centred\u2019 AI",
    "Lebanese troops clash with Hezbollah in Beirut",
    "Eisenkot rejects Netanyahu\u2019s last-minute unity offer",
    "West Bank town marks Christmas despite settler attacks",
    "Plane drops leaflets \u2014 and mashed potato \u2014 over Cuba",
    "Stones thrown at Machado\u2019s convoy in Venezuela; she is unhurt",
    "Qatar keeps mediating between Washington and Tehran",
    "Papua unrest toll reaches 62, police say",
    "India\u2019s central bank lifts its rate to 6%, biggest hike in 4 years",
    "OECD projects global growth of 3.2% in 2026",
    "NZ recount confirms Labour win in Wairarapa",
    "China says Tianwen-2 collects first asteroid samples",
    "Ebola outbreak tops 12,500 cases, Africa CDC says",
    "Bitcoin holds near $51,000 as stocks slide",
    "Wolves beat Southampton 4\u20131 to top the Championship",
    "Brooklyn march honours chef killed in subway attack",
    "Bollywood: \u2018Eetha\u2019 earns Rs 5.53 cr on day one",
]

NUMBERS = [
    ("12", "killed in Russian strikes on Ukraine"),
    ("26", "killed in the Fujian tunnel fire"),
    ("600,000+", "Russian troops killed, per MI6 chief"),
    ("8%", "Nvidia\u2019s slide as its filing is delayed"),
]

TIMELINE = [
    ("~01:00 UTC", "Russian missiles and drones strike Ukraine overnight"),
    ("~07:00 UTC", "Fujian tunnel fire kills 26"),
    ("~10:00 UTC", "Gambians begin voting with marbles"),
    ("~14:00 UTC", "Reko Diq siege ends; eight hostages dead"),
    ("~18:00 UTC", "Fort Hood gunman executed in Texas"),
    ("~22:00 UTC", "Storms flood Gaza tent camps"),
]

TOTAL_STORIES = len(HEADLINES) + len(SECONDARY) + len(BRIEFS)  # 46
REGIONS = 7

# ---------------------------------------------------------------- helpers


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def fit_font(draw, text, names, sizes, max_w):
    """Largest font (from sizes, descending) that fits text on one line."""
    for size in sizes:
        fnt = font(names, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
    return font(names, sizes[-1])


# ---------------------------------------------------------------- artwork


def art_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 86))
    # night sky bands
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(24, 32, 54))
    # buildings
    for bx, bw, bh in ((0, 46, 34), (52, 34, 48), (92, 52, 30), (150, 40, 44),
                       (196, 44, 28), (244, 52, 40)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(16, 20, 36))
        for wy in range(y + h - bh + 6, y + h - 4, 12):
            for wx in range(x + bx + 6, x + bx + bw - 4, 12):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(232, 190, 90))
    # explosion starburst
    cx, cy = x + w - 62, y + 34
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 26, 12
        a = math.radians(ang)
        a2 = math.radians(ang + 15)
        d.polygon([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                   (cx + r2 * math.cos(a2), cy + r2 * math.sin(a2)),
                   (cx + r1 * math.cos(math.radians(ang + 30)),
                    cy + r1 * math.sin(math.radians(ang + 30)))],
                  fill=(240, 160, 40))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(250, 210, 90))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 240, 180))


def art_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    # sun
    d.ellipse([x + w - 58, y + 10, x + w - 26, y + 42], fill=(240, 170, 60))
    # mountains
    d.polygon([(x, y + h), (x + 90, y + 18), (x + 180, y + h)], fill=(168, 118, 70))
    d.polygon([(x + 130, y + h), (x + 230, y + 8), (x + w, y + h)],
              fill=(140, 96, 58))
    d.polygon([(x + 214, y + 24), (x + 230, y + 8), (x + 246, y + 24)],
              fill=(248, 244, 236))
    # ground
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(96, 70, 44))
    # headframe: two legs, cross beam, wheel
    d.line([x + 52, y + h - 16, x + 76, y + 26], fill=(52, 40, 28), width=5)
    d.line([x + 104, y + h - 16, x + 80, y + 26], fill=(52, 40, 28), width=5)
    d.line([x + 48, y + 52, x + 108, y + 52], fill=(52, 40, 28), width=4)
    d.ellipse([x + 66, y + 14, x + 90, y + 38], outline=(52, 40, 28), width=4)
    d.line([x + 78, y + 38, x + 78, y + h - 16], fill=(52, 40, 28), width=3)
    d.rectangle([x + 70, y + h - 30, x + 86, y + h - 16], fill=(52, 40, 28))


def art_flag(d, x, y, w, h):
    # US flag, stylised
    stripe_h = h / 13.0
    for i in range(13):
        col = (178, 34, 52) if i % 2 == 0 else (248, 244, 236)
        d.rectangle([x, y + i * stripe_h, x + w, y + (i + 1) * stripe_h],
                    fill=col)
    canton_w, canton_h = w * 0.42, stripe_h * 7
    d.rectangle([x, y, x + canton_w, y + canton_h], fill=(30, 48, 96))
    for row in range(5):
        for col_i in range(6):
            sx = x + 10 + col_i * (canton_w - 18) / 5
            sy = y + 8 + row * (canton_h - 16) / 4
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(248, 244, 236))
    # gavel bar at the foot
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(22, 35, 63))


ART = {"ukraine": art_ukraine, "mine": art_mine, "flag": art_flag}

# ---------------------------------------------------------------- page


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26
    cw = W - 2 * mx  # 972

    # --- masthead
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 103], fill=GOLD)
    f_mast = font(SERIF_B, 33)
    d.text((W / 2, 16), "THE WORLD IN ONE PAGE", font=f_mast,
           fill=(248, 244, 236), anchor="ma")
    f_date = font(SERIF_B, 22)
    d.text((W / 2, 58),
           "Saturday 5 December 2026  \u00b7  %d STORIES \u00b7 %d REGIONS \u00b7 ONE PAGE"
           % (TOTAL_STORIES, REGIONS),
           font=f_date, fill=GOLD, anchor="ma")

    # --- subline
    f_sub = font(SERIF, 14)
    d.text((W / 2, 112),
           "Every story on this page happened, or was first reported, on this day.",
           font=f_sub, fill=GREY, anchor="ma")
    d.line([mx, 132, W - mx, 132], fill=RULE, width=1)

    # --- 3 headlines
    col_w = 312
    gap = 18
    y0 = 140
    for i, h in enumerate(HEADLINES):
        x = mx + i * (col_w + gap)
        ART[h["art"]](d, x, y0, col_w, 72)
        f_tag = font(SANS_B, 11)
        d.text((x, y0 + 78), h["tag"], font=f_tag, fill=h["color"])
        f_title = font(SANS_B, 17)
        lines = wrap(d, h["title"], f_title, col_w)
        ty = y0 + 94
        for ln in lines[:2]:
            d.text((x, ty), ln, font=f_title, fill=INK)
            ty += 20
        f_body = font(SANS, 11)
        blines = wrap(d, h["body"], f_body, col_w)
        by = ty + 3
        for ln in blines[:3]:
            d.text((x, by), ln, font=f_body, fill=(52, 50, 46))
            by += 14
    d.line([mx, 324, W - mx, 324], fill=RULE, width=1)

    # --- secondary: 3 cols x 3 rows
    f_sec_h = font(SANS_B, 13)
    d.text((mx, 332), "MORE OF THE DAY", font=f_sec_h, fill=NAVY)
    d.text((W - mx, 332), "9 STORIES", font=f_sec_h, fill=GREY, anchor="ra")
    cell_h, row_gap = 70, 6
    sy = 352
    for i, (tag, color, title, body) in enumerate(SECONDARY):
        r, c = divmod(i, 3)
        x = mx + c * (col_w + gap)
        y = sy + r * (cell_h + row_gap)
        f_tag = font(SANS_B, 10)
        d.text((x, y), tag, font=f_tag, fill=color)
        f_t = font(SANS_B, 13)
        tlines = wrap(d, title, f_t, col_w)
        ty = y + 15
        for ln in tlines[:2]:
            d.text((x, ty), ln, font=f_t, fill=INK)
            ty += 16
        f_b = font(SANS, 10)
        blines = wrap(d, body, f_b, col_w)
        by = ty + 2
        for ln in blines[:2]:
            d.text((x, by), ln, font=f_b, fill=(52, 50, 46))
            by += 13
    d.line([mx, 586, W - mx, 586], fill=RULE, width=1)

    # --- by the numbers
    ny = 592
    d.rectangle([mx, ny, W - mx, ny + 60], fill=NAVY)
    d.text((mx + 14, ny + 6), "BY THE NUMBERS", font=font(SANS_B, 11),
           fill=GOLD)
    seg_w = (cw - 28) / 4
    for i, (num, label) in enumerate(NUMBERS):
        x = mx + 14 + i * seg_w
        d.text((x, ny + 20), num, font=font(SANS_B, 23), fill=(248, 244, 236))
        d.text((x, ny + 46), label, font=font(SANS, 10),
               fill=(200, 198, 190))

    # --- UTC timeline
    ty0 = 660
    d.text((mx, ty0), "THE DAY IN UTC", font=font(SANS_B, 12), fill=NAVY)
    d.line([mx, ty0 + 20, W - mx, ty0 + 20], fill=RULE, width=1)
    tl_w = cw / 6
    for i, (t, ev) in enumerate(TIMELINE):
        x = mx + i * tl_w
        d.ellipse([x + 2, ty0 + 30, x + 10, ty0 + 38], fill=GOLD)
        d.text((x + 16, ty0 + 26), t, font=font(SANS_B, 11), fill=RED)
        f_ev = font(SANS, 10)
        ey = ty0 + 42
        for ln in wrap(d, ev, f_ev, tl_w - 12)[:3]:
            d.text((x, ey), ln, font=f_ev, fill=(52, 50, 46))
            ey += 13
    d.line([mx, 744, W - mx, 744], fill=RULE, width=1)

    # --- briefs
    by0 = 752
    d.text((mx, by0), "ALSO ON SATURDAY 5 DECEMBER \u2014 %d MORE STORIES"
           % len(BRIEFS), font=font(SANS_B, 13), fill=NAVY)
    brief_w = (cw - 20) / 2
    rows = (len(BRIEFS) + 1) // 2
    row_h = 12
    for i, text in enumerate(BRIEFS):
        col, row = divmod(i, rows)
        x = mx + col * (brief_w + 20)
        y = by0 + 22 + row * row_h
        item = "%d. %s" % (i + 1, text)
        fnt = fit_font(d, item, SANS, (11, 10), brief_w)
        d.text((x, y), item, font=fnt, fill=INK)
    foot_y = by0 + 22 + rows * row_h + 6

    # --- footer
    d.line([mx, foot_y, W - mx, foot_y], fill=RULE, width=1)
    f_src = font(SANS, 10)
    src = ("Sources: Reuters, BBC, AP, SCMP, Al Jazeera, The Hindu, AFP, "
           "Dawn, Nikkei Asia, LiveScore.")
    for j, ln in enumerate(wrap(d, src, f_src, cw)):
        d.text((mx, foot_y + 7 + j * 13), ln, font=f_src, fill=GREY)
    f_chk = font(SERIF, 11)
    d.text((mx, foot_y + 22),
           "Date check: every story above happened, or was first reported, on "
           "Saturday 5 December 2026. Disputed claims are attributed.",
           font=f_chk, fill=GREY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    img = draw_page()
    assert img.size == (W, H)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))


if __name__ == "__main__":
    main()
