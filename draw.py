#!/usr/bin/env python3
"""Render the 29 November 2026 world-news image (1024x576, BREAKING NEWS style).

Deterministic, procedural drawing only: no external images, no network.
Writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 576
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, start, min_size, max_w):
    """Largest bold size from start down to min_size that fits max_w."""
    size = start
    while size > min_size and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(draw, box, top, bottom):
    """Vertical gradient fill inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def main():
    img = Image.new("RGB", (W, H), (18, 8, 10))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- background: deep red broadcast gradient ----
    vgrad(d, (0, 0, W, H), (122, 12, 16), (58, 4, 8))
    # faint diagonal sheen
    d.polygon([(0, 0), (560, 0), (180, H), (0, H)], fill=(255, 255, 255, 8))

    # ---- header bar ----
    d.rectangle([0, 0, W, 58], fill=(12, 5, 6))
    d.rectangle([0, 58, W, 62], fill=(214, 32, 32))
    # BREAKING NEWS badge
    d.rectangle([16, 10, 268, 48], fill=(214, 32, 32))
    d.text((28, 15), "BREAKING NEWS", font=font(BOLD, 26), fill=(255, 255, 255))
    # LIVE dot
    d.ellipse([288, 22, 302, 36], fill=(255, 60, 60))
    d.text((310, 16), "LIVE", font=font(BOLD, 24), fill=(255, 255, 255))
    # masthead + date, right aligned
    d.text((W - 16, 8), "THE WORLD TODAY", font=font(BOLD, 22),
           fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 32), "SUNDAY, 29 NOVEMBER 2026", font=font(BOLD, 16),
           fill=(255, 196, 120), anchor="ra")

    # ---- hero image: Spain election scene ----
    hx0, hy0, hx1, hy1 = 16, 74, 606, 330
    d.rectangle([hx0, hy0, hx1, hy1], outline=(255, 255, 255), width=2)
    vgrad(d, (hx0, hy0, hx1, hy1), (232, 96, 20), (126, 18, 20))
    # rising sun disc behind the ballot box
    d.ellipse([455, 90, 585, 220], fill=(255, 214, 130))
    # Spanish flag bands across the top of the hero
    d.rectangle([hx0, hy0, hx1, hy0 + 30], fill=(198, 12, 48))
    d.rectangle([hx0, hy0 + 30, hx1, hy0 + 72], fill=(252, 209, 22))
    d.rectangle([hx0, hy0 + 72, hx1, hy0 + 102], fill=(198, 12, 48))
    # ballot box
    bx, by = 300, 190  # box top-left
    d.rectangle([bx, by, bx + 210, by + 118], fill=(245, 240, 228))
    d.rectangle([bx, by, bx + 210, by + 118], outline=(90, 20, 20), width=3)
    d.rectangle([bx - 12, by - 18, bx + 222, by + 8], fill=(214, 32, 32))
    d.rectangle([bx + 55, by - 12, bx + 155, by - 2], fill=(60, 10, 10))
    # ballot paper going into the slot
    d.polygon([(bx + 78, by - 88), (bx + 132, by - 88), (bx + 132, by - 6),
               (bx + 78, by - 6)], fill=(255, 255, 255))
    d.polygon([(bx + 78, by - 88), (bx + 132, by - 88), (bx + 132, by - 6),
               (bx + 78, by - 6)], outline=(120, 120, 120))
    d.line([(bx + 88, by - 72), (bx + 122, by - 72)], fill=(150, 150, 150), width=2)
    d.line([(bx + 88, by - 58), (bx + 122, by - 58)], fill=(150, 150, 150), width=2)
    # red tick on the ballot
    d.line([(bx + 92, by - 40), (bx + 102, by - 28), (bx + 122, by - 52)],
           fill=(214, 32, 32), width=6)
    # big tick on the box front
    d.line([(bx + 70, by + 62), (bx + 96, by + 90), (bx + 148, by + 30)],
           fill=(214, 32, 32), width=9)
    # crowd silhouettes along the hero bottom
    for cx, ch in [(40, 46), (110, 60), (180, 50), (540, 52), (585, 40)]:
        d.ellipse([cx, hy1 - ch - 22, cx + 30, hy1 - ch + 8], fill=(30, 8, 10))
        d.pieslice([cx - 6, hy1 - ch + 4, cx + 36, hy1 + 26], 180, 360,
                   fill=(30, 8, 10))
    # location tag
    d.rectangle([hx0, hy1 - 30, hx0 + 150, hy1], fill=(12, 5, 6))
    d.text((hx0 + 10, hy1 - 25), "MADRID, SPAIN", font=font(BOLD, 15),
           fill=(255, 255, 255))

    # ---- lead headline under the hero ----
    hy = 344
    d.text((16, hy), "SPAIN VOTES IN", font=font(BOLD, 46), fill=(255, 255, 255))
    d.text((16, hy + 50), "SNAP ELECTION", font=font(BOLD, 46), fill=(255, 255, 255))
    d.text((16, hy + 104),
           "Millions vote Sunday — far-right Vox in sight",
           font=font(REG, 20), fill=(255, 214, 170))
    d.text((16, hy + 130),
           "of power as immigration dominates the race.",
           font=font(REG, 20), fill=(255, 214, 170))

    # ---- right column: 5 secondary stories ----
    stories = [
        ("quake", "KAMCHATKA M6.7 QUAKE",
         "Strikes 01:15 local, 62 km from Yelizovo; deep, no tsunami threat."),
        ("parade", "MACY'S 100TH PARADE MARCHES",
         "Centennial parade finally marches in New York after historic postponement."),
        ("kenya", "KENYA CULT LEADER CONVICTED",
         "Shakahola leader convicted over deaths of 100+ followers."),
        ("bus", "HONDURAS BUS CRASH",
         "At least 9 dead as bus collides and falls into a ravine."),
        ("myanmar", "MYANMAR STRIKES WEDDING",
         "Dozens killed as army strikes hit a wedding venue and a school."),
    ]
    rx0, ry0 = 624, 74
    row_h = 84
    for i, (kind, label, detail) in enumerate(stories):
        y = ry0 + i * row_h
        # icon tile
        ix, iy = rx0, y
        d.rectangle([ix, iy, ix + 70, iy + 70], fill=(24, 10, 12))
        d.rectangle([ix, iy, ix + 70, iy + 70], outline=(255, 255, 255), width=1)
        draw_icon(d, kind, ix, iy)
        # label + detail (label auto-shrinks so it never clips at the edge)
        tx = rx0 + 82
        tw = 1008 - tx
        lfnt = fit_font(d, label, BOLD, 19, 16, tw)
        d.text((tx, y + 2), label, font=lfnt, fill=(255, 255, 255))
        lines = wrap(d, detail, font(REG, 15), tw)
        for j, ln in enumerate(lines[:2]):
            d.text((tx, y + 28 + j * 20), ln, font=font(REG, 15),
                   fill=(232, 222, 222))
        if i < len(stories) - 1:
            d.line([(rx0, y + row_h - 6), (1008, y + row_h - 6)],
                   fill=(255, 255, 255, 40), width=1)

    # ---- ticker strip ----
    ty0, ty1 = 508, 576
    d.rectangle([0, ty0, W, ty1], fill=(12, 5, 6))
    d.rectangle([0, ty0, W, ty0 + 3], fill=(214, 32, 32))
    d.rectangle([0, ty0 + 3, 96, ty1], fill=(214, 32, 32))
    d.text((48, ty0 + 14), "LATEST", font=font(BOLD, 18),
           fill=(255, 255, 255), anchor="mm")
    ticker = ("Taiwan final results: KMT 11, DPP 10, nuclear referendum passes "
              "7.4M yes  |  Russia launches 162 drones at Ukraine overnight  |  "
              "France falls into recession  |  OpenAI sues Apple  |  "
              "Amazon workers strike worldwide  |  Peru military helicopter "
              "crash kills 8")
    tlines = wrap(d, ticker, font(REG, 15), W - 112)
    for j, ln in enumerate(tlines[:2]):
        d.text((110, ty0 + 8 + j * 26), ln, font=font(REG, 15),
               fill=(255, 255, 255))

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


