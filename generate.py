#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page.

One 1024x1024 PNG newspaper front page: masthead with the date, one lead
story, five pictured stories and four briefs. Everything is drawn with PIL
primitives from this file alone; no network, no external assets, so the
output is byte-for-byte deterministic.

Run:  python3 generate.py            (writes entry.png next to this file)
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# --- palette: newsprint paper, ink, one red accent -------------------------
PAPER = (248, 244, 233)
INK = (26, 26, 26)
SOFT_INK = (74, 74, 66)
RED = (163, 22, 33)
RULE = (26, 26, 26)
SKY_PALE = (233, 222, 192)
SAND = (214, 186, 132)
OCHRE = (193, 154, 91)
OCHRE_DARK = (166, 124, 61)
BROWN = (122, 90, 52)
NIGHT = (18, 24, 38)
DUSK = (58, 74, 102)
RIVER = (72, 118, 158)
CONCRETE = (148, 148, 142)
FLASH = (245, 158, 44)
FLASH_CORE = (255, 214, 90)
LEAF = (46, 125, 70)
SPACE = (10, 12, 26)
ROCK = (158, 146, 130)
ROCK_DARK = (118, 106, 90)
GOLD = (212, 175, 55)
PANEL = (42, 92, 168)
COURT = (232, 228, 218)
COLUMN = (250, 248, 242)
GAVEL = (122, 74, 34)
STEEL = (120, 124, 128)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(name, size):
    """Load a DejaVu font; fall back to PIL's built-in bitmap font."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


SERIF_B = lambda s: load_font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: load_font("DejaVuSerif.ttf", s)              # noqa: E731
SANS_B = lambda s: load_font("DejaVuSans-Bold.ttf", s)         # noqa: E731
SANS = lambda s: load_font("DejaVuSans.ttf", s)                # noqa: E731


def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, max_w, leading, max_lines=None):
    """Draw wrapped text; returns the y just below the last line drawn."""
    lines = wrap(draw, text, font, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, font, fill):
    """Draw one line centred on cx."""
    w = draw.textlength(text, font=font)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)
    return y


def hrule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# --- picture scenes (each draws inside its own box) ------------------------


def scene_reko(draw, x, y, w, h):
    """Reko Diq mine, Balochistan: desert mountains and a mine headframe."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_PALE)
    # sun
    draw.ellipse([x + w - 92, y + 22, x + w - 32, y + 82], fill=(240, 205, 110))
    # far mountains
    draw.polygon([(x, y + h - 96), (x + 130, y + 44), (x + 260, y + h - 96)],
                 fill=OCHRE)
    draw.polygon([(x + 190, y + h - 96), (x + 330, y + 66), (x + 500, y + h - 96)],
                 fill=OCHRE_DARK)
    # near ridge
    draw.polygon([(x, y + h - 70), (x + 180, y + h - 128), (x + 360, y + h - 70)],
                 fill=BROWN)
    # ground
    draw.rectangle([x, y + h - 70, x + w, y + h], fill=SAND)
    # mine headframe (A-frame tower) on the right
    bx, by = x + w - 150, y + h - 70
    draw.polygon([(bx, by), (bx + 26, by - 118), (bx + 52, by)], fill=INK)
    draw.rectangle([bx + 20, by - 128, bx + 32, by - 112], fill=INK)
    draw.line([(bx + 26, by - 112), (bx + 26, by - 40)], fill=INK, width=3)
    # mine building
    draw.rectangle([x + 60, y + h - 118, x + 190, y + h - 70], fill=(90, 74, 56))
    draw.rectangle([x + 60, y + h - 118, x + 190, y + h - 104], fill=INK)
    draw.rectangle([x + 78, y + h - 96, x + 102, y + h - 70], fill=(60, 50, 38))
    # conveyor line from building to tower
    draw.line([(x + 190, y + h - 96), (bx + 10, by - 30)], fill=INK, width=4)


