#!/usr/bin/env python3
"""Draw the news-image-20261204 front page (1024x1024) with Pillow.

Layout: masthead, one lead story with a drawn skyline scene, five
supporting panels with small drawn scenes, and a bottom ticker.
All text is wrapped to fit its box; nothing overlaps.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (24, 62, 110)
GREY = (96, 94, 88)
RULE = (60, 58, 52)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to pixel width using the given font."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, spacing=4):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 17)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 24


def headline(draw, x, y, text, size, width, fill=INK):
    f = font(SERIF_B, size)
    return draw_wrapped(draw, x, y, text, f, width, fill=fill, spacing=2)


def body(draw, x, y, text, size, width, spacing=3):
    f = font(SANS, size)
    return draw_wrapped(draw, x, y, text, f, width, fill=INK, spacing=spacing)


def panel_frame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=RULE, width=2)


def scene_kyiv(draw, x, y, w, h):
    """City skyline at dusk with a smoke plume over one tower."""
    sky = (46, 64, 96)
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    draw.ellipse([x + w - 90, y + 14, x + w - 34, y + 70], fill=(232, 214, 150))
    # buildings
    heights = [0.55, 0.72, 0.45, 0.82, 0.62, 0.70, 0.5]
    bw = w // len(heights)
    for i, frac in enumerate(heights):
        bx = x + i * bw
        bh = int(h * frac)
        draw.rectangle([bx + 3, y + h - bh, bx + bw - 3, y + h], fill=(22, 28, 42))
        for wy in range(y + h - bh + 12, y + h - 8, 22):
            for wx in (bx + 10, bx + bw - 22):
                draw.rectangle([wx, wy, wx + 8, wy + 10], fill=(240, 200, 90))
    # smoke plume from the tallest tower, kept inside the scene
    sx = x + 3 * bw + bw // 2
    top = y + h - int(h * 0.82)
    for i, r in enumerate((10, 13, 16)):
        cy = top - 6 - i * 16
        if cy - r < y + 4:
            break
        draw.ellipse([sx - r, cy - r // 2, sx + r, cy + r // 2],
                     fill=(150, 148, 142))
    draw.rectangle([x, y + h - 6, x + w, y + h], fill=(12, 14, 20))


def scene_summit(draw, x, y, w, h):
    """Two flags on poles before a red-walled hall."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 52, 44))
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(120, 26, 24))
    # hall roofline
    draw.polygon([(x, y + 66), (x + w // 2, y + 18), (x + w, y + 66)],
                 fill=(240, 196, 90))
    draw.rectangle([x + 8, y + 66, x + w - 8, y + h - 46], fill=(232, 222, 200))
    for i in range(5):
        cx = x + 24 + i * (w - 48) // 4
        draw.rectangle([cx, y + 84, cx + 14, y + h - 60], fill=(120, 26, 24))
    # flags
    for fx, col in ((x + 14, (205, 32, 32)), (x + w - 66, (20, 60, 160))):
        draw.line([fx + 22, y + 8, fx + 22, y + 64], fill=(40, 40, 40), width=3)
        draw.polygon([(fx + 22, y + 8), (fx + 58, y + 18), (fx + 22, y + 30)],
                     fill=col)


def scene_elnino(draw, x, y, w, h):
    """Blazing sun over cracked earth and waves."""
    draw.rectangle([x, y, x + w, y + h], fill=(244, 196, 96))
    cx, cy = x + w // 2, y + h // 2 - 18
    draw.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=(224, 110, 30))
    draw.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=(240, 160, 60))
    # cracked earth
    draw.rectangle([x, y + h - 52, x + w, y + h], fill=(146, 96, 54))
    for i, (dx, dy) in enumerate(((24, 8), (96, 18))):
        draw.line([x + dx, y + h - 52, x + dx + 16, y + h - 20],
                  fill=(90, 56, 28), width=3)
    # waves at the bottom edge
    for i in range(2):
        wx = x + 12 + i * 70
        draw.arc([wx, y + h - 30, wx + 56, y + h + 6], 180, 360,
                 fill=(24, 90, 140), width=4)


