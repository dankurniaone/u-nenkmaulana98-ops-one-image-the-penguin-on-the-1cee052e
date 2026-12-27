"""Draws the penguin night shift, program-drawn with Pillow.

One gag: the penguin is too big for the tiny lighthouse lamp room.
Its glowing belly presses the glass and does the lamp's job, beaming
warm light to one sleepy boat. Disclosed program-drawn scene.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
SS = 2  # supersample, downscale at the end for clean edges


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def main():
    w, h = W * SS, H * SS
    img = Image.new("RGB", (w, h), (10, 18, 48))
    d = ImageDraw.Draw(img, "RGBA")
    # night sky gradient
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=lerp((8, 14, 44), (28, 52, 96), t))
    random.seed(7)
    for _ in range(220):
        x, y = random.uniform(0, w), random.uniform(0, h * 0.62)
        r = random.uniform(1.5, 4.5) * SS
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 246, 214, random.randint(90, 230)))
    # moon, top left, small
    mx, my, mr = 150 * SS, 130 * SS, 52 * SS
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(246, 232, 190))
    d.ellipse([mx - mr + 34 * SS, my - mr - 12 * SS, mx + mr + 34 * SS, my + mr - 12 * SS],
              fill=(13, 24, 58))
    # sea
    sea_y = 800 * SS
    for y in range(sea_y, h):
        t = (y - sea_y) / (h - sea_y)
        d.line([(0, y), (w, y)], fill=lerp((16, 44, 84), (8, 24, 54), t))
    for i in range(46):
        x = random.uniform(0, w)
        y = random.uniform(sea_y + 14 * SS, h - 12 * SS)
        ln = random.uniform(18, 64) * SS
        d.line([(x, y), (x + ln, y)], fill=(140, 190, 230, random.randint(50, 130)),
               width=max(2, 3 * SS))
    # rock
    d.polygon([(300 * SS, 860 * SS), (430 * SS, 790 * SS), (620 * SS, 790 * SS),
               (740 * SS, 860 * SS), (700 * SS, 920 * SS), (340 * SS, 920 * SS)],
              fill=(38, 44, 66))
    # tiny lighthouse tower, red and white bands, tapered
    tx0, tx1, ty0, ty1 = 438 * SS, 598 * SS, 520 * SS, 815 * SS
    bands = [(214, 64, 58), (244, 238, 226), (214, 64, 58), (244, 238, 226)]
    for i, col in enumerate(bands):
        ya = ty0 + (ty1 - ty0) * i / 4
        yb = ty0 + (ty1 - ty0) * (i + 1) / 4
        inset_a = (ya - ty0) / (ty1 - ty0) * -26 * SS
        inset_b = (yb - ty0) / (ty1 - ty0) * -26 * SS
        d.polygon([(tx0 - inset_a, ya), (tx1 + inset_a, ya),
                   (tx1 + inset_b, yb), (tx0 - inset_b, yb)], fill=col)
    # door and one lit window
    d.rounded_rectangle([492 * SS, 726 * SS, 546 * SS, 815 * SS], radius=26 * SS,
                        fill=(52, 36, 44))
    d.ellipse([496 * SS, 586 * SS, 542 * SS, 632 * SS], fill=(255, 196, 92))
    d.ellipse([496 * SS, 586 * SS, 542 * SS, 632 * SS], outline=(52, 36, 44), width=6 * SS)
    # gallery deck under the lamp room
    d.rounded_rectangle([392 * SS, 492 * SS, 644 * SS, 528 * SS], radius=14 * SS,
                        fill=(40, 34, 52))
    # warm beam to the boat, drawn before the penguin so it sits behind glass glow
    beam = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(560 * SS, 330 * SS), (1010 * SS, 700 * SS), (1010 * SS, 880 * SS),
                (560 * SS, 430 * SS)], fill=(255, 205, 105, 92))
    bd.polygon([(470 * SS, 330 * SS), (30 * SS, 620 * SS), (30 * SS, 760 * SS),
                (470 * SS, 420 * SS)], fill=(255, 205, 105, 52))
    beam = beam.filter(ImageFilter.GaussianBlur(26 * SS))
    img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # the penguin, squeezed into the lamp room, filling the frame top
    cx, cy = 518 * SS, 318 * SS
    # body: big black egg wider than the tower
    d.ellipse([cx - 218 * SS, cy - 238 * SS, cx + 218 * SS, cy + 196 * SS], fill=(24, 28, 44))
    # flippers squashed out sideways against the glass
    d.ellipse([cx - 300 * SS, cy - 60 * SS, cx - 168 * SS, cy + 130 * SS], fill=(18, 22, 38))
    d.ellipse([cx + 168 * SS, cy - 60 * SS, cx + 300 * SS, cy + 130 * SS], fill=(18, 22, 38))
    # glowing belly doing the lamp's job
    for r, alpha in [(168, 60), (148, 90), (128, 130)]:
        d.ellipse([cx - r * SS, cy - 96 * SS, cx + r * SS, cy + 186 * SS],
                  fill=(255, 214, 120, alpha))
    d.ellipse([cx - 112 * SS, cy - 78 * SS, cx + 112 * SS, cy + 178 * SS],
              fill=(255, 226, 156))
    d.ellipse([cx - 64 * SS, cy - 6 * SS, cx + 64 * SS, cy + 150 * SS],
              fill=(255, 240, 196))
    # face: sleepy, half-lidded, small orange beak
    for ex in (cx - 82 * SS, cx + 82 * SS):
        d.ellipse([ex - 40 * SS, cy - 196 * SS, ex + 40 * SS, cy - 116 * SS],
                  fill=(250, 248, 240))
        d.ellipse([ex - 17 * SS, cy - 168 * SS, ex + 17 * SS, cy - 128 * SS],
                  fill=(16, 18, 30))
        d.pieslice([ex - 44 * SS, cy - 228 * SS, ex + 44 * SS, cy - 132 * SS],
                   start=180, end=360, fill=(24, 28, 44))
    d.polygon([(cx - 34 * SS, cy - 118 * SS), (cx + 34 * SS, cy - 118 * SS),
               (cx, cy - 72 * SS)], fill=(244, 140, 52))
    # cheeks
    for chx in (cx - 132 * SS, cx + 132 * SS):
        d.ellipse([chx - 34 * SS, cy - 118 * SS, chx + 34 * SS, cy - 74 * SS],
                  fill=(250, 160, 140, 120))
    # nightcap flopping over one side
    d.pieslice([cx - 170 * SS, cy - 330 * SS, cx + 170 * SS, cy - 120 * SS],
               start=180, end=360, fill=(196, 52, 64))
    d.rounded_rectangle([cx - 176 * SS, cy - 238 * SS, cx + 176 * SS, cy - 198 * SS],
                        radius=20 * SS, fill=(244, 238, 226))
    d.polygon([(cx + 120 * SS, cy - 300 * SS), (cx + 268 * SS, cy - 196 * SS),
               (cx + 150 * SS, cy - 196 * SS)], fill=(196, 52, 64))
    d.ellipse([cx + 238 * SS, cy - 226 * SS, cx + 300 * SS, cy - 164 * SS],
              fill=(244, 238, 226))
    # glass dome of the lamp room over the penguin, with mullions
    dome = [cx - 252 * SS, 66 * SS, cx + 252 * SS, 540 * SS]
    d.arc(dome, start=180, end=360, fill=(190, 220, 240, 200), width=10 * SS)
    for ang in (205, 245, 270, 295, 335):
        a = math.radians(ang)
        x1 = cx + 252 * SS * math.cos(a)
        y1 = 303 * SS + 237 * SS * math.sin(a)
        d.line([(cx, 303 * SS), (x1, y1)], fill=(190, 220, 240, 110), width=6 * SS)
    d.line([(cx - 252 * SS, 303 * SS), (cx - 252 * SS, 500 * SS)],
           fill=(190, 220, 240, 200), width=10 * SS)
    d.line([(cx + 252 * SS, 303 * SS), (cx + 252 * SS, 500 * SS)],
           fill=(190, 220, 240, 200), width=10 * SS)
    # glass shine
    d.arc([cx - 216 * SS, 96 * SS, cx + 60 * SS, 430 * SS], start=195, end=255,
          fill=(255, 255, 255, 170), width=14 * SS)
    # one sleepy boat in the beam, bottom right
    bx, by = 842 * SS, 856 * SS
    d.polygon([(bx - 96 * SS, by), (bx + 96 * SS, by), (bx + 62 * SS, by + 52 * SS),
               (bx - 62 * SS, by + 52 * SS)], fill=(120, 66, 48))
    d.rectangle([bx - 6 * SS, by - 118 * SS, bx + 6 * SS, by], fill=(70, 48, 40))
    d.polygon([(bx + 10 * SS, by - 112 * SS), (bx + 10 * SS, by - 8 * SS),
               (bx + 76 * SS, by - 8 * SS)], fill=(244, 238, 226))
    d.ellipse([bx - 58 * SS, by - 34 * SS, bx - 22 * SS, by + 2 * SS],
              fill=(255, 196, 92))
    # warm reflection under the boat
    for i in range(8):
        y = by + (66 + i * 13) * SS
        ln = (90 - i * 8) * SS
        d.line([(bx - ln / 2, y), (bx + ln / 2, y)], fill=(255, 205, 105, 120 - i * 12),
               width=5 * SS)
    img = img.resize((W, H), Image.LANCZOS)
    img.save("entry.png")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