def scene_kyiv(draw, x, y, w, h):
    """Kyiv under fire, Dnipro dam: skyline, river, dam wall, blast flash."""
    draw.rectangle([x, y, x + w, y + h], fill=NIGHT)
    # dusk band
    draw.rectangle([x, y + h - 58, x + w, y + h], fill=DUSK)
    # skyline silhouettes
    towers = [(0, 62, 34, 96), (40, 44, 66, 96), (72, 70, 92, 96),
              (98, 38, 128, 96), (134, 58, 158, 96), (164, 30, 196, 96),
              (202, 52, 226, 96), (232, 66, 258, 96), (264, 46, 304, 96)]
    for (tx0, ty, tx1, ty1) in towers:
        draw.rectangle([x + tx0, y + ty, x + tx1, y + ty1], fill=(8, 10, 18))
    # lit windows
    for wx, wy in [(12, 70), (52, 56), (108, 50), (146, 66), (176, 42),
                   (212, 62), (240, 74), (276, 56)]:
        draw.rectangle([x + wx, y + wy, x + wx + 5, y + wy + 7],
                       fill=FLASH_CORE)
    # river
    draw.rectangle([x, y + h - 58, x + w, y + h], fill=RIVER)
    draw.line([(x, y + h - 44), (x + w, y + h - 44)], fill=(140, 180, 210), width=2)
    # dam wall across the river
    draw.rectangle([x + 18, y + h - 52, x + w - 18, y + h - 30], fill=CONCRETE)
    for dx in range(48, w - 18, 42):
        draw.line([(x + dx, y + h - 52), (x + dx, y + h - 30)],
                  fill=(110, 110, 104), width=2)
    # blast flash above the dam, left of centre
    cx, cy = x + 92, y + 34
    for (rx, ry) in [(0, -26), (18, -18), (26, 0), (18, 18), (0, 26),
                     (-18, 18), (-26, 0), (-18, -18)]:
        draw.line([(cx, cy), (cx + rx, cy + ry)], fill=FLASH, width=5)
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=FLASH_CORE)


def scene_gambia(draw, x, y, w, h):
    """Gambia votes: flag stripes, a ballot drum, marbles dropping in."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 244, 232))
    # Gambia flag band (red / blue / green)
    draw.rectangle([x, y, x + w, y + 26], fill=(206, 17, 38))
    draw.rectangle([x, y + 26, x + w, y + 32], fill=(255, 255, 255))
    draw.rectangle([x, y + 32, x + w, y + 50], fill=(12, 35, 128))
    draw.rectangle([x, y + 50, x + w, y + 56], fill=(255, 255, 255))
    draw.rectangle([x, y + 56, x + w, y + 82], fill=(58, 119, 40))
    # ballot drum (cylinder) centre
    dx0, dy0, dx1, dy1 = x + 96, y + 96, x + 208, y + h - 8
    draw.rectangle([dx0, dy0, dx1, dy1], fill=(34, 90, 60))
    draw.ellipse([dx0, dy0 - 12, dx1, dy0 + 12], fill=(46, 125, 70))
    draw.ellipse([dx0 + 14, dy0 - 7, dx1 - 14, dy0 + 7], fill=(18, 52, 34))
    # slot
    draw.rectangle([x + 128, dy0 - 2, x + 176, dy0 + 4], fill=(10, 26, 18))
    # marbles dropping in
    draw.ellipse([x + 138, y + 66, x + 166, y + 94], fill=(206, 17, 38))
    draw.ellipse([x + 96, y + 78, x + 118, y + 100], fill=(12, 35, 128))
    draw.ellipse([x + 186, y + 74, x + 208, y + 96], fill=(58, 119, 40))
    # a hand-drawn tick on the drum
    draw.line([(x + 118, y + 122), (x + 138, y + 142), (x + 178, y + 106)],
              fill=(255, 255, 255), width=5)


def scene_tianwen(draw, x, y, w, h):
    """Tianwen-2 at Kamo'oalewa: black space, cratered rock, small probe."""
    draw.rectangle([x, y, x + w, y + h], fill=SPACE)
    # stars
    for sx, sy, sr in [(18, 18, 2), (64, 34, 1), (120, 14, 2), (180, 26, 1),
                       (250, 18, 2), (286, 44, 1), (30, 60, 1), (230, 58, 2),
                       (150, 24, 1), (90, 52, 1), (268, 84, 1), (46, 96, 1)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(255, 255, 255))
    # asteroid (large, lower right)
    ax, ay, ar = x + w - 78, y + h - 52, 62
    draw.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=ROCK)
    for (cx, cy, cr) in [(-24, -18, 12), (16, -28, 9), (28, 8, 14),
                         (-6, 22, 10), (-34, 10, 7)]:
        draw.ellipse([ax + cx - cr, ay + cy - cr, ax + cx + cr, ay + cy + cr],
                     fill=ROCK_DARK)
    # probe: gold body + two blue panels, above-left of the rock
    px, py = x + 66, y + 44
    draw.rectangle([px - 42, py - 6, px - 16, py + 6], fill=PANEL)
    draw.rectangle([px + 16, py - 6, px + 42, py + 6], fill=PANEL)
    draw.rectangle([px - 16, py - 12, px + 16, py + 12], fill=GOLD)
    draw.rectangle([px - 16, py - 12, px + 16, py - 8], fill=(240, 210, 110))
    # sampling arm reaching down to the rock
    draw.line([(px, py + 12), (ax - 26, ay - 40)], fill=GOLD, width=3)
    draw.ellipse([ax - 32, ay - 46, ax - 20, ay - 34], fill=FLASH_CORE)


