#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

Fresh renderer written for news-image-20261129. Six stories, each verified
against at least two independent sources on 29 November 2026. Output is a
1024x1024 JPEG (kept under the 1 MiB gate) saved as entry.png.
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 233)
NAVY = (20, 33, 61)
RED = (193, 39, 45)
GOLD = (232, 180, 74)
INK = (24, 24, 24)
GREY = (110, 110, 108)
CARD = (255, 255, 255)
BORDER = (200, 196, 186)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 30, 40))
    d.rectangle([x, y + h * 0.36, x + w, y + h * 0.64], fill=(245, 200, 40))
    # ballot box
    bx, by, bw, bh = x + w // 2 - 62, y + h - 72, 124, 60
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=6, fill=(255, 255, 255),
                        outline=(20, 33, 61), width=3)
    d.rectangle([bx + 38, by + 12, bx + 86, by + 20], fill=(20, 33, 61))
    # paper slip going in
    d.polygon([(bx + 48, by - 26), (bx + 78, by - 26), (bx + 78, by + 14),
               (bx + 48, by + 14)], fill=(255, 255, 255),
              outline=(20, 33, 61))
    d.line([(bx + 56, by - 14), (bx + 62, by - 6), (bx + 72, by - 20)],
           fill=(34, 139, 34), width=4)
    d.text((x + 12, y + 8), "VOTE", font=font(SANS_B, 22), fill=(255, 255, 255))


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 64))
    d.polygon([(x, y + h), (x + w * 0.30, y + 18), (x + w * 0.55, y + h),
               ], fill=(24, 28, 44))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + 8), (x + w, y + h)],
              fill=(52, 58, 86))
    # glowing crater
    d.ellipse([x + w * 0.66, y + 2, x + w * 0.78, y + 22], fill=(255, 120, 40))
    # seismic zigzag
    pts = []
    for i in range(13):
        px = x + 14 + i * (w - 28) // 12
        py = y + h - 34 + (14 if i % 2 == 0 else -14)
        pts.append((px, py))
    d.line(pts, fill=(255, 200, 80), width=4)
    d.rounded_rectangle([x + w - 108, y + 8, x + w - 12, y + 40], radius=8,
                        fill=(255, 255, 255))
    d.text((x + w - 98, y + 12), "M 6.7", font=font(SANS_B, 22), fill=(193, 39, 45))


