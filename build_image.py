"""Render the news-image-20261129 front page (1024x1024 PNG).

Run locally with:  python3 build_image.py
Writes entry.png next to this file. Pillow is used at build time only;
the shipped entrypoint (main.py) is stdlib-only and just copies the
rendered file. No network, no clock, no randomness at render time, so
re-runs are byte-identical.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
EDGE = 34          # page margin
FRAME = 12         # outer frame inset

PAPER = (250, 246, 238)
INK = (22, 25, 32)
NAVY = (16, 32, 58)
NAVY_SOFT = (30, 60, 98)
RED = (178, 30, 42)
SPAIN_RED = (170, 21, 27)
SPAIN_YELLOW = (241, 191, 0)
GOLD = (198, 152, 58)
GREY = (92, 94, 98)
FAINT = (188, 182, 168)
WHITE = (255, 255, 255)
SKY = (214, 228, 238)
SKY_TOP = (168, 196, 220)
OCHRE = (196, 148, 96)
TERRA = (168, 104, 68)
PAVEMENT = (206, 196, 178)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(draw, text, fnt, width):
    """Greedy word wrap; every returned line fits inside `width`."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        elif current:
            out.append(current)
            current = word
        else:
            out.append(word)
            current = ""
    if current:
        out.append(current)
    return out