def draw_icon(d, kind, ix, iy):
    """Procedural 70x70 icon for a story kind."""
    cx, cy = ix + 35, iy + 35
    if kind == "quake":
        d.rectangle([ix + 10, iy + 44, ix + 60, iy + 60], fill=(120, 90, 60))
        d.line([(ix + 14, iy + 44), (ix + 24, iy + 52), (ix + 34, iy + 46),
                (ix + 44, iy + 54), (ix + 56, iy + 48)], fill=(40, 25, 15), width=3)
        d.line([(ix + 8, iy + 22), (ix + 20, iy + 30), (ix + 30, iy + 18),
                (ix + 42, iy + 34), (ix + 52, iy + 22), (ix + 62, iy + 30)],
               fill=(255, 90, 60), width=3)
    elif kind == "parade":
        d.ellipse([ix + 16, iy + 8, ix + 54, iy + 40], fill=(255, 176, 32))
        d.polygon([(cx, iy + 40), (cx - 8, iy + 52), (cx + 8, iy + 52)],
                  fill=(255, 176, 32))
        d.line([(cx, iy + 52), (cx, iy + 62)], fill=(255, 255, 255), width=2)
        for px, py, c in [(14, 14, (255, 80, 80)), (58, 12, (90, 200, 255)),
                          (12, 52, (120, 220, 120)), (60, 54, (255, 220, 90))]:
            d.ellipse([ix + px, iy + py, ix + px + 6, iy + py + 6], fill=c)
    elif kind == "kenya":
        # gavel
        d.line([(ix + 20, iy + 50), (ix + 50, iy + 20)], fill=(200, 160, 110), width=7)
        d.rectangle([ix + 40, iy + 10, ix + 60, iy + 24], fill=(160, 110, 60))
        d.rectangle([ix + 14, iy + 54, ix + 56, iy + 60], fill=(160, 110, 60))
        d.rectangle([ix + 26, iy + 48, ix + 44, iy + 54], fill=(120, 80, 40))
    elif kind == "bus":
        d.polygon([(ix + 12, iy + 22), (ix + 58, iy + 30), (ix + 58, iy + 48),
                   (ix + 12, iy + 48)], fill=(255, 200, 40))
        d.rectangle([ix + 16, iy + 28, ix + 30, iy + 38], fill=(140, 220, 255))
        d.ellipse([ix + 20, iy + 46, ix + 30, iy + 56], fill=(20, 20, 20))
        d.ellipse([ix + 44, iy + 46, ix + 54, iy + 56], fill=(20, 20, 20))
        d.line([(ix + 52, iy + 12), (ix + 60, iy + 26)], fill=(255, 60, 60), width=3)
        d.line([(ix + 60, iy + 12), (ix + 52, iy + 26)], fill=(255, 60, 60), width=3)
    elif kind == "myanmar":
        for k in range(8):
            import math
            a = k * math.pi / 4
            x2 = cx + int(26 * math.cos(a))
            y2 = cy + int(26 * math.sin(a))
            d.line([(cx, cy), (x2, y2)], fill=(255, 140, 40), width=5)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 220, 90))
        d.ellipse([ix + 12, iy + 52, ix + 24, iy + 62], fill=(180, 180, 180))
        d.ellipse([ix + 46, iy + 54, ix + 56, iy + 62], fill=(150, 150, 150))


if __name__ == "__main__":
    main()
