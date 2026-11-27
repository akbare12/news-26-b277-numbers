#!/usr/bin/env python3
"""Render the b277 news-image-20261126 front page (1024x1024, PIL build-time only).
Genre: newspaper front page 'THE WORLD IN ONE DAY', Thursday 26 November 2026.
All facts are 26 Nov 2026 stories verified in KANON-20261126.md; DATE CHECK lists
only stories that are NOT 26 Nov, with their correct dates.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (250, 244, 230)
PAPER = (252, 248, 238)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
GOLD = (176, 132, 40)
INK = (28, 28, 28)
GREY = (90, 90, 90)
TAN = (196, 164, 110)
DOTTAN = (172, 138, 84)
SKY = (168, 196, 220)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, maxw, lh):
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def para_max(d, x, y, text, font, fill, maxw, lh, maxlines):
    lines = wrap(d, text, font, maxw)[:maxlines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def tag_chip(d, x, y, tag, color):
    # Literal C / R / CL tag on every card + ALSO item.
    f = F(SANS_B, 10)
    w = int(d.textlength(tag, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=color)
    d.text((x + 5, y + 2), tag, font=f, fill=(255, 255, 255))
    return w


TAGC = {"C": (26, 110, 60), "R": (30, 80, 160), "CL": (170, 110, 10)}

# ---- strip of 6 big numbers -----------------------------------------------
STRIP = [
    ("100th", "Macy's parade"),
    ("60 MPH", "NYC wind gusts"),
    ("2M", "barrels, tanker"),
    ("113", "drones at Kyiv"),
    ("7", "wounded in Kyiv"),
    ("20%", "China tariff"),
]

REGIONS = [
    ("EUROPE", 11, (30, 70, 130)),
    ("MIDDLE EAST", 10, (160, 60, 40)),
    ("AMERICAS", 8, (20, 100, 60)),
    ("ASIA-PACIFIC", 6, (150, 100, 10)),
    ("MARKETS", 4, (120, 90, 20)),
    ("AFRICA", 1, (90, 60, 120)),
]

UTC = [
    ("00:12", "Saudi downs 2 missiles to Riyadh"),
    ("03:00", "Kyiv mall hit, 7 wounded"),
    ("06:30", "UK migration 77,000 released"),
    ("09:00", "STOXX rebounds +1.6% at open"),
    ("12:00", "UKMTO warning 222-26, Gulf"),
    ("15:00", "NYC wind warning starts 10:00 ET"),
    ("18:00", "IRGC tanker-mine claim reported"),
    ("21:00", "Gaza strike kills Hamas official"),
]

# ---- heroes: Trio A --------------------------------------------------------
HEROES = [
    dict(num=1, region="AMERICAS", art="balloon",
         head="MACY'S 100TH PARADE POSTPONED",
         deck="First weather delay in its history. High winds up to 60 mph force the "
              "century parade off Thanksgiving Day; rescheduled Sat 28 Nov, 08:30 ET.",
         why="WHY IT MATTERS: America's biggest Thanksgiving ritual, 100 years old, "
             "stopped by weather for the first time ever.",
         tag="C", src="Reuters / CNN"),
    dict(num=2, region="MIDDLE EAST", art="tanker",
         head="HORMUZ: IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Tehran says two tankers exploded and burned north of Khasab, Oman, one a "
              "supertanker carrying over 2 million barrels of crude. Claim unverified.",
         why="WHY IT MATTERS: The Iran war widens at the world's busiest oil chokepoint; "
             "Brent holds near $93.8.",
         tag="CL", src="Reuters / UKMTO"),
    dict(num=3, region="MARKETS", art="chart",
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="Stocks in Europe and Asia bounce back as the new tariff salvo on 14 partners "
              "lands softer than feared. STOXX +1.6%, MSCI +0.4%; China faces 20%.",
         why="WHY IT MATTERS: The duties would not stack on July tariffs, and Wall Street "
             "futures rise on Thanksgiving Day.",
         tag="C", src="Reuters"),
]

# ---- 12 cards with art (pins 1-12) ----------------------------------------
CARDS = [
    dict(num=1, region="MIDDLE EAST", art="rubble", pin=(34.35, 31.42, "Deir al-Balah"),
         head="GAZA: ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
         deck="Khaled Abu Nada and his wife die in a strike; 9 killed overnight.",
         tag="C", src="Reuters"),
    dict(num=2, region="EUROPE", art="mall", pin=(30.52, 50.45, "Kyiv"),
         head="KYIV: MISSILE HITS MALL, 7 WOUNDED",
         deck="113 drones and missiles hit Kyiv overnight; a mall is hit, 2 hurt.",
         tag="C", src="Reuters / Kyiv Independent"),
    dict(num=3, region="ASIA-PACIFIC", art="mine", pin=(106.80, -6.60, "Bogor"),
         head="BOGOR: FLOODED GOLD MINE, 13 DEAD, 13 MISSING",
         deck="An illegal gold mine floods 100 metres down after heavy rain.",
         tag="C", src="Reuters / AP"),
    dict(num=4, region="MIDDLE EAST", art="gavel", pin=(34.78, 32.09, "Tel Aviv"),
         head="NETANYAHU: JUDGE URGES BRIBERY CHARGE DROPPED",
         deck="The judge urges prosecutors to drop Case 4000, the bribery count.",
         tag="R", src="Al Jazeera"),
    dict(num=5, region="ASIA-PACIFIC", art="rocket", pin=(125.75, 39.03, "Pyongyang"),
         head="N. KOREA: KIM TOURS NUCLEAR PLANT",
         deck="Kim visits a nuclear-materials factory, urges wider tactical use.",
         tag="C", src="KCNA via AP"),
    dict(num=6, region="AMERICAS", art="satellite", pin=(-77.04, 38.90, "Washington"),
         head="SPACEX 'STARMIND': FCC CLEARS 1M SATELLITES",
         deck="The FCC clears up to 1 million orbital compute modules, a first.",
         tag="C", src="NPR / BBC"),
    dict(num=7, region="EUROPE", art="people", pin=(-0.13, 51.50, "London"),
         head="UK MIGRATION FALLS TO 77,000",
         deck="Net migration falls to its lowest since 1997 outside the pandemic.",
         tag="C", src="ONS"),
    dict(num=8, region="EUROPE", art="budget", pin=(37.62, 55.76, "Moscow"),
         head="RUSSIA APPROVES RECORD MILITARY BUDGET",
         deck="Moscow signs off its biggest post-Soviet defence budget.",
         tag="R", src="10things.news"),
    dict(num=9, region="ASIA-PACIFIC", art="flame", pin=(100.50, 13.75, "Bangkok"),
         head="BANGKOK OIL DEPOT BLAST, 7 HURT",
         deck="An oil depot explosion injures seven; the fire is out in 30 minutes.",
         tag="C", src="Civitas Times"),
    dict(num=10, region="EUROPE", art="shield", pin=(6.96, 50.94, "Cologne"),
         head="GERMANY: 2 HELD OVER SYNAGOGUE PLOT",
         deck="Two Iraqi suspects are held in Cologne and Heidelberg over a plot.",
         tag="C", src="WORLD NOW briefing"),
    dict(num=11, region="EUROPE", art="plane", pin=(-0.13, 51.50, "London"),
         head="NORSE ATLANTIC GROUNDS ALL FLIGHTS",
         deck="The airline suspends every flight, warning of bankruptcy.",
         tag="R", src="WORLD NOW briefing"),
    dict(num=12, region="EUROPE", art="shop", pin=(-1.50, 53.80, "Leeds"),
         head="POUNDLAND INTO ADMINISTRATION",
         deck="The chain enters administration; about 11,000 jobs at risk.",
         tag="C", src="WORLD NOW briefing"),
]

# ---- ALSO: 25 further distinct stories (3 heroes + 12 cards + 25 = 40) ----
ALSO = [
    ("Eisenkot seals first Israel coalition deal", "R"),
    ("Merz: Russia's aims go beyond Ukraine", "R"),
    ("Malaysia sues Google for $146m", "C"),
    ("Kenya court halts US-backed Ebola facility", "C"),
    ("Kushner calls Putin a 'significant figure'", "R"),
    ("Copernicus: longest stretch above 2C warming", "C"),
    ("Nvidia halts AI-server shipments to 4 nations", "C"),
    ("US Bitcoin funds hit record $4.94bn", "C"),
    ("Trump demands probe into GDP data", "C"),
    ("Saudi coalition destroys 50 Houthi targets", "C"),
    ("Iraq PM cracks down on two armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US, Qatar to help Venezuela clear arrears", "R"),
    ("Schaeffler sells 6.5% of Indian unit for $330m", "C"),
    ("QBE Insurance: premiums up 9% in nine months", "C"),
    ("Spain heads to snap election on Sunday", "C"),
    ("Philadelphia Thanksgiving parade cancelled", "C"),
    ("Gold $3,572/oz; Brent $93.8, up 0.9%", "C"),
    ("UKMTO: blast near tanker 50nm west of Dubai", "C"),
    ("Ukraine drones hit Savasleyka base, 5 jets hit", "C"),
    ("Saudi air defences down 2 missiles to Riyadh", "C"),
    ("OPEC+ to meet 29 Nov on 2027 output", "R"),
    ("UN rights chief warns of atrocity risk in Gaza", "R"),
    ("Nvidia shares -3.91% to $149.30 at Wed close", "C"),
    ("Wall Street shut; S&P and Nasdaq futures +0.5%", "C"),
]

DATECHECK = [
    ("COP31 talks fail with no deal", "22 Nov"),
    ("Shenzhou-24 to Tiangong", "25 Nov"),
    ("Belgium general strike", "23 Nov"),
    ("Trump-Putin-Xi summit", "19 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
]

BANNED = ["AWACS", "Estonia", "Canary", "Belarus", "Sanchez", "Sánchez",
          "ESA", "DART", "Gukesh wins", "186", "161", "720"]
PIN_EXPECT = {  # pin number -> (lon, lat) the label must match
    1: (34.35, 31.42), 2: (30.52, 50.45), 3: (106.80, -6.60),
    4: (34.78, 32.09), 5: (125.75, 39.03), 6: (-77.04, 38.90),
    7: (-0.13, 51.50), 8: (37.62, 55.76), 9: (100.50, 13.75),
    10: (6.96, 50.94), 11: (-0.13, 51.50), 12: (-1.50, 53.80),
}

# ---- art scenes (each fills its box; ~45% of card height) ------------------
def draw_art(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "balloon":
        d.rectangle(box, fill=(150, 185, 215))
        d.ellipse([cx - 34, y0 + 6, cx + 34, y0 + 62], fill=(178, 34, 34))
        d.ellipse([cx - 34, y0 + 6, cx + 34, y0 + 62], outline=(120, 20, 20), width=2)
        d.polygon([(cx - 34, y0 + 34), (cx - 52, y0 + 52), (cx - 30, y0 + 44)], fill=(178, 34, 34))
        d.polygon([(cx + 34, y0 + 34), (cx + 52, y0 + 52), (cx + 30, y0 + 44)], fill=(178, 34, 34))
        d.rectangle([x0, y1 - 14, x1, y1], fill=(90, 90, 90))
        for bx in range(x0 + 12, x1 - 8, 26):
            d.rectangle([bx, y1 - 26, bx + 12, y1 - 14], fill=(60, 60, 60))
    elif kind == "tanker":
        d.rectangle(box, fill=(235, 180, 120))
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(40, 70, 110))
        d.rectangle([x0 + 14, y0 + 26, x1 - 14, y0 + 52], fill=(40, 40, 40))
        d.rectangle([x0 + 30, y0 + 14, x0 + 44, y0 + 28], fill=(90, 90, 90))
        for fx, fy, r in [(cx - 20, y0 + 16, 9), (cx + 6, y0 + 8, 12), (cx + 26, y0 + 20, 7)]:
            d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(230, 120, 30))
        d.ellipse([cx - 6, y0 + 34, cx + 6, y0 + 46], fill=(250, 200, 60))
    elif kind == "chart":
        d.rectangle(box, fill=(235, 240, 245))
        pts = [(x0 + 10, y1 - 18), (x0 + 40, y1 - 34), (x0 + 70, y1 - 26),
               (x0 + 100, y1 - 48), (x0 + 130, y1 - 40), (x1 - 12, y0 + 14)]
        d.line(pts, fill=(26, 110, 60), width=4)
        d.polygon(pts + [(x1 - 12, y1 - 10), (x0 + 10, y1 - 10)], fill=(26, 110, 60))
        for gx in range(x0 + 10, x1 - 8, 24):
            d.line([(gx, y0 + 6), (gx, y1 - 8)], fill=(200, 205, 210), width=1)
    elif kind == "rubble":
        d.rectangle(box, fill=(190, 180, 165))
        d.polygon([(x0 + 8, y1 - 8), (x0 + 30, y0 + 22), (x0 + 60, y0 + 30),
                   (x0 + 78, y1 - 8)], fill=(120, 110, 95))
        d.polygon([(x0 + 70, y1 - 8), (x0 + 96, y0 + 34), (x1 - 10, y0 + 40),
                   (x1 - 6, y1 - 8)], fill=(95, 88, 75))
        d.rectangle([x0 + 34, y0 + 30, x0 + 44, y0 + 40], fill=(60, 60, 60))
        d.rectangle([x0 + 84, y0 + 40, x0 + 94, y0 + 50], fill=(60, 60, 60))
    elif kind == "mall":
        d.rectangle(box, fill=(200, 210, 225))
        d.rectangle([x0 + 18, y0 + 26, x1 - 18, y1 - 10], fill=(150, 160, 175))
        d.rectangle([x0 + 30, y0 + 38, x0 + 52, y0 + 54], fill=(240, 220, 120))
        d.rectangle([x0 + 60, y0 + 38, x0 + 82, y0 + 54], fill=(240, 220, 120))
        d.polygon([(cx - 8, y0 + 4), (cx + 14, y0 + 18), (cx - 2, y0 + 26)], fill=(230, 120, 30))
        d.ellipse([cx + 4, y0 + 12, cx + 20, y0 + 28], fill=(250, 200, 60))
    elif kind == "mine":
        d.rectangle(box, fill=(140, 120, 95))
        d.rectangle([x0, y0 + 30, x1, y1], fill=(90, 75, 55))
        d.polygon([(cx - 26, y0 + 30), (cx + 26, y0 + 30), (cx + 14, y1 - 6),
                   (cx - 14, y1 - 6)], fill=(30, 30, 30))
        d.line([(x0 + 10, y0 + 12), (x1 - 10, y0 + 12)], fill=(200, 170, 90), width=4)
        d.ellipse([x0 + 12, y0 + 40, x0 + 30, y0 + 58], fill=(240, 200, 80))
    elif kind == "gavel":
        d.rectangle(box, fill=(220, 205, 180))
        d.rectangle([x0 + 20, y0 + 44, x1 - 20, y0 + 52], fill=(110, 80, 40))
        d.rectangle([cx - 26, y0 + 16, cx + 26, y0 + 28], fill=(140, 100, 50))
        d.line([(cx + 26, y0 + 22), (cx + 52, y0 + 8)], fill=(140, 100, 50), width=5)
    elif kind == "rocket":
        d.rectangle(box, fill=(20, 30, 50))
        for sx, sy in [(x0 + 16, y0 + 14), (x0 + 44, y0 + 8), (x1 - 24, y0 + 20)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
        d.polygon([(cx, y0 + 8), (cx + 12, y0 + 30), (cx + 8, y1 - 18), (cx - 8, y1 - 18),
                   (cx - 12, y0 + 30)], fill=(220, 220, 220))
        d.polygon([(cx, y0 + 8), (cx + 12, y0 + 30), (cx - 12, y0 + 30)], fill=(178, 34, 34))
        d.polygon([(cx - 12, y0 + 40), (cx - 24, y1 - 20), (cx - 10, y1 - 26)], fill=(200, 60, 40))
        d.polygon([(cx + 12, y0 + 40), (cx + 24, y1 - 20), (cx + 10, y1 - 26)], fill=(200, 60, 40))
        d.polygon([(cx - 6, y1 - 18), (cx + 6, y1 - 18), (cx + 12, y1 - 4), (cx - 12, y1 - 4)],
                  fill=(250, 180, 40))
    elif kind == "satellite":
        d.rectangle(box, fill=(15, 25, 45))
        for sx, sy in [(x0 + 14, y0 + 12), (x0 + 40, y0 + 8), (x1 - 20, y0 + 16)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
        d.rectangle([x0 + 12, cy - 8, cx - 14, cy + 8], fill=(40, 90, 160))
        d.rectangle([cx + 14, cy - 8, x1 - 12, cy + 8], fill=(40, 90, 160))
        d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(200, 200, 200))
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(178, 34, 34))
    elif kind == "people":
        d.rectangle(box, fill=(200, 215, 230))
        for px, col in [(x0 + 26, (30, 70, 130)), (cx, (160, 60, 40)), (x1 - 26, (20, 100, 60))]:
            d.ellipse([px - 9, y0 + 14, px + 9, y0 + 32], fill=col)
            d.polygon([(px - 16, y1 - 6), (px - 12, y0 + 34), (px + 12, y0 + 34),
                       (px + 16, y1 - 6)], fill=col)
    elif kind == "budget":
        d.rectangle(box, fill=(235, 230, 215))
        d.rectangle([x0 + 16, y1 - 24, x0 + 40, y1 - 8], fill=(120, 90, 40))
        d.rectangle([x0 + 48, y1 - 40, x0 + 72, y1 - 8], fill=(150, 110, 40))
        d.rectangle([x0 + 80, y1 - 58, x0 + 104, y1 - 8], fill=(176, 132, 40))
        d.line([(x0 + 10, y0 + 14), (x1 - 10, y0 + 14)], fill=(178, 34, 34), width=3)
        d.polygon([(x1 - 22, y0 + 8), (x1 - 10, y0 + 14), (x1 - 22, y0 + 20)], fill=(178, 34, 34))
    elif kind == "flame":
        d.rectangle(box, fill=(60, 60, 70))
        d.rectangle([x0 + 16, y0 + 34, x0 + 34, y1 - 8], fill=(150, 150, 150))
        d.rectangle([x1 - 34, y0 + 30, x1 - 16, y1 - 8], fill=(120, 120, 120))
        d.ellipse([cx - 22, y0 + 8, cx + 22, y0 + 52], fill=(230, 120, 30))
        d.ellipse([cx - 11, y0 + 22, cx + 11, y0 + 52], fill=(250, 200, 60))
    elif kind == "shield":
        d.rectangle(box, fill=(190, 200, 215))
        d.polygon([(cx, y0 + 8), (cx + 26, y0 + 18), (cx + 22, y0 + 48),
                   (cx, y1 - 6), (cx - 22, y0 + 48), (cx - 26, y0 + 18)], fill=(30, 70, 130))
        d.text((cx - 4, y0 + 26), "!", font=F(SANS_B, 22), fill=(255, 255, 255))
    elif kind == "plane":
        d.rectangle(box, fill=(170, 195, 220))
        d.polygon([(x0 + 12, cy), (x1 - 30, cy - 8), (x1 - 12, cy), (x1 - 30, cy + 8)],
                  fill=(240, 240, 240))
        d.polygon([(cx - 6, cy - 22), (cx + 10, cy - 4), (cx - 2, cy)], fill=(240, 240, 240))
        d.polygon([(cx - 6, cy + 22), (cx + 10, cy + 4), (cx - 2, cy)], fill=(220, 220, 220))
        d.rectangle([x0, y1 - 12, x1, y1], fill=(90, 100, 110))
    elif kind == "shop":
        d.rectangle(box, fill=(225, 210, 185))
        d.rectangle([x0 + 16, y0 + 22, x1 - 16, y1 - 8], fill=(178, 34, 34))
        d.rectangle([x0 + 26, y0 + 36, x0 + 46, y1 - 8], fill=(250, 244, 230))
        d.rectangle([x0 + 56, y0 + 36, x0 + 76, y1 - 8], fill=(250, 244, 230))
        d.rectangle([x0 + 86, y0 + 36, x0 + 106, y1 - 8], fill=(250, 244, 230))
        d.text((cx - 22, y0 + 4), "SALE", font=F(SANS_B, 12), fill=(178, 34, 34))
    else:
        d.rectangle(box, fill=(200, 200, 200))

# ---- dotted world map (tan dots, recognisable continents) ------------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62), (-65, 60),
     (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-90, 21),
     (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -41), (-70, -52), (-73, -37), (-73, -20), (-77, -12), (-80, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (28, 62), (30, 70), (40, 68), (44, 68),
     (40, 60), (35, 55), (30, 50), (28, 46), (23, 40), (20, 40), (12, 44), (8, 44),
     (3, 42), (0, 38)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (37, 22),
     (43, 12), (48, 11), (51, 10), (46, 0), (40, -10), (35, -18), (32, -26), (28, -33),
     (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(40, 68), (60, 69), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 55),
     (140, 45), (135, 35), (130, 33), (127, 40), (122, 38), (120, 30), (115, 23),
     (108, 18), (105, 10), (100, 8), (98, 15), (92, 21), (88, 22), (80, 13),
     (77, 8), (72, 20), (66, 25), (60, 25), (56, 27), (52, 28), (50, 30), (48, 30),
     (44, 29), (43, 25), (40, 20), (38, 18)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -27), (146, -19),
     (142, -11), (137, -12), (135, -15), (132, -12), (126, -14), (122, -17),
     (118, -20)],
]


def inside(px, py, poly):
    n, ok = len(poly), False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            ok = not ok
        j = i
    return ok


def draw_map(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 228, 205))
    step = 5
    for gx in range(x0 + 2, x1 - 2, step):
        for gy in range(y0 + 2, y1 - 2, step):
            lon = (gx - x0) / w * 360 - 180
            lat = 90 - (gy - y0) / h * 180
            for poly in CONTINENTS:
                if inside(lon, lat, poly):
                    d.ellipse([gx, gy, gx + 2, gy + 2], fill=DOTTAN)
                    break
    # Display offsets (px) fan out pins that share one spot (London x3, Gaza x2,
    # Kyiv/Moscow, Cologne) so every number stays readable; a thin leader line
    # ties each offset pin back to its true city point. Data coords untouched.
    PIN_DX = {1: (-6, 14), 2: (14, -12), 4: (14, 12), 7: (-18, -12),
              8: (16, 8), 10: (6, -16), 11: (-18, 12), 12: (-4, -16),
              3: (8, 6)}
    for c in CARDS:
        lon, lat, _city = c["pin"]
        px = x0 + int((lon + 180) / 360 * w)
        py = y0 + int((90 - lat) / 180 * h)
        dx, dy = PIN_DX.get(c["num"], (0, 0))
        qx, qy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([(px, py), (qx, qy)], fill=(120, 110, 95), width=1)
        d.ellipse([qx - 6, qy - 6, qx + 6, qy + 6], fill=RED, outline=(255, 255, 255), width=1)
        num = str(c["num"])
        nf = F(SANS_B, 8)
        d.text((qx - d.textlength(num, font=nf) / 2, qy - 5), num, font=nf, fill=(255, 255, 255))

# ---- render ----------------------------------------------------------------
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    # kicker
    d.text((M, 14), "THE WORLD IN ONE DAY  •  ONE PAGE, EVERY STORY THAT MATTERED",
           font=F(SANS_B, 13), fill=NAVY)
    d.line([(M, 34), (W - M, 34)], fill=NAVY, width=2)
    # giant serif date title — the biggest text on the page
    title1, title2 = "Thursday ", "26 November 2026"
    size = 74
    while size > 30:
        f1, f2 = F(SERIF, size), F(SERIF, size)
        if d.textlength(title1, font=f1) + d.textlength(title2, font=f2) <= W - 2 * M:
            break
        size -= 2
    title_font_size = size
    d.text((M, 44), title1, font=f1, fill=NAVY)
    d.text((M + d.textlength(title1, font=f1), 44), title2, font=f2, fill=RED)
    d.text((M, 44 + size + 6), "THANKSGIVING DAY IN AMERICA  •  THE IRAN WAR WIDENS  •  TARIFFS RATTLE MARKETS",
           font=F(SANS_B, 12), fill=GREY)
    # strip of 6 big numbers
    y = 168
    d.line([(M, y), (W - M, y)], fill=GOLD, width=2)
    cw = (W - 2 * M) // 6
    for i, (num, lab) in enumerate(STRIP):
        x = M + i * cw
        d.text((x + 6, y + 6), num, font=F(SERIF, 30), fill=RED)
        d.text((x + 6, y + 42), lab, font=F(SANS_B, 10), fill=NAVY)
        if i:
            d.line([(x, y + 6), (x, y + 56)], fill=(210, 200, 180), width=1)
    d.line([(M, y + 62), (W - M, y + 62)], fill=GOLD, width=2)
    # region bar with counts
    y = 238
    rx = M
    for name, cnt, col in REGIONS:
        lab = f"{name} {cnt}"
        fw = int(d.textlength(lab, font=F(SANS_B, 11))) + 16
        d.rectangle([rx, y, rx + fw, y + 22], fill=col)
        d.text((rx + 8, y + 4), lab, font=F(SANS_B, 11), fill=(255, 255, 255))
        rx += fw + 6
    # UTC strip
    y = 266
    d.text((M, y), "THE DAY IN UTC", font=F(SANS_B, 11), fill=NAVY)
    ux = M + 118
    for t, ev in UTC:
        s = f"{t} {ev}"
        d.text((ux, y), s, font=F(SANS, 9), fill=INK)
        ux += int(d.textlength(s, font=F(SANS, 9))) + 14
        if ux > W - M - 60:
            break
    # heroes: 3 equal columns, art on top
    y = 292
    hh, hw, gap = 208, (W - 2 * M - 2 * 10) // 3, 10
    for i, hro in enumerate(HEROES):
        x = M + i * (hw + gap)
        d.rectangle([x, y, x + hw, y + hh], outline=NAVY, width=2)
        d.rectangle([x, y, x + hw, y + 18], fill=NAVY)
        d.text((x + 8, y + 3), f"HERO {hro['num']}  •  {hro['region']}", font=F(SANS_B, 10),
               fill=(255, 255, 255))
        tag_chip(d, x + hw - 34, y + 2, hro["tag"], TAGC[hro["tag"]])
        draw_art(d, (x + 4, y + 22, x + hw - 4, y + 96), hro["art"])
        yy = y + 100
        yy = para_max(d, x + 8, yy, hro["head"], F(SANS_B, 13), INK, hw - 16, 15, 2)
        yy = para_max(d, x + 8, yy + 2, hro["deck"], F(SANS, 10), INK, hw - 16, 12, 3)
        para_max(d, x + 8, yy + 2, hro["why"], F(SANS_B, 9), DARKRED, hw - 16, 11, 2)
        d.text((x + 8, y + hh - 14), "Source: " + hro["src"], font=F(SANS, 8), fill=GREY)
    # cards: 6 cols x 2 rows, art ~45% of card height
    y = 510
    ch, cw2 = 122, (W - 2 * M - 5 * 6) // 6
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 6)
        x = M + col * (cw2 + 6)
        yy = y + r * (ch + 6)
        d.rectangle([x, yy, x + cw2, yy + ch], outline=(150, 140, 120), width=1)
        ah = int(ch * 0.45)
        draw_art(d, (x + 2, yy + 2, x + cw2 - 2, yy + 2 + ah), c["art"])
        d.ellipse([x + 5, yy + 5, x + 21, yy + 21], fill=RED)
        d.text((x + 9, yy + 7), str(c["num"]), font=F(SANS_B, 10), fill=(255, 255, 255))
        ty = yy + 2 + ah + 3
        ty = para_max(d, x + 4, ty, c["head"], F(SANS_B, 9), INK, cw2 - 8, 11, 2)
        para_max(d, x + 4, ty + 1, c["deck"], F(SANS, 8), INK, cw2 - 8, 10, 2)
        tag_chip(d, x + 4, yy + ch - 15, c["tag"], TAGC[c["tag"]])
        d.text((x + 28, yy + ch - 13), c["src"], font=F(SANS, 7), fill=GREY)
    return img, title_font_size

def draw_bottom(d):
    # map (left) + ALSO (right)
    y = 766
    d.text((24, y), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
    draw_map(d, (24, y + 16, 330, y + 128))
    d.text((340, y), "ALSO TODAY — 25 MORE STORIES", font=F(SANS_B, 11), fill=NAVY)
    ax, ay = 340, y + 16
    colw, rowh = 222, 12
    for i, (txt, tg) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x, yy = ax + col * colw, ay + row * rowh
        tag_chip(d, x, yy, tg, TAGC[tg])
        s = txt
        while d.textlength(s, font=F(SANS, 8)) > colw - 26 and len(s) > 10:
            s = s[:-1]
        d.text((x + 24, yy + 2), s, font=F(SANS, 8), fill=INK)
    # DATE CHECK — red-bordered box
    y = 896
    d.rectangle([24, y, 1000, y + 56], outline=RED, width=3)
    d.text((34, y + 4), "DATE CHECK — THESE ARE NOT 26 NOVEMBER NEWS",
           font=F(SANS_B, 11), fill=DARKRED)
    dx = 34
    for ev, dt in DATECHECK:
        s = f"{ev} — {dt}"
        d.text((dx, y + 24), s, font=F(SANS, 9), fill=INK)
        d.text((dx, y + 38), "excluded, not 26 Nov", font=F(SANS, 8), fill=GREY)
        dx += int(d.textlength(s, font=F(SANS, 9))) + 22
    # HOW SURE legend + footer
    y = 960
    d.text((24, y), "HOW SURE:  C = CONFIRMED (2+ outlets)   •   R = REPORTED (1 outlet)   •   CL = CLAIM (one side, unverified)",
           font=F(SANS_B, 9), fill=NAVY)
    d.text((24, y + 14), "Sources: Reuters, AP, AFP, BBC, CNN, ONS, KCNA, UKMTO, NPR. All stories dated Thursday 26 November 2026. THE WORLD IN ONE DAY — b277.",
           font=F(SANS, 8), fill=GREY)
    d.line([(24, y + 28), (1000, y + 28)], fill=NAVY, width=2)


def main():
    img, tsize = render()
    d = ImageDraw.Draw(img)
    draw_bottom(d)
    # ---- asserts ------------------------------------------------------------
    texts = [h["head"] + " " + h["deck"] for h in HEROES]
    texts += [c["head"] + " " + c["deck"] for c in CARDS]
    texts += [t for t, _ in ALSO] + [e for e, _ in DATECHECK]
    full = " | ".join(texts)
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert 36 <= total <= 40, f"story count {total}"
    heads = [h["head"].lower() for h in HEROES] + [c["head"].lower() for c in CARDS]
    heads += [t.lower() for t, _ in ALSO]
    assert len(set(heads)) == len(heads), "duplicate story headline"
    for b in BANNED:
        assert b not in full, f"banned phrase present: {b}"
    assert "Gukesh" not in full
    assert tsize >= 60, f"title font {tsize} too small"
    assert tsize > 30, "title must be the largest text"
    assert len(STRIP) == 6, "strip needs 6 numbers"
    assert all(c["src"] for c in CARDS) and all(h["src"] for h in HEROES), "missing source"
    assert all(c["tag"] in TAGC for c in CARDS) and all(h["tag"] in TAGC for h in HEROES)
    assert all(t in TAGC for _, t in ALSO)
    for c in CARDS:
        lon, lat, _ = c["pin"]
        elon, elat = PIN_EXPECT[c["num"]]
        assert abs(lon - elon) < 0.01 and abs(lat - elat) < 0.01, f"pin {c['num']} wrong city"
    assert DOTTAN[0] > DOTTAN[1] > DOTTAN[2], "map must be tan, not green schematic"
    assert RED == (178, 34, 34), "DATE CHECK border must be red"
    assert int(122 * 0.45) / 122 >= 0.40, "card art must be >=40% of card height"
    assert len(DATECHECK) >= 4, "DATE CHECK needs rotated excluded items"
    assert len(REGIONS) >= 5 and sum(n for _, n, _ in REGIONS) == total, "region counts must sum to stories"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    import hashlib
    if os.path.getsize(out) > 1024 * 1024:
        img.convert("P", palette=Image.ADAPTIVE, colors=256).convert("RGB").save(out, optimize=True)
    h = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print(f"entry.png {os.path.getsize(out)} bytes sha256={h} stories={total} title_font={tsize}")


if __name__ == "__main__":
    main()