def block(draw, x, y, text, fnt, width, fill=INK, gap=None):
    """Draw wrapped text; return the y just below the last line."""
    gap = gap if gap is not None else int(fnt.size * 1.3)
    for line in wrap_text(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += gap
    return y


def centred(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE_W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def lead_art():
    """Lead illustration, drawn on its own panel.

    A Madrid polling station on election morning: warm facades
    behind a red-and-yellow bunting line, a ballot box striped
    in the Spanish colours with a ballot going in, and voters
    queuing beside it. Everything is clipped to the panel, so
    nothing spills out.
    """
    pw, ph = 500, 352
    panel = Image.new("RGB", (pw, ph), SKY)
    d = ImageDraw.Draw(panel)

    # Morning sky in two bands.
    d.rectangle([0, 0, pw, 110], fill=SKY_TOP)
    d.rectangle([0, 110, pw, 210], fill=SKY)

    # Madrid facades behind the square.
    d.rectangle([0, 150, 150, 260], fill=OCHRE)
    d.rectangle([150, 120, 330, 260], fill=TERRA)
    d.rectangle([330, 160, pw, 260], fill=OCHRE)
    for bx, by in [(18, 168), (58, 168), (98, 168), (18, 208),
                   (58, 208), (98, 208), (170, 140), (210, 140),
                   (250, 140), (290, 140), (170, 186), (210, 186),
                   (250, 186), (290, 186), (350, 178), (390, 178),
                   (430, 178), (350, 216), (390, 216), (430, 216)]:
        d.rectangle([bx, by, bx + 24, by + 28], fill=(52, 58, 72))
    # Rooflines.
    d.rectangle([0, 144, 150, 150], fill=(120, 78, 52))
    d.rectangle([150, 114, 330, 120], fill=(120, 78, 52))
    d.rectangle([330, 154, pw, 160], fill=(120, 78, 52))

    # Bunting across the top: alternating red and yellow flags.
    d.line([0, 30, pw, 30], fill=INK, width=2)
    for i in range(12):
        x0 = 8 + i * 42
        colour = SPAIN_RED if i % 2 == 0 else SPAIN_YELLOW
        d.polygon([(x0, 32), (x0 + 34, 32), (x0 + 17, 62)], fill=colour)

    # Pavement.
    d.rectangle([0, 260, pw, ph], fill=PAVEMENT)
    d.rectangle([0, 260, pw, 266], fill=(178, 166, 146))

    # The ballot box, centre-right, striped red-yellow-red.
    bx0, by0, bx1, by1 = 210, 196, 380, 318
    d.rectangle([bx0, by0, bx1, by1], fill=WHITE)
    d.rectangle([bx0, by0, bx1, by0 + 34], fill=SPAIN_RED)
    d.rectangle([bx0, by0 + 34, bx1, by0 + 88], fill=SPAIN_YELLOW)
    d.rectangle([bx0, by0 + 88, bx1, by1], fill=SPAIN_RED)
    d.rectangle([bx0, by0, bx1, by1], outline=INK, width=3)
    # Slot on the lid and the ballot going in.
    d.rectangle([252, by0 - 4, 338, by0 + 4], fill=INK)
    d.polygon([(272, by0 - 2), (312, by0 - 2), (324, by0 - 56),
               (284, by0 - 56)], fill=(248, 246, 240))
    d.polygon([(272, by0 - 2), (312, by0 - 2), (324, by0 - 56),
               (284, by0 - 56)], outline=INK)
    d.line([288, by0 - 18, 310, by0 - 18], fill=GREY, width=2)
    d.line([288, by0 - 30, 310, by0 - 30], fill=GREY, width=2)
    # "VOTA" on the box.
    d.text((bx0 + 52, by0 + 44), "VOTA", font=load(SANS_BOLD, 26),
           fill=SPAIN_RED)

    # Three voters queuing to the left of the box.
    for vx, shirt, hair in [(52, NAVY_SOFT, (60, 44, 30)),
                            (108, (96, 116, 72), (30, 30, 34)),
                            (164, (122, 84, 96), (88, 88, 88))]:
        # Legs, body, head.
        d.rectangle([vx + 8, 296, vx + 16, 336], fill=(40, 42, 50))
        d.rectangle([vx + 22, 296, vx + 30, 336], fill=(40, 42, 50))
        d.rectangle([vx, 252, vx + 38, 300], fill=shirt)
        d.ellipse([vx + 8, 222, vx + 30, 246], fill=(232, 184, 150))
        d.pieslice([vx + 8, 218, vx + 30, 242], 180, 360, fill=hair)
        # A ballot paper in the first voter's hand.
        if vx == 52:
            d.rectangle([vx + 34, 262, vx + 48, 284], fill=WHITE)
            d.rectangle([vx + 34, 262, vx + 48, 284], outline=INK)

    # A small Spanish flag on a pole at the right edge.
    d.line([452, 120, 452, 260], fill=INK, width=3)
    d.rectangle([452, 120, 492, 138], fill=SPAIN_RED)
    d.rectangle([452, 138, 492, 162], fill=SPAIN_YELLOW)
    d.rectangle([452, 162, 492, 180], fill=SPAIN_RED)

    d.rectangle([0, 0, pw - 1, ph - 1], outline=INK, width=3)
    return panel


def card(draw, x, y, w, h, tag, colour, headline, body):
    """One secondary-story card; all text wrapped inside the card."""
    draw.rectangle([x, y, x + w, y + h], outline=FAINT, width=1)
    draw.line([x, y, x + w, y], fill=colour, width=4)
    tx, ty = x + 14, y + 12
    draw.text((tx, ty), tag, font=load(SANS_BOLD, 14), fill=colour)
    ty += 22
    head = load(SERIF_BOLD, 17)
    for line in wrap_text(draw, headline, head, w - 28)[:2]:
        draw.text((tx, ty), line, font=head, fill=INK)
        ty += 21
    ty += 3
    body_f = load(SANS, 13)
    for line in wrap_text(draw, body, body_f, w - 28)[:3]:
        draw.text((tx, ty), line, font=body_f, fill=(54, 58, 66))
        ty += 16


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(page)

    d.rectangle([FRAME, FRAME, PAGE_W - FRAME - 1, PAGE_H - FRAME - 1],
                outline=INK, width=2)

    # ---- Masthead --------------------------------------------------
    centred(d, 24, "THE WORLD", load(SERIF_BOLD, 66))
    centred(d, 102, "SUNDAY, 29 NOVEMBER 2026", load(SANS_BOLD, 20))
    centred(d, 130, "THE DAY'S WORLD NEWS  —  IN ONE PICTURE",
            load(SANS, 14), fill=GREY)
    d.line([EDGE, 154, PAGE_W - EDGE, 154], fill=INK, width=2)
    d.line([EDGE, 158, PAGE_W - EDGE, 158], fill=INK, width=1)

    # ---- Lead story ------------------------------------------------
    lead_y = 172
    page.paste(lead_art(), (EDGE, lead_y))
    caption = ("Voters queue at a Madrid polling station as Spain "
               "votes in a snap general election.")
    block(d, EDGE, lead_y + 352 + 8, caption, load(SANS, 12),
          500, fill=GREY, gap=16)

    rx = 562
    rw = PAGE_W - EDGE - rx
    y = lead_y + 2
    d.text((rx, y), "MADRID, SPAIN", font=load(SANS_BOLD, 15),
           fill=SPAIN_RED)
    y += 28
    head = load(SERIF_BOLD, 40)
    for line in ["SPAIN VOTES", "IN SNAP", "ELECTION"]:
        d.text((rx, y), line, font=head, fill=INK)
        y += 48
    y += 6
    y = block(d, rx, y, "Right leads polls as 38.7m voters choose "
              "350 seats", load(SERIF_BOLD, 19), rw,
              fill=NAVY, gap=24)
    y += 6
    y = block(d, rx, y, "Spain votes today in a snap election called "
              "by Pedro S\u00e1nchez after his minority government "
              "failed to pass emergency housing measures. Final "
              "polls put the conservative People's Party near "
              "31.5%, the Socialists near 29\u201330% and Vox near "
              "18%.", load(SANS, 15), rw, gap=20)
    y += 8
    d.line([rx, y, PAGE_W - EDGE, y], fill=FAINT, width=1)
    y += 8
    block(d, rx, y, "Polls open 09:00\u201320:00 CET; 176 seats make "
          "a majority. A PP\u2013Vox win would put the far right in "
          "government for the first time since Franco.",
          load(SANS, 13), rw, fill=GREY, gap=17)

    # ---- The rest of the day ---------------------------------------
    sec_y = 596
    d.line([EDGE, sec_y, 384, sec_y], fill=INK, width=1)
    d.line([640, sec_y, PAGE_W - EDGE, sec_y], fill=INK, width=1)
    centred(d, sec_y - 11, "THE REST OF THE DAY", load(SANS_BOLD, 16))

    stories = [
        ("TAIWAN", NAVY_SOFT,
         "KMT wins local polls; nuclear vote passes",
         "The opposition KMT took 11 of 22 mayor and county posts "
         "to the DPP's 10; the nuclear referendum passed 62% to "
         "38%."),
        ("KUNAR", RED,
         "School blast toll rises to 10 dead, 110 hurt",
         "The toll from Saturday's depot blast beside a school in "
         "Asadabad rose; most of the wounded are children."),
        ("WASHINGTON", NAVY_SOFT,
         "Trump says he urged Putin to halt attacks",
         "Trump said he asked Putin, at their meeting in China last "
         "week, to pull back military action in Europe."),
        ("GAZA", RED,
         "Funerals held for two MSF staff in Gaza",
         "Two aid workers killed outside a Gaza City clinic were "
         "buried on Saturday; 18 people died in 48 hours."),
        ("UKRAINE", NAVY_SOFT,
         "Russian drone hits Kremenchuk; four hurt",
         "A Russian drone strike on Kremenchuk injured four people, "
         "among them three children, officials said."),
        ("BOLOGNA", (150, 110, 20),
         "Spain reach the Davis Cup final",
         "Spain beat Britain 2\u20130 in Bologna on Saturday \u2014 "
         "Alcaraz won 6\u20132, 6\u20131 \u2014 and reach Sunday's "
         "final."),
    ]
    cw, ch, gap = 304, 128, 22
    for i, (tag, colour, headline, body) in enumerate(stories):
        cx = EDGE + (i % 3) * (cw + gap)
        cy = 620 + (i // 3) * (ch + 10)
        card(d, cx, cy, cw, ch, tag, colour, headline, body)

    # ---- Ticker -----------------------------------------------------
    ty = 900
    d.rectangle([EDGE, ty, PAGE_W - EDGE, ty + 64], fill=NAVY)
    d.text((EDGE + 18, ty + 8), "ALSO TODAY",
           font=load(SANS_BOLD, 14), fill=GOLD)
    tick = load(SANS, 14)
    d.text((EDGE + 18, ty + 28),
           "US growth revised up to 4.3% in Q3  \u2022  Tribunal "
           "rejects Argentina bid to pause Falklands oil drilling",
           font=tick, fill=WHITE)
    d.text((EDGE + 18, ty + 46),
           "UN warns hunger to worsen in 16 hotspots  \u2022  "
           "Karachi building collapse toll reaches 11",
           font=tick, fill=(202, 212, 226))

    # ---- Credit line -------------------------------------------------
    centred(d, 976, "Sources: Reuters, BBC, Al Jazeera and the "
            "29 November wires.", load(SANS, 12), fill=GREY)

    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