def scene_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 245))
    # two flags
    for i, fx in enumerate((x + 56, x + w - 156)):
        d.rectangle([fx, y + 22, fx + 100, y + 62], fill=(255, 255, 255),
                    outline=(0, 56, 184), width=2)
        d.rectangle([fx, y + 22, fx + 100, y + 32], fill=(0, 56, 184))
        d.rectangle([fx, y + 52, fx + 100, y + 62], fill=(0, 56, 184))
        d.line([(fx + 50, y + 34), (fx + 50, y + 50)], fill=(0, 56, 184), width=3)
    # columns of a parliament building
    base = y + h - 10
    d.rectangle([x + 90, base - 8, x + w - 90, base], fill=(120, 130, 150))
    for i in range(4):
        cx = x + 130 + i * 74
        d.rectangle([cx, y + h * 0.62, cx + 18, base - 8], fill=(240, 240, 236))
    d.polygon([(x + 100, y + h * 0.62), (x + w - 100, y + h * 0.62),
               (x + w // 2, y + h * 0.42)], fill=(160, 168, 186))


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 125, 70))
    d.rectangle([x + 30, y + 14, x + w - 30, y + h - 14], outline=(255, 255, 255),
                width=3)
    d.line([(x + w // 2, y + 14), (x + w // 2, y + h - 14)], fill=(255, 255, 255),
           width=3)
    # net
    d.line([(x + 30, y + h // 2), (x + w - 30, y + h // 2)], fill=(230, 230, 230),
           width=5)
    # tennis ball
    cx, cy, r = x + w - 92, y + 34, 22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(204, 255, 0),
              outline=(120, 160, 0), width=2)
    d.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340, fill=(255, 255, 255),
          width=3)
    # trophy
    tx, ty = x + 52, y + h - 52
    d.polygon([(tx, ty), (tx + 34, ty), (tx + 29, ty - 30), (tx + 5, ty - 30)],
              fill=(232, 180, 74))
    d.arc([tx - 8, ty - 30, tx + 10, ty - 10], start=90, end=270,
          fill=(232, 180, 74), width=4)
    d.arc([tx + 24, ty - 30, tx + 42, ty - 10], start=270, end=90,
          fill=(232, 180, 74), width=4)
    d.rectangle([tx + 12, ty, tx + 22, ty + 8], fill=(200, 150, 50))


def scene_opec(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 66, 76))
    # oil derrick silhouette
    dx, dy = x + 52, y + h - 14
    d.line([(dx, dy), (dx + 34, y + 16), (dx + 68, dy)], fill=(210, 220, 225),
           width=5)
    d.line([(dx + 10, dy - 26), (dx + 58, dy - 26)], fill=(210, 220, 225), width=4)
    d.line([(dx + 18, dy - 52), (dx + 50, dy - 52)], fill=(210, 220, 225), width=4)
    # barrel
    d.rounded_rectangle([x + w - 118, y + h - 52, x + w - 62, y + h - 12], radius=6,
                        fill=(232, 180, 74))
    d.line([(x + w - 118, y + h - 38), (x + w - 62, y + h - 38)],
           fill=(180, 130, 40), width=3)
    # rising chart line
    pts = [(x + 150, y + h - 30), (x + 220, y + h - 52), (x + 280, y + h - 44),
           (x + 340, y + h - 70), (x + 400, y + h - 58)]
    d.line(pts, fill=(120, 220, 140), width=5)
    d.polygon([(x + 400, y + h - 58), (x + 388, y + h - 58), (x + 400, y + h - 74)],
              fill=(120, 220, 140))


def scene_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 122, 62))
    d.ellipse([x + w // 2 - 150, y + h - 46, x + w // 2 + 150, y + h - 6],
              fill=(80, 150, 84))
    # stumps
    sx, sy = x + w // 2 - 24, y + h - 62
    for i in range(3):
        d.rectangle([sx + i * 16, sy, sx + i * 16 + 10, sy + 44],
                    fill=(245, 220, 120), outline=(180, 150, 60), width=1)
    d.rectangle([sx - 2, sy - 6, sx + 52, sy], fill=(245, 220, 120))
    # bat leaning
    d.line([(x + 96, y + h - 18), (x + 150, y + 26)], fill=(222, 184, 135), width=12)
    d.line([(x + 150, y + 26), (x + 162, y + 12)], fill=(120, 72, 20), width=8)
    # red ball
    d.ellipse([x + w - 84, y + 22, x + w - 52, y + 54], fill=(193, 39, 45),
              outline=(255, 255, 255), width=2)


STORIES = [
    dict(kicker="SPAIN  ·  ELECTION", color=(170, 30, 40),
         headline="Spain votes in snap election",
         summary="38.7m voters elect a new Congress; the PP leads the polls, and Vox could join a government for the first time since 1975.",
         source="Al Jazeera · WION", scene=scene_spain),
    dict(kicker="RUSSIA  ·  EARTHQUAKE", color=(193, 39, 45),
         headline="M6.7 quake shakes Kamchatka",
         summary="The deep tremor struck at 01:15 local time near Yelizovo; no damage or casualties were reported.",
         source="USGS · EMSC · Xinhua", scene=scene_quake),
    dict(kicker="ISRAEL  ·  POLITICS", color=(0, 56, 184),
         headline="Netanyahu, Eisenkot open unity talks",
         summary="The rivals meet on Sunday after the PM offered his rival the first turn in a rotating government.",
         source="Reuters · The Hindu", scene=scene_israel),
    dict(kicker="TENNIS  ·  DAVIS CUP", color=(46, 125, 70),
         headline="Spain v Italy in Davis Cup final",
         summary="Alcaraz leads Spain into today's final in Bologna against the holders; Italy chase a fourth straight title.",
         source="Reuters · CNA", scene=scene_tennis),
    dict(kicker="ENERGY  ·  OPEC+", color=(16, 66, 76),
         headline="OPEC+ meets to set 2027 output",
         summary="Ministers gather online as a 2027 surplus looms; targets are expected to stay flat into the first quarter.",
         source="Reuters · AsiaToday", scene=scene_opec),
    dict(kicker="CRICKET  ·  NEW ZEALAND", color=(58, 122, 62),
         headline="Jurel saves India the follow-on",
         summary="India reach 246 on day three of the second Test in Christchurch after the wicketkeeper's fighting fifty.",
         source="NDTV · Moneycontrol", scene=scene_cricket),
]


def draw_tile(d, s, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD,
                        outline=BORDER, width=2)
    # scene panel (clipped look: plain rectangle inset)
    sx, sy, sw, sh = x + 2, y + 2, w - 4, 100
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(230, 230, 228))
    s["scene"](d, sx, sy, sw, sh)
    tx = x + 16
    tw = w - 32
    d.text((tx, y + 108), s["kicker"], font=font(SANS_B, 15), fill=s["color"])
    head_f = font(SANS_B, 26)
    hl = wrap(d, s["headline"], head_f, tw)[:2]
    hy = y + 128
    for line in hl:
        d.text((tx, hy), line, font=head_f, fill=INK)
        hy += 30
    sum_f = font(SANS, 17)
    sl = wrap(d, s["summary"], sum_f, tw)[:3]
    sy2 = hy + 6
    for line in sl:
        d.text((tx, sy2), line, font=sum_f, fill=(60, 60, 58))
        sy2 += 20
    d.text((tx, y + h - 16), "Sources: " + s["source"], font=font(SANS, 13),
           fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((24, 14), "THE WORLD TODAY", font=font(SERIF_B, 56), fill=(255, 255, 255))
    d.text((24, 84), "SUNDAY, 29 NOVEMBER 2026", font=font(SANS_B, 24), fill=GOLD)
    label = "SIX STORIES · ONE DAY"
    d.text((W - 24 - d.textlength(label, font=font(SANS_B, 20)), 30),
           label, font=font(SANS_B, 20), fill=(255, 255, 255))
    label2 = "FRONT PAGE"
    d.text((W - 24 - d.textlength(label2, font=font(SANS, 18)), 62),
           label2, font=font(SANS, 18), fill=(180, 190, 210))
    d.rectangle([0, 118, W, 122], fill=RED)
    # grid: 2 cols x 3 rows
    margin, gutter = 24, 16
    tile_w = (W - 2 * margin - gutter) // 2
    grid_top, grid_bottom = 134, 990
    tile_h = (grid_bottom - grid_top - 2 * gutter) // 3
    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (tile_w + gutter)
        y = grid_top + row * (tile_h + gutter)
        draw_tile(d, s, x, y, tile_w, tile_h)
    # footer
    foot = "All six stories happened or were first reported on Sunday 29 November 2026."
    d.text(((W - d.textlength(foot, font=font(SANS, 14))) // 2, 996),
           foot, font=font(SANS, 14), fill=GREY)
    img.save(OUT, format="JPEG", quality=88, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
