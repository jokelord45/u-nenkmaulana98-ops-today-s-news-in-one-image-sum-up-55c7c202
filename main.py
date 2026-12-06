# the-world-today: draws one newspaper front page (1024x1024 PNG) summing up
# Monday 7 December 2026's world news, from real wire reports dated
# Sunday 6 December 2026 (the latest available at press time).
#
# Run:  python3 main.py            (writes /output/entry.png in the grader)
#       MAKEFUN_OUTPUT_DIR=out python3 main.py   (local run)
#
# Python 3.13 + Pillow. No network, no external images: every illustration
# is drawn from simple shapes.

import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

W = H = 1024
PAPER = (248, 243, 232)
INK = (26, 26, 26)
RED = (139, 26, 26)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
SKY = (214, 226, 232)

FONT_PATHS = {
    "serif_b": [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ],
    "serif": [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ],
    "serif_i": [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
    ],
    "sans_b": [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def font(kind, size):
    for p in FONT_PATHS.get(kind, []):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    """Draw wrapped paragraph; return y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, w, weight=2, color=RULE):
    draw.rectangle([x, y, x + w, y + weight - 1], fill=color)
    return y + weight


def double_rule(draw, x, y, w):
    rule(draw, x, y, w, 3)
    rule(draw, x, y + 6, w, 1)
    return y + 10


# ---------------------------------------------------------------- illustrations
def ill_mine_raw(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(233, 214, 178))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * 0.42], fill=(246, 214, 150))
    d.ellipse([x1 - 78, y0 + 14, x1 - 28, y0 + 64], fill=(240, 178, 60))
    d.polygon([(x0, y0 + 120), (x0 + 110, y0 + 55), (x0 + 220, y0 + 120)],
              fill=(176, 132, 84))
    d.polygon([(x0 + 150, y0 + 120), (x0 + 260, y0 + 70), (x0 + 334, y0 + 120)],
              fill=(150, 108, 66))
    d.rectangle([x0, y0 + 120, x1, y1], fill=(214, 188, 148))
    # mine headframe
    hx = x0 + 60
    d.line([(hx, y1 - 8), (hx + 26, y0 + 78)], fill=(70, 52, 34), width=5)
    d.line([(hx + 52, y1 - 8), (hx + 26, y0 + 78)], fill=(70, 52, 34), width=5)
    d.line([(hx + 6, y0 + 110), (hx + 46, y0 + 110)], fill=(70, 52, 34), width=4)
    d.rectangle([hx + 14, y0 + 74, hx + 38, y0 + 96], fill=(90, 66, 40))
    # camp buildings + truck
    d.rectangle([x0 + 130, y1 - 62, x0 + 210, y1 - 8], fill=(122, 96, 66))
    d.rectangle([x0 + 220, y1 - 46, x0 + 290, y1 - 8], fill=(146, 118, 84))
    d.rectangle([x0 + 236, y1 - 34, x0 + 268, y1 - 20], fill=(60, 52, 40))
    d.ellipse([x0 + 140, y1 - 22, x0 + 158, y1 - 4], fill=(40, 36, 30))
    d.ellipse([x0 + 182, y1 - 22, x0 + 200, y1 - 4], fill=(40, 36, 30))
    d.rectangle(box, outline=(60, 58, 52), width=2)


def ill_skyline_raw(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(58, 48, 74))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * 0.45], fill=(196, 110, 70))
    d.ellipse([x1 - 70, y0 + 18, x1 - 26, y0 + 62], fill=(240, 200, 120))
    bw, bh = 52, 150
    for i, h in enumerate([120, 170, 100, 185, 140, 110]):
        bx = x0 + 8 + i * 56
        d.rectangle([bx, y1 - h, bx + bw, y1], fill=(34, 30, 48))
        for wy in range(y1 - h + 14, y1 - 12, 22):
            d.rectangle([bx + 8, wy, bx + 18, wy + 10], fill=(240, 190, 90))
    # smoke plume
    d.ellipse([x0 + 120, y0 + 26, x0 + 170, y0 + 66], fill=(120, 112, 116))
    d.ellipse([x0 + 140, y0 + 8, x0 + 186, y0 + 44], fill=(140, 132, 134))
    d.rectangle(box, outline=(60, 58, 52), width=2)


def ill_scales_raw(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 228, 216))
    cx = (x0 + x1) // 2
    d.rectangle([cx - 4, y0 + 22, cx + 4, y1 - 26], fill=(90, 78, 58))
    d.rectangle([x0 + 40, y0 + 34, x1 - 40, y0 + 42], fill=(90, 78, 58))
    d.ellipse([cx - 12, y0 + 10, cx + 12, y0 + 34], fill=(178, 140, 60))
    for sx in (x0 + 52, x1 - 52):
        d.line([(sx, y0 + 42), (sx - 26, y0 + 96)], fill=(90, 78, 58), width=3)
        d.line([(sx, y0 + 42), (sx + 26, y0 + 96)], fill=(90, 78, 58), width=3)
        d.pieslice([sx - 30, y0 + 92, sx + 30, y0 + 122], 0, 180,
                   fill=(178, 140, 60))
    d.rectangle([cx - 34, y1 - 26, cx + 34, y1 - 14], fill=(90, 78, 58))
    d.rectangle(box, outline=(60, 58, 52), width=2)


def ill_tanker_raw(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(196, 214, 226))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * 0.5], fill=(238, 200, 150))
    d.ellipse([x0 + 24, y0 + 16, x0 + 64, y0 + 56], fill=(240, 178, 60))
    d.rectangle([x0, y0 + 108, x1, y1], fill=(52, 96, 130))
    d.rectangle([x0 + 46, y0 + 74, x1 - 46, y0 + 112], fill=(120, 44, 36))
    for i, c in enumerate([(200, 90, 60), (60, 110, 80), (180, 150, 60)]):
        d.rectangle([x0 + 70 + i * 62, y0 + 52, x0 + 124 + i * 62, y0 + 74],
                    fill=c)
    # flames + smoke above the tanker
    d.polygon([(x0 + 150, y0 + 52), (x0 + 168, y0 + 18), (x0 + 186, y0 + 52)],
              fill=(230, 110, 30))
    d.polygon([(x0 + 196, y0 + 52), (x0 + 212, y0 + 26), (x0 + 228, y0 + 52)],
              fill=(240, 160, 40))
    d.ellipse([x0 + 200, y0 + 2, x0 + 244, y0 + 30], fill=(110, 104, 100))
    d.rectangle(box, outline=(60, 58, 52), width=2)


def ill_capitol_raw(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 230, 236))
    cx = (x0 + x1) // 2
    d.rectangle([x0, y1 - 26, x1, y1], fill=(150, 158, 150))
    d.rectangle([cx - 26, y0 + 92, cx + 26, y1 - 26], fill=(236, 236, 228))
    d.pieslice([cx - 52, y0 + 34, cx + 52, y0 + 118], 180, 360,
               fill=(236, 236, 228))
    d.rectangle([cx - 52, y0 + 76, cx + 52, y0 + 94], fill=(236, 236, 228))
    d.rectangle([cx - 3, y0 + 18, cx + 3, y0 + 40], fill=(90, 78, 58))
    d.polygon([(cx + 3, y0 + 18), (cx + 34, y0 + 26), (cx + 3, y0 + 34)],
              fill=(150, 40, 40))
    for wx in range(x0 + 30, x1 - 30, 44):
        d.rectangle([wx, y1 - 84, wx + 22, y1 - 26], fill=(210, 214, 210))
        d.rectangle([wx + 4, y1 - 80, wx + 18, y1 - 30], fill=(160, 168, 170))
    d.rectangle(box, outline=(60, 58, 52), width=2)

# Illustrations are drawn once at a fixed 340x260 canvas and scaled to fit
# any box, so card thumbnails and the lead picture share the same artwork.
RAW_W, RAW_H = 340, 260


def _scaled(raw, d, box):
    tmp = Image.new("RGB", (RAW_W, RAW_H), PAPER)
    raw(ImageDraw.Draw(tmp), (0, 0, RAW_W, RAW_H))
    x0, y0, x1, y1 = box
    d._image.paste(tmp.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    d.rectangle(box, outline=(60, 58, 52), width=2)


def ill_mine(d, box):
    _scaled(ill_mine_raw, d, box)


def ill_skyline(d, box):
    _scaled(ill_skyline_raw, d, box)


def ill_scales(d, box):
    _scaled(ill_scales_raw, d, box)


def ill_tanker(d, box):
    _scaled(ill_tanker_raw, d, box)


def ill_capitol(d, box):
    _scaled(ill_capitol_raw, d, box)


# ---------------------------------------------------------------- front page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, W - 13, H - 13], outline=RULE, width=2)

    x0, x1 = 30, W - 30
    cw = x1 - x0
    y = 30

    # Masthead
    y = double_rule(d, x0, y, cw)
    title = "THE WORLD TODAY"
    tf = font("serif_b", 70)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 86
    y = double_rule(d, x0, y, cw)

    # Dateline row
    y += 6
    sf = font("sans_b", 17)
    d.text((x0, y), "MONDAY, 7 DECEMBER 2026", font=sf, fill=INK)
    mid = "ONE PAGE \u2014 THE WORLD'S NEWS"
    d.text(((W - d.textlength(mid, font=sf)) / 2, y), mid, font=sf, fill=INK)
    right = "VOL. I \u2014 No. 1"
    d.text((x1 - d.textlength(right, font=sf), y), right, font=sf, fill=INK)
    y += 26
    y = rule(d, x0, y, cw, 1)
    y += 8

    # Press-time note (honest dating: the stories are the latest real wires)
    note = ("Compiled from wire reports dated Sunday 6 December 2026 \u2014 "
            "the latest available at press time, Monday 7 December 2026 (UTC).")
    nf = font("serif_i", 16)
    d.text(((W - d.textlength(note, font=nf)) / 2, y), note, font=nf, fill=GREY)
    y += 28

    # ---- Lead story ------------------------------------------------------
    y = rule(d, x0, y, cw, 2)
    y += 12
    lead_top = y
    lx, lw = x0, 600
    kf = font("sans_b", 17)
    d.text((lx, y), "LEAD STORY \u2014 PAKISTAN", font=kf, fill=RED)
    y += 26
    hf = font("serif_b", 40)
    y = para(d, lx, y,
             "Eight hostages killed as militants storm Reko Diq mine",
             hf, lw, 48)
    y += 6
    bf = font("serif", 20)
    y = para(d, lx, y,
             "Gunmen attacked the Reko Diq copper-and-gold mining camp in "
             "Balochistan on Sunday, killing eight people including three "
             "foreign nationals. Security forces rescued more than 1,000 "
             "Pakistani and foreign staff in the operation that followed.",
             bf, lw, 27)
    y += 8
    srf = font("sans", 15)
    d.text((lx, y), "Sources: Reuters, BBC News \u2014 6 December 2026",
           font=srf, fill=GREY)
    y += 16
    lead_bottom = max(y, lead_top + 258)
    ill_mine(d, (x0 + 624, lead_top + 2, x1, lead_bottom - 4))
    y = lead_bottom + 12
    y = rule(d, x0, y, cw, 2)
    y += 14

    # ---- Four story cards, 2 x 2 ----------------------------------------
    cards = [
        ("GAZA", "Hamas military chief killed in Gaza strike, IDF says",
         "The IDF says Nafiz Sabih, head of Hamas's military wing, was "
         "killed in an overnight strike in Gaza City.",
         "Source: BBC News \u2014 6 December 2026", ill_skyline),
        ("UNITED STATES", "Fort Hood gunman executed by firing squad",
         "Nidal Hasan was executed in Texas, the first U.S. military "
         "execution since 1961, closing a case that long divided Fort Hood.",
         "Source: The New York Times \u2014 6 December 2026", ill_scales),
        ("IRAN \u2014 THE GULF", "Five tankers ablaze in the Strait of Hormuz, Iran says",
         "Iran's Revolutionary Guards say five oil tankers caught fire after "
         "explosions as they tried to pass the strategic waterway.",
         "Source: Reuters \u2014 6 December 2026", ill_tanker),
        ("UNITED STATES", "Schumer to retire in 2028 after nearly 50 years",
         "Senator Chuck Schumer, the Senate's top Democrat, will not seek "
         "another term, ending a congressional career of almost half a century.",
         "Source: The New York Times \u2014 6 December 2026", ill_capitol),
    ]
    gap = 20
    card_w = (cw - gap) // 2
    card_h = 168
    for row in range(2):
        row_y = y
        for col in range(2):
            kicker, head, body, src, ill = cards[row * 2 + col]
            cx = x0 + col * (card_w + gap)
            d.rectangle([cx, row_y, cx + card_w, row_y + card_h],
                        outline=RULE, width=1)
            thumb = 150
            ill(d, (cx + 10, row_y + 10, cx + 10 + thumb, row_y + card_h - 10))
            tx = cx + 10 + thumb + 12
            twd = cx + card_w - 12 - tx
            ty = row_y + 12
            d.text((tx, ty), kicker, font=font("sans_b", 14), fill=RED)
            ty += 22
            ty = para(d, tx, ty, head, font("serif_b", 21), twd, 25)
            ty += 4
            ty = para(d, tx, ty, body, font("serif", 15), twd, 19)
            d.text((tx, row_y + card_h - 24), src, font=font("sans", 12),
                   fill=GREY)
        y = row_y + card_h + 16

    # ---- In brief ---------------------------------------------------------
    y = rule(d, x0, y, cw, 2)
    y += 8
    d.text((x0, y), "IN BRIEF", font=font("sans_b", 16), fill=RED)
    y += 26
    briefs = [
        "Australia's under-16 social media ban hit 1.5 million accounts in "
        "its first year. \u2014 Meta / Reuters, 6 Dec 2026",
        "ESA's Gaia mission releases a map of two billion stars from half "
        "its 11-year survey. \u2014 ESA, 6 Dec 2026",
        "Isack Hadjar takes a maiden F1 pole at the Abu Dhabi season "
        "finale. \u2014 6 Dec 2026",
    ]
    col_w = (cw - 2 * 24) // 3
    for i, b in enumerate(briefs):
        bx = x0 + i * (col_w + 24)
        para(d, bx, y, b, font("serif", 15), col_w, 19)
    y += 56
    y = rule(d, x0, y, cw, 1)
    y += 8
    foot = ("All stories sourced and dated on the page. Front page drawn by "
            "program \u2014 illustrations are original drawings, no photographs.")
    ff = font("sans", 13)
    d.text(((W - d.textlength(foot, font=ff)) / 2, y), foot, font=ff, fill=GREY)
    y += 22
    assert y <= H - 22, f"page overflow: y={y}"
    return img


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    img = build()
    img.save(OUT_PATH, format="PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    assert img.size == (1024, 1024), img.size
    assert size <= 1_048_576, f"PNG too large: {size} bytes"
    print(f"wrote {OUT_PATH}: {img.size[0]}x{img.size[1]}, {size} bytes")


if __name__ == "__main__":
    main()
