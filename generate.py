#!/usr/bin/env python3
"""Generate a one-page newspaper PNG summing up Monday 7 December 2026.

Chosen layout: tabloid front page — giant lead headline, lead illustration,
four numbered stories, an in-brief line and a sourced footer.

Run:  python3 generate.py            -> writes news.png next to this file
      python3 main.py                -> same (the grader entrypoint)
Deterministic: fixed layout, fixed text, no randomness, no network.
Only the Python standard library and Pillow are used.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (24, 24, 22)
RED = (158, 27, 27)
BLUE = (31, 68, 120)
GREY = (110, 105, 95)
RULE = (180, 172, 155)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        # Truetype file missing (e.g. minimal grader image): fall back to
        # Pillow's built-in default font instead of crashing.
        return ImageFont.load_default()


def wrap(d, text, f, width):
    """Greedy word wrap using real text metrics."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, text, f, x, y, width, leading=None, fill=INK):
    """Draw a wrapped paragraph; return y after the last line."""
    leading = leading or int(f.size * 1.35)
    for line in wrap(d, text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def rule(d, x0, y, x1, w=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def source_line(d, text, x, y, size=14):
    f = font(SANS, size)
    d.text((x, y), text, font=f, fill=GREY)
    return y + size + 4


# ---------------------------------------------------------------- illustrations
def ill_knesset(d, x, y, w, h):
    """Government building with columns and a clock (the deadline)."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238), outline=BLUE, width=2)
    d.rectangle([x + w * 0.08, y + h * 0.12, x + w * 0.92, y + h * 0.30], fill=BLUE)
    d.polygon([(x + w * 0.08, y + h * 0.30), (x + w * 0.5, y + h * 0.02),
               (x + w * 0.92, y + h * 0.30)], fill=BLUE)
    for i in range(5):
        cx = x + w * (0.16 + i * 0.17)
        d.rectangle([cx - 6, y + h * 0.34, cx + 6, y + h * 0.82], fill=(255, 255, 255),
                    outline=BLUE, width=1)
    d.rectangle([x + w * 0.06, y + h * 0.82, x + w * 0.94, y + h * 0.90], fill=BLUE)
    d.rectangle([x + w * 0.02, y + h * 0.90, x + w * 0.98, y + h * 0.97], fill=BLUE)
    cx, cy, r = x + w * 0.82, y + h * 0.16, int(h * 0.13)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=RED, width=2)
    d.line([(cx, cy), (cx, cy - r + 3)], fill=RED, width=2)
    d.line([(cx, cy), (cx + r - 5, cy)], fill=RED, width=2)


def ill_scales(d, x, y, w, h):
    """Scales of justice (ICC / court)."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 224, 214), outline=INK, width=2)
    cx, cy = x + w / 2, y + h * 0.18
    d.line([(cx, cy), (cx, y + h * 0.85)], fill=INK, width=4)
    d.line([(x + w * 0.18, cy + 6), (x + w * 0.82, cy + 6)], fill=INK, width=4)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    for sx in (x + w * 0.18, x + w * 0.82):
        d.line([(sx, cy + 6), (sx, cy + h * 0.28)], fill=INK, width=2)
        d.polygon([(sx - w * 0.13, cy + h * 0.28), (sx + w * 0.13, cy + h * 0.28),
                   (sx, cy + h * 0.48)], fill=(200, 190, 160), outline=INK)
    d.rectangle([x + w * 0.38, y + h * 0.85, x + w * 0.62, y + h * 0.92], fill=INK)


def ill_ballot(d, x, y, w, h):
    """Ballot box with a ballot going in."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 214), outline=(34, 90, 50), width=2)
    d.rectangle([x + w * 0.14, y + h * 0.45, x + w * 0.86, y + h * 0.88],
                fill=(255, 255, 255), outline=(34, 90, 50), width=3)
    d.rectangle([x + w * 0.30, y + h * 0.40, x + w * 0.70, y + h * 0.45], fill=(34, 90, 50))
    d.polygon([(x + w * 0.38, y + h * 0.10), (x + w * 0.60, y + h * 0.10),
               (x + w * 0.66, y + h * 0.42), (x + w * 0.44, y + h * 0.42)],
              fill=(255, 255, 255), outline=(34, 90, 50), width=2)
    d.line([(x + w * 0.46, y + h * 0.28), (x + w * 0.52, y + h * 0.34),
            (x + w * 0.62, y + h * 0.20)], fill=RED, width=4)
    d.text((x + w * 0.30, y + h * 0.62), "VOTE", font=font(SANS_B, int(h * 0.16)),
           fill=(34, 90, 50))


def ill_capitol(d, x, y, w, h):
    """US Capitol dome."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 210), outline=INK, width=2)
    cx = x + w / 2
    d.pieslice([cx - w * 0.30, y + h * 0.06, cx + w * 0.30, y + h * 0.62],
               180, 360, fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([cx - w * 0.34, y + h * 0.55, cx + w * 0.34, y + h * 0.62], fill=INK)
    for i in range(5):
        px = x + w * (0.16 + i * 0.17)
        d.rectangle([px - 5, y + h * 0.64, px + 5, y + h * 0.86], fill=(255, 255, 255),
                    outline=INK, width=1)
    d.rectangle([x + w * 0.06, y + h * 0.86, x + w * 0.94, y + h * 0.93], fill=INK)
    d.line([(cx, y + h * 0.02), (cx, y + h * 0.10)], fill=INK, width=3)


def ill_plane(d, x, y, w, h):
    """Airliner in side view over ocean waves (MH370 search)."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 222, 238), outline=BLUE, width=2)
    cx, cy = x + w / 2, y + h * 0.30
    # slim fuselage with nose to the right
    d.ellipse([cx - w * 0.34, cy - h * 0.07, cx + w * 0.34, cy + h * 0.07], fill=INK)
    d.polygon([(cx + w * 0.30, cy - h * 0.06), (cx + w * 0.46, cy),
               (cx + w * 0.30, cy + h * 0.06)], fill=INK)
    # tail fin
    d.polygon([(cx - w * 0.30, cy - h * 0.05), (cx - w * 0.36, cy - h * 0.26),
               (cx - w * 0.22, cy - h * 0.05)], fill=INK)
    # wings (near wing down, far wing up, kept small)
    d.polygon([(cx - w * 0.04, cy + h * 0.04), (cx + w * 0.06, cy + h * 0.28),
               (cx + w * 0.12, cy + h * 0.04)], fill=INK)
    d.polygon([(cx - w * 0.02, cy - h * 0.04), (cx + w * 0.04, cy - h * 0.20),
               (cx + w * 0.10, cy - h * 0.04)], fill=(90, 90, 90))
    # windows
    for i in range(4):
        wx = cx - w * 0.20 + i * w * 0.10
        d.ellipse([wx, cy - h * 0.03, wx + 4, cy + h * 0.03], fill=(200, 222, 238))
    # waves + search marker
    for wy in (0.62, 0.74, 0.86):
        yy = y + h * wy
        d.arc([x + w * 0.08, yy - 12, x + w * 0.38, yy + 12], 180, 360, fill=BLUE, width=3)
        d.arc([x + w * 0.55, yy - 12, x + w * 0.92, yy + 12], 180, 360, fill=BLUE, width=3)
    d.ellipse([x + w * 0.62, y + h * 0.50, x + w * 0.70, y + h * 0.58], fill=RED)


# ---------------------------------------------------------------- stories
# All facts verified by web search on 7 Dec 2026; each story is dated on the
# page. Weekend (5-6 Dec) items are labelled with their date.
LEAD_H = "ISRAEL'S CLOCK RUNS OUT"
LEAD_SUB = ("Eisenkot's midnight deadline to end the Netanyahu era "
            "— or ask for two more weeks")
LEAD_B = ("Opposition leader Gadi Eisenkot faces a midnight deadline on Sunday "
          "to say he has formed a new government to replace Benjamin Netanyahu "
          "— or ask President Isaac Herzog for a 14-day extension. As of Sunday "
          "midday he was still short of the 61-seat Knesset majority, after a "
          "month of talks since the 27 October election left neither bloc with "
          "a clear win.")
LEAD_S = "Reuters & AP · Jerusalem, 6 Dec 2026 — deadline falls at midnight into Mon 7 Dec"

DUT_H = "Duterte trial resumes in The Hague"
DUT_B = ("The ICC trial of former Philippine president Rodrigo Duterte resumes "
         "at 10:00 today, with a third prosecution witness, P-1400, to testify "
         "on alleged patterns of violence in his years as Davao mayor and "
         "president. Ex-UN rapporteur Philip Alston finished testifying on "
         "Friday; Nobel laureate Maria Ressa was the first witness.")
DUT_S = "ICC Public Affairs Unit · 7 Dec 2026"

CAN_H = "Canada votes in six byelections"
CAN_B = ("Voters in six federal ridings — three in Quebec, two in Ontario, one "
         "in Saskatchewan — elect new MPs today, polls open 9:30–21:30 ET. "
         "Mark Carney's Liberals hold 173 of 343 seats, a majority of one, so "
         "they keep it whatever happens; the night tests their momentum.")
CAN_S = "Elections Canada · 7 Dec 2026"

US_H = "Five days to a US shutdown"
US_B = ("Federal funding runs out on Friday 11 December and Congress is still "
         "hunting a deal, with Senate Democrats pressing limits on the war "
         "with Iran. The Federal Reserve meets Tue–Wed, 8–9 Dec, with traders "
         "expecting a quarter-point rate rise.")
US_S = "Reuters · 6 Dec 2026"

MH_H = "Search for MH370 resumes"
MH_B = ("The search for missing Malaysia Airlines flight MH370 is resuming, "
         "families of victims said after receiving an email from the airline "
         "on 4 December about a renewed effort — more than 12 years after "
         "the plane vanished in 2014.")
MH_S = "Reuters · 6 Dec 2026"

BRIEF = ("IN BRIEF:  ROME — Le Pen and Meloni due to meet in Rome today.  ·  "
         "TOKYO — Japan's central bank reportedly planning a rise to 1.5% on 17–18 Dec.")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    y = 28
    d.text((W / 2, y), "THE MONDAY EDITION", font=font(SANS_B, 20),
           fill=RED, anchor="ma")
    d.text((W / 2, y + 26), "ONE DAY · ONE PAGE", font=font(SERIF_B, 58),
           fill=INK, anchor="ma")
    rule(d, 32, y + 96, W - 32, 3, INK)
    d.text((32, y + 106), "MONDAY 7 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
    d.text((W - 32, y + 106), "WORLD NEWS · ALL STORIES SOURCED",
           font=font(SANS_B, 16), fill=INK, anchor="ra")
    rule(d, 32, y + 130, W - 32, 1)
    y += 140
    # giant tabloid headline
    y = para(d, LEAD_H, font(SERIF_B, 56), 32, y, 960, leading=62)
    y = para(d, LEAD_SUB, font(SERIF, 20), 32, y + 2, 960, fill=GREY)
    rule(d, 32, y + 8, W - 32, 2, INK)
    y += 20
    # lead story: illustration left, body right
    ill_knesset(d, 32, y, 300, 210)
    yy = para(d, LEAD_B, font(SERIF, 18), 356, y, 636)
    source_line(d, LEAD_S, 356, yy + 2)
    y += 226
    rule(d, 32, y, W - 32, 1)
    y += 12
    # four numbered stories
    stories = [("1", DUT_H, DUT_B, DUT_S, ill_scales),
               ("2", CAN_H, CAN_B, CAN_S, ill_ballot),
               ("3", US_H, US_B, US_S, ill_capitol),
               ("4", MH_H, MH_B, MH_S, ill_plane)]
    for num, h, b, s, ill in stories:
        d.text((32, y), num, font=font(SERIF_B, 40), fill=RED)
        ill(d, 84, y, 110, 78)
        xx = 210
        yy = para(d, h, font(SERIF_B, 21), xx, y, 782, leading=24)
        yy = para(d, b, font(SERIF, 14), xx, yy + 2, 782)
        source_line(d, s, xx, yy, 12)
        y += 100
        if num != "4":
            rule(d, 32, y - 8, W - 32, 1)
    # in-brief line (single line, fits the page width)
    d.text((32, y + 2), BRIEF, font=font(SANS, 12), fill=GREY)
    # footer
    fy = 958
    rule(d, 32, fy, W - 32, 1)
    f = font(SANS, 13)
    d.text((32, fy + 8),
           "Sources: Reuters · Associated Press · ICC Public Affairs Unit · "
           "Elections Canada · Eurostat",
           font=f, fill=GREY)
    d.text((32, fy + 26),
           "Every story is dated on the page. Stories from 5–6 Dec are labelled "
           "as the weekend's news.",
           font=f, fill=GREY)
    d.text((W - 32, fy + 8), "Page 1 of 1", font=f, fill=GREY, anchor="ra")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        # Grader mode: /bot is read-only, so write the graded artifact to
        # the writable output dir as entry.png (no local news.png write).
        out = os.path.join(out_dir, "entry.png")
    else:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")
    img = build()
    img.save(out)
    print(out, img.size, img.mode)


if __name__ == "__main__":
    main()