def scene_bolton(draw, x, y, w, h):
    """A courthouse front and a gavel: Bolton jailed for six months."""
    draw.rectangle([x, y, x + w, y + h], fill=COURT)
    # pediment
    draw.polygon([(x + 12, y + 34), (x + w // 2, y + 8), (x + w - 12, y + 34)],
                 fill=(210, 204, 190))
    # columns
    for cx in (x + 30, x + w // 2 - 9, x + w - 48):
        draw.rectangle([cx, y + 36, cx + 18, y + 108], fill=COLUMN)
        draw.rectangle([cx - 3, y + 34, cx + 21, y + 40], fill=COLUMN)
        draw.rectangle([cx - 3, y + 104, cx + 21, y + 110], fill=COLUMN)
    # base steps
    draw.rectangle([x + 12, y + 110, x + w - 12, y + 118], fill=(190, 184, 170))
    draw.rectangle([x + 6, y + 118, x + w - 6, y + 126], fill=(170, 164, 150))
    # gavel resting on its block, lower right
    gx, gy = x + w - 62, y + h - 30
    draw.ellipse([gx - 26, gy - 6, gx + 26, gy + 6], fill=GAVEL)
    draw.line([(gx, gy - 26), (gx + 6, gy + 4)], fill=GAVEL, width=7)
    draw.rectangle([gx - 12, gy - 34, gx + 12, gy - 22], fill=GAVEL)
    draw.rectangle([gx - 12, gy - 18, gx + 12, gy - 14], fill=(90, 54, 24))


def scene_sarov(draw, x, y, w, h):
    """Sarov nuclear centre: plant building, warning triangle, blast."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 230, 228))
    # plant building
    draw.rectangle([x + 16, y + 64, x + w - 16, y + h - 14], fill=STEEL)
    draw.rectangle([x + 16, y + 64, x + w - 16, y + 74], fill=(90, 94, 98))
    # chimney
    draw.rectangle([x + w - 44, y + 26, x + w - 28, y + 64], fill=(100, 104, 108))
    # windows
    for wx in range(x + 28, x + w - 30, 30):
        draw.rectangle([wx, y + 84, wx + 14, y + 98], fill=(40, 44, 48))
    # smoke
    for (sx, sy, sr) in [(x + w - 36, y + 18, 10), (x + w - 30, y + 8, 13),
                         (x + w - 40, y + 2, 8)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(200, 204, 202))
    # blast flash over the roof, left
    cx, cy = x + 52, y + 42
    for (rx, ry) in [(0, -22), (15, -15), (22, 0), (15, 15), (0, 22),
                     (-15, 15), (-22, 0), (-15, -15)]:
        draw.line([(cx, cy), (cx + rx, cy + ry)], fill=FLASH, width=4)
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=FLASH_CORE)
    # warning triangle, lower right
    tx, ty = x + w - 46, y + h - 44
    draw.polygon([(tx, ty - 26), (tx + 26, ty + 12), (tx - 26, ty + 12)],
                 fill=(245, 196, 0), outline=INK, width=2)
    draw.text((tx - 3, ty - 16), "!", font=SANS_B(22), fill=INK)


# --- page assembly ---------------------------------------------------------


def kicker(draw, x, y, text, size=17):
    draw.text((x, y), text.upper(), font=SANS_B(size), fill=RED)
    return y + size + 8


def headline(draw, x, y, text, font, max_w, leading, max_lines=3):
    return text_block(draw, x, y, text, font, INK, max_w, leading, max_lines)


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    M = 36                      # side margin
    CW = W - 2 * M              # content width = 952

    # --- masthead ------------------------------------------------------
    centred(draw, W // 2, 22, "THE WORLD IN ONE PICTURE",
            SERIF_B(54), INK)
    centred(draw, W // 2, 88, "S A T U R D A Y  •  5  D E C E M B E R  2 0 2 6",
            SANS_B(24), RED)
    hrule(draw, M, W - M, 124, width=3)
    hrule(draw, M, W - M, 130, width=1)

    # --- lead story: Reko Diq siege ends -------------------------------
    ly = 142
    scene_reko(draw, M, ly, 500, 258)
    tx = M + 520
    tw = W - M - tx
    y = ly + 2
    y = kicker(draw, tx, y, "Pakistan — siege ends", 18)
    y = headline(draw, tx, y, "Siege ends at Reko Diq mine",
                 SERIF_B(33), tw, 38, max_lines=2)
    y += 6
    text_block(draw, tx, y,
               "Eight hostages are dead and all seven gunmen "
               "killed as the siege at the Reko Diq copper-gold "
               "mine ends. A thousand staff were evacuated "
               "from the Balochistan site.",
               SANS(18), SOFT_INK, tw, 24, max_lines=5)

    # --- row of three --------------------------------------------------
    ry = 418
    cols = [(M, 304), (M + 324, 304), (M + 648, 304)]
    stories3 = [
        ("Ukraine — war", "12 killed as Russia hits Kyiv and a dam",
         "Missiles and drones strike Kyiv and a Dnipro dam at Kharkiv.",
         scene_kyiv),
        ("Gambia — election", "Gambia votes, marbles in drums",
         "Marbles into drums pick a president; a woman runs "
         "for the first time.", scene_gambia),
        ("China — space", "China touches an asteroid",
         "Tianwen-2 samples Kamo'oalewa, an 18-metre rock. "
         "Samples return in 2027.", scene_tianwen),
    ]
    for (cx, cw), (kick, head, summ, scene) in zip(cols, stories3):
        scene(draw, cx, ry, cw, 140)
        y = ry + 150
        y = kicker(draw, cx, y, kick, 15)
        y = headline(draw, cx, y, head, SERIF_B(23), cw, 27, max_lines=2)
        y += 4
        text_block(draw, cx, y, summ, SANS(15), SOFT_INK, cw, 19, max_lines=2)

    # --- row of two ----------------------------------------------------
    ry2 = 690
    pairs = [
        (M, 464, "United States — courts", "Bolton gets six months",
         "Ex-Trump adviser jailed over classified documents.",
         scene_bolton),
        (M + 488, 464, "Russia — accident", "Blast kills five at nuclear centre",
         "Explosion at Russia's Sarov weapons research site; "
         "no radiation release reported.", scene_sarov),
    ]
    for (cx, cw, kick, head, summ, scene) in pairs:
        scene(draw, cx, ry2, 168, 152)
        tx2 = cx + 182
        tw2 = cx + cw - tx2
        y = ry2 + 2
        y = kicker(draw, tx2, y, kick, 15)
        y = headline(draw, tx2, y, head, SERIF_B(23), tw2, 27, max_lines=2)
        y += 4
        text_block(draw, tx2, y, summ, SANS(15), SOFT_INK, tw2, 20, max_lines=3)

    # --- briefs --------------------------------------------------------
    by = 862
    hrule(draw, M, W - M, by, width=2)
    draw.text((M, by + 10), "IN BRIEF", font=SANS_B(18), fill=INK)
    hrule(draw, M, W - M, by + 38, width=1)
    briefs = [
        ("MI6 warns:", "chief calls for an AI crisis hotline with China, "
         "warning of AI dangers and Russian activity."),
        ("US jobs:", "employers shed 6,000 jobs in November; "
         "unemployment falls to 4.0%."),
        ("White House:", "Trump names UN envoy Mike Waltz as press "
         "secretary from 1 January."),
        ("Red Sea:", "Saudi Arabia steps up its response after a Houthi "
         "missile hits a port pier."),
    ]
    bx0, by0 = M, by + 48
    bw, bh = 466, 52
    for i, (lead, rest) in enumerate(briefs):
        cx = bx0 + (i % 2) * (bw + 20)
        cy = by0 + (i // 2) * bh
        draw.text((cx, cy), "▪ ", font=SANS_B(14), fill=RED)
        text_block(draw, cx + 16, cy, lead + " " + rest, SANS(14),
                   SOFT_INK, bw - 16, 18, max_lines=2)

    # --- footer rule ---------------------------------------------------
    hrule(draw, M, W - M, H - 14, width=1)

    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