def scene_spain(draw, x, y, w, h):
    """Ballot box with a rising red-and-yellow bar chart."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    # ballot box
    draw.rectangle([x + 30, y + h - 78, x + w - 30, y + h - 20],
                   fill=(178, 34, 34))
    draw.rectangle([x + 30, y + h - 92, x + w - 30, y + h - 78],
                   fill=(120, 20, 20))
    draw.rectangle([x + w // 2 - 22, y + h - 100, x + w // 2 + 22, y + h - 90],
                   fill=(18, 18, 18))
    # bars: PP red, PSOE grey, Vox green
    bars = [(0.55, (178, 34, 34)), (0.42, (90, 90, 96)), (0.30, (34, 120, 60))]
    for i, (frac, col) in enumerate(bars):
        bx = x + 16 + i * 48
        bh = int((h - 130) * frac)
        draw.rectangle([bx, y + h - 130 - bh + 40, bx + 34,
                        y + h - 90], fill=col)


def scene_hormuz(draw, x, y, w, h):
    """Tanker on a strait with a mine bobbing nearby."""
    draw.rectangle([x, y, x + w, y + h], fill=(150, 196, 224))
    draw.rectangle([x, y + h - 64, x + w, y + h], fill=(24, 90, 140))
    for i in range(2):
        wx = x + 14 + i * 70
        draw.arc([wx, y + h - 78, wx + 56, y + h - 46], 180, 360,
                 fill=(255, 255, 255), width=3)
    # tanker hull
    draw.rectangle([x + 26, y + h - 108, x + w - 26, y + h - 64],
                   fill=(120, 30, 30))
    draw.rectangle([x + w - 110, y + h - 150, x + w - 40, y + h - 108],
                   fill=(232, 226, 208))
    draw.rectangle([x + w - 96, y + h - 176, x + w - 54, y + h - 150],
                   fill=(178, 34, 34))
    # mine
    mx, my = x + 52, y + h - 96
    draw.ellipse([mx - 14, my - 14, mx + 14, my + 14], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        import math
        dx = math.cos(math.radians(ang)) * 18
        dy = math.sin(math.radians(ang)) * 18
        draw.line([mx + dx * 0.7, my + dy * 0.7, mx + dx, my + dy],
                  fill=(30, 30, 30), width=3)


def scene_westbank(draw, x, y, w, h):
    """Hillside with a small outpost and a bulldozer silhouette."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 196, 158))
    draw.polygon([(x, y + h), (x, y + 90), (x + w, y + 130), (x + w, y + h)],
                 fill=(150, 128, 84))
    draw.polygon([(x, y + h), (x, y + 150), (x + w // 2, y + 120),
                  (x + w, y + 170), (x + w, y + h)], fill=(120, 100, 62))
    # outpost huts
    for hx in (x + 12, x + 72):
        draw.rectangle([hx, y + 96, hx + 44, y + 128], fill=(240, 232, 210))
        draw.polygon([(hx - 4, y + 96), (hx + 22, y + 76), (hx + 48, y + 96)],
                     fill=(178, 34, 34))
    # bulldozer
    bx, by = x + w - 110, y + h - 62
    draw.rectangle([bx, by, bx + 66, by + 26], fill=(240, 180, 40))
    draw.rectangle([bx + 10, by - 18, bx + 40, by], fill=(240, 180, 40))
    draw.rectangle([bx + 66, by - 6, bx + 84, by + 26], fill=(200, 140, 20))
    for wx in (bx + 12, bx + 38):
        draw.ellipse([wx, by + 26, wx + 18, by + 44], fill=(30, 30, 30))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=(18, 18, 18))
    d.text((512, 10), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
           fill=(247, 243, 232), anchor="ma")
    d.text((512, 76), "FRIDAY, 4 DECEMBER 2026  •  THE DAY'S WORLD NEWS IN ONE PAGE",
           font=font(SANS_B, 21), fill=(232, 200, 110), anchor="ma")
    d.line([24, 128, W - 24, 128], fill=RULE, width=2)

    # ---- Lead story: Kyiv ----
    lx, ly, lw = 24, 142, 976
    lead_h = 280
    panel_frame(d, lx, ly, lw, lead_h)
    scene_kyiv(d, lx + 2, ly + 2, 420, lead_h - 4)
    tx = lx + 444
    y = ly + 16
    y = kicker(d, tx, y, "Lead story — Ukraine")
    y = headline(d, tx, y + 2, "KYIV MOURNS AS STRIKES HIT SHOPPING CENTRE",
                 40, lw - 466)
    body(d, tx, y + 8,
         "Russian missiles hit a shopping centre in Kyiv's Obolon "
         "district, killing four people, as the capital declared "
         "Friday a day of mourning. Thirteen have died in Kyiv in "
         "two days.", 20, lw - 466)

    # ---- Supporting panels: 2 columns x 2 rows, then a wide one ----
    gx, gy = 24, 434
    cw, ch, gap = 482, 200, 12
    panels = [
        ("Asia — China", "KIM AND XI REAFFIRM TIES",
         "Kim Jong Un's first formal state visit to China reaches its "
         "third day, with the Beijing summit reaffirming the partnership.",
         scene_summit),
        ("Climate — WMO", "STRONGEST EL NIÑO ON RECORD",
         "The UN weather agency says the strongest El Niño since 1950 "
         "will persist through March, driving record heat and floods.",
         scene_elnino),
        ("Europe — Spain", "SPAIN SWINGS RIGHT",
         "The conservative People's Party and far-right Vox won a "
         "governing majority in the snap election. Pedro Sánchez "
         "resigned as Socialist leader.", scene_spain),
        ("Middle East — Hormuz", "TANKERS HIT BY MINES IN HORMUZ",
         "A fourth tanker was reported hit by a mine in the Strait of "
         "Hormuz. The US Navy disabled a ship trying to run its "
         "blockade of Iran.", scene_hormuz),
    ]
    for i, (kick, head, txt, scene) in enumerate(panels):
        px = gx + (i % 2) * (cw + gap)
        py = gy + (i // 2) * (ch + gap)
        panel_frame(d, px, py, cw, ch)
        scene(d, px + 2, py + 2, 168, ch - 4)
        tx2 = px + 184
        y = py + 12
        y = kicker(d, tx2, y, kick)
        y = headline(d, tx2, y + 2, head, 22, cw - 200)
        body(d, tx2, y + 6, txt, 16, cw - 200)

    # ---- Wide bottom panel: West Bank ----
    wx, wy, ww, wh = 24, 858, 976, 126
    panel_frame(d, wx, wy, ww, wh)
    scene_westbank(d, wx + 2, wy + 2, 150, wh - 4)
    tx3 = wx + 166
    y = wy + 8
    y = kicker(d, tx3, y, "Middle East — West Bank")
    y = headline(d, tx3, y + 2,
                 "ISRAEL DEMOLISHES SIX SETTLER OUTPOSTS IN RARE CRACKDOWN",
                 20, ww - 182)
    body(d, tx3, y + 4,
         "Israeli troops demolished six settler outposts in the occupied "
         "West Bank, a rare large-scale move against settler violence.",
         15, ww - 182)

    # ---- Ticker ----
    ty = 1024 - 40
    d.rectangle([0, ty, W, H], fill=(18, 18, 18))
    d.text((24, ty + 10),
           "US PAYROLLS AWAITED  •  GOLD STEADY  •  EUROZONE INFLATION 3.7%  •  "
           "NASA'S TERRA ENDS 27 YEARS",
           font=font(SANS_B, 13), fill=(232, 200, 110))

    return img


if __name__ == "__main__":
    image = build()
    image.save("entry.png", optimize=True)
    print("saved entry.png", image.size)
