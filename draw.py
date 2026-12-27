"""Render entry.png: a penguin squeezed into a tiny lighthouse lamp room.

Disclosed program-drawn picture (no photo, no composite). Drawn at 2x and
downscaled so edges stay clean at the judge's thumbnail size.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S


def b(box):
    return [v * S for v in box]


def pt(x, y):
    return (x * S, y * S)


def gradient(top, bottom):
    img = Image.new("RGB", (W, W), top)
    draw = ImageDraw.Draw(img)
    for y in range(W):
        t = y / W
        draw.line([(0, y), (W, y)], fill=tuple(
            round(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def main():
    rng = random.Random(7)
    img = gradient((10, 26, 58), (38, 74, 110))
    d = ImageDraw.Draw(img, "RGBA")

    # stars and a small crescent moon
    for _ in range(140):
        x, y = rng.uniform(0, 1024), rng.uniform(0, 620)
        r = rng.uniform(1.2, 3.2)
        d.ellipse(b([x - r, y - r, x + r, y + r]), fill=(255, 244, 200, 200))
    d.ellipse(b([96, 84, 196, 184]), fill=(250, 231, 170, 255))
    d.ellipse(b([132, 70, 226, 176]), fill=(13, 32, 66, 255))

    # warm beam sweeping down to the sleepy boat
    beam = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([pt(560, 330), pt(1024, 700), pt(1024, 940), pt(560, 470)],
               fill=(255, 205, 92, 150))
    bd.polygon([pt(560, 360), pt(1024, 760), pt(1024, 880), pt(560, 440)],
               fill=(255, 228, 150, 140))
    img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # sea
    d.rectangle(b([0, 800, 1024, 1024]), fill=(16, 62, 92, 255))
    for i in range(26):
        y = 822 + i * 8 + rng.uniform(-3, 3)
        x = rng.uniform(-40, 900)
        length = rng.uniform(60, 190)
        d.arc(b([x, y, x + length, y + 22]), 180, 360,
              fill=(120, 190, 220, 130), width=4 * S)
    # light path on the water under the beam
    for i in range(12):
        y = 830 + i * 15
        x = 700 + rng.uniform(-30, 160)
        d.line([pt(x, y), pt(x + rng.uniform(50, 130), y)],
               fill=(255, 214, 120, 150), width=5 * S)

    # sleepy little boat, sail drooping
    d.polygon([pt(806, 856), pt(950, 856), pt(922, 900), pt(830, 900)],
              fill=(146, 74, 48, 255))
    d.line([pt(878, 856), pt(878, 742)], fill=(90, 56, 36, 255), width=7 * S)
    d.polygon([pt(878, 748), pt(878, 848), pt(946, 848)],
              fill=(244, 232, 205, 255))
    d.polygon([pt(878, 748), pt(946, 848), pt(910, 812)],
              fill=(226, 208, 176, 255))
    d.ellipse(b([862, 820, 894, 852]), fill=(255, 205, 92, 255))  # boat lantern

    # rocky island and the tiny striped tower
    d.ellipse(b([196, 872, 640, 1006]), fill=(44, 54, 74, 255))
    d.ellipse(b([250, 856, 590, 972]), fill=(58, 70, 92, 255))
    tower = [(330, 900), (366, 640), (474, 640), (510, 900)]
    d.polygon([pt(x, y) for x, y in tower], fill=(240, 238, 230, 255))
    for i, (y0, y1) in enumerate([(640, 706), (772, 838)]):
        t0, t1 = (y0 - 640) / 260, (y1 - 640) / 260
        xl0, xr0 = 366 - 36 * t0, 474 + 36 * t0
        xl1, xr1 = 366 - 36 * t1, 474 + 36 * t1
        d.polygon([pt(xl0, y0), pt(xr0, y0), pt(xr1, y1), pt(xl1, y1)],
                  fill=(198, 52, 52, 255))
    d.rounded_rectangle(b([398, 812, 442, 900]), 18 * S, fill=(70, 44, 34, 255))
    d.ellipse(b([406, 716, 434, 750]), fill=(255, 214, 120, 255))  # tower window
    # gallery ledge the penguin stands on
    d.rounded_rectangle(b([286, 618, 556, 652]), 14 * S, fill=(52, 60, 82, 255))

    # lamp glow halo behind the penguin's head
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(b([238, 96, 620, 478]), fill=(255, 196, 84, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(46 * S))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse(b([356, 196, 504, 344]), fill=(255, 220, 130, 255))  # the lamp itself

    # --- the penguin: far too big for the lamp room, and proud of it ---
    body = (34, 44, 66, 255)
    # left flipper resting on the ledge, right flipper reaching the crank
    d.polygon([pt(268, 470), pt(168, 618), pt(238, 648), pt(306, 540)],
              fill=body)
    d.polygon([pt(548, 486), pt(692, 548), pt(664, 606), pt(534, 560)],
              fill=body)
    # body and belly (belly pressed to the glass)
    d.ellipse(b([164, 176, 668, 692]), fill=body)
    d.ellipse(b([318, 356, 526, 672]), fill=(250, 248, 240, 255))
    d.ellipse(b([348, 400, 468, 560]), fill=(255, 255, 255, 90))
    # face patch, sleepy happy eyes, beak, blush
    d.ellipse(b([330, 232, 514, 424]), fill=(250, 248, 240, 255))
    d.arc(b([352, 306, 404, 344]), 15, 165, fill=(30, 34, 48, 255), width=8 * S)
    d.arc(b([442, 306, 494, 344]), 15, 165, fill=(30, 34, 48, 255), width=8 * S)
    d.polygon([pt(398, 348), pt(452, 348), pt(425, 386)], fill=(244, 148, 44, 255))
    d.ellipse(b([322, 352, 372, 386]), fill=(246, 160, 150, 170))
    d.ellipse(b([476, 352, 526, 386]), fill=(246, 160, 150, 170))
    # feet on the ledge
    d.ellipse(b([322, 646, 418, 686]), fill=(244, 148, 44, 255))
    d.ellipse(b([436, 646, 532, 686]), fill=(244, 148, 44, 255))
    # red scarf, tail flying in the night breeze
    d.polygon([pt(300, 428), pt(150, 392), pt(176, 452), pt(308, 478)],
              fill=(198, 52, 52, 255))
    d.rounded_rectangle(b([296, 414, 552, 478]), 30 * S, fill=(214, 62, 58, 255))
    d.rounded_rectangle(b([296, 414, 552, 446]), 16 * S, fill=(232, 92, 84, 255))

    # floppy striped nightcap under the roof
    d.polygon([pt(318, 250), pt(420, 96), pt(196, 150), pt(168, 238)],
              fill=(64, 110, 178, 255))
    d.polygon([pt(286, 206), pt(372, 116), pt(300, 128), pt(232, 196)],
              fill=(244, 232, 205, 255))
    d.ellipse(b([140, 216, 204, 280]), fill=(250, 248, 240, 255))
    d.rounded_rectangle(b([300, 226, 548, 272]), 22 * S, fill=(250, 248, 240, 255))

    # glass lamp-room frame squeezed around him
    d.arc(b([196, 150, 640, 660]), 180, 360, fill=(210, 232, 248, 220), width=10 * S)
    d.line([pt(206, 404), pt(206, 632)], fill=(210, 232, 248, 200), width=9 * S)
    d.line([pt(630, 404), pt(630, 632)], fill=(210, 232, 248, 200), width=9 * S)
    d.line([pt(418, 156), pt(418, 226)], fill=(210, 232, 248, 160), width=7 * S)

    # lighthouse roof perched on his head like a hat
    d.polygon([pt(262, 182), pt(418, 44), pt(574, 182)], fill=(198, 52, 52, 255))
    d.polygon([pt(418, 44), pt(574, 182), pt(470, 182)], fill=(172, 40, 44, 255))
    d.ellipse(b([398, 34, 438, 74]), fill=(255, 205, 92, 255))

    # big brass crank his flipper is turning
    cx, cy, r = 724, 566, 80
    d.ellipse(b([cx - r, cy - r, cx + r, cy + r]), outline=(214, 164, 74, 255),
              width=16 * S)
    for angle in (20, 110, 200, 290):
        x = cx + r * math.cos(math.radians(angle))
        y = cy + r * math.sin(math.radians(angle))
        d.line([pt(cx, cy), pt(x, y)], fill=(214, 164, 74, 255), width=13 * S)
    d.ellipse(b([cx - 26, cy - 26, cx + 26, cy + 26]), fill=(160, 116, 48, 255))
    hx = cx + r * math.cos(math.radians(200))
    hy = cy + r * math.sin(math.radians(200))
    d.ellipse(b([hx - 24, hy - 24, hx + 24, hy + 24]), fill=(120, 72, 40, 255))

    # mug of cocoa steaming on the ledge
    d.rounded_rectangle(b([150, 566, 226, 632]), 12 * S, fill=(64, 140, 150, 255))
    d.arc(b([214, 578, 262, 622]), 270, 90, fill=(64, 140, 150, 255), width=11 * S)
    d.ellipse(b([158, 560, 218, 582]), fill=(122, 76, 48, 255))
    for x in (176, 198):
        d.arc(b([x - 14, 496, x + 14, 556]), 90, 270,
              fill=(240, 246, 250, 190), width=6 * S)

    out = Path(__file__).resolve().parent / "entry.png"
    img.resize((1024, 1024), Image.LANCZOS).save(out, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()
