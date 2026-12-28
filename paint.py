#!/usr/bin/env python3
"""Painterly procedural scene v2: a giant penguin keeper asleep with its cheek
pressed to the glowing lamp room of a tiny lighthouse, one flipper hugging it,
beam still guiding a sleepy boat. 2x supersample, brush strokes, glow, grain."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

S = 2
W = 1024 * S
rng = random.Random(20261228)

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

def vgrad(w, h, stops):
    img = Image.new("RGB", (1, h)); px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                f = (t - t0) / max(t1 - t0, 1e-6)
                px[0, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * f) for i in range(3)); break
    return img.resize((w, h))

def layer(): return Image.new("RGBA", (W, W), (0, 0, 0, 0))
def soft(img, r): return img.filter(ImageFilter.GaussianBlur(sc(r)))
def mask_of(fn):
    m = layer(); fn(ImageDraw.Draw(m)); return m

def brush(base, mask, colors, n, length, width, alpha, angle=0.0, jitter=0.5):
    lay = layer(); d = ImageDraw.Draw(lay); mp = mask.load()
    placed = tries = 0
    while placed < n and tries < n * 30:
        tries += 1
        x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
        if mp[int(sc(x)) % W, int(sc(y)) % W][3] < 40: continue
        a = angle + rng.uniform(-jitter, jitter); ln = rng.uniform(length * 0.4, length)
        d.line(pts([(x, y), (x + ln * math.cos(a), y + ln * math.sin(a))]),
               fill=rng.choice(colors) + (rng.randint(alpha // 2, alpha),),
               width=int(sc(rng.uniform(width * 0.5, width))))
        placed += 1
    lay.putalpha(ImageChops.multiply(lay.split()[3], mask.split()[3]))
    base.alpha_composite(soft(lay, 1.2))

# sky & sea
img = vgrad(W, W, [(0, (9, 16, 46)), (0.45, (21, 37, 84)), (0.68, (36, 60, 108)),
                   (0.72, (15, 43, 78)), (1, (5, 22, 50))]).convert("RGBA")
brush(img, mask_of(lambda d: d.rectangle(box(0, 0, 1024, 705), fill=(255,)*3 + (255,))),
      [(30, 52, 110), (16, 28, 72), (52, 78, 140), (24, 40, 92)], 850, 90, 10, 42, 0, 0.25)
brush(img, mask_of(lambda d: d.rectangle(box(0, 690, 1024, 1024), fill=(255,)*3 + (255,))),
      [(20, 66, 110), (10, 40, 80), (44, 96, 140), (14, 52, 96)], 750, 70, 7, 48, 0, 0.18)
d = ImageDraw.Draw(img)
for _ in range(200):
    x, y, r = rng.uniform(0, 1024), rng.uniform(0, 540), rng.uniform(0.8, 2.3)
    d.ellipse(box(x-r, y-r, x+r, y+r), fill=(255, 246, 220, rng.randint(90, 225)))
moon = layer(); ImageDraw.Draw(moon).ellipse(box(78, 56, 150, 128), fill=(252, 240, 200, 255))
moon.putalpha(ImageChops.subtract(moon.split()[3],
    mask_of(lambda dd: dd.ellipse(box(104, 42, 176, 114), fill=(255,)*3 + (255,))).split()[3]))
img.alpha_composite(soft(moon, 1))

# beam: lamp (410,330) down-left to boat
beam = layer(); bd = ImageDraw.Draw(beam)
bd.polygon(pts([(388, 296), (430, 356), (316, 868), (84, 842)]), fill=(255, 196, 92, 100))
bd.polygon(pts([(400, 308), (422, 344), (276, 854), (146, 838)]), fill=(255, 228, 160, 124))
img.alpha_composite(soft(beam, 13))
sp = layer(); sd = ImageDraw.Draw(sp)
for _ in range(80):
    t = rng.random(); x = 392 - t * 200 + rng.uniform(-28, 28) * t; y = 692 + t * 168 + rng.uniform(-8, 14)
    ln = rng.uniform(10, 42) * (0.4 + t)
    sd.line(pts([(x-ln/2, y), (x+ln/2, y)]), fill=(255, 205, 120, rng.randint(60, 170)), width=int(sc(2.6)))
img.alpha_composite(soft(sp, 1.6))

# rock under lighthouse + penguin
rock_pts = [(238, 920), (320, 828), (500, 796), (760, 800), (920, 852), (962, 922), (920, 964), (282, 964)]
rock = layer(); ImageDraw.Draw(rock).polygon(pts(rock_pts), fill=(37, 43, 65, 255))
img.alpha_composite(soft(rock, 2))
brush(img, mask_of(lambda dd: dd.polygon(pts(rock_pts), fill=(255,)*3 + (255,))),
      [(58, 66, 94), (26, 32, 52), (76, 84, 112), (48, 54, 80)], 240, 46, 8, 56, 0.5, 0.7)
d = ImageDraw.Draw(img)
for _ in range(42):
    x, y, ln = rng.uniform(16, 1008), rng.uniform(922, 992), rng.uniform(16, 54)
    d.arc(box(x-ln/2, y-7, x+ln/2, y+7), 0, 180, fill=(210, 232, 248, rng.randint(70, 165)), width=int(sc(2.4)))

# tiny lighthouse, centre-left, fully visible
lh = layer(); ld = ImageDraw.Draw(lh)
ld.polygon(pts([(346, 452), (474, 452), (494, 820), (326, 820)]), fill=(240, 234, 222, 255))
for y0, y1 in [(452, 542), (632, 722)]:
    t0, t1 = (y0-452)/368, (y1-452)/368
    ld.polygon(pts([(346-20*t0, y0), (474+20*t0, y0), (474+20*t1, y1), (346-20*t1, y1)]), fill=(196, 52, 48, 255))
ld.polygon(pts([(414, 452), (474, 452), (494, 820), (438, 820)]), fill=(30, 30, 70, 50))
ld.rounded_rectangle(box(382, 728, 432, 820), radius=sc(22), fill=(74, 44, 34, 255))
ld.ellipse(box(392, 566, 424, 608), fill=(255, 205, 110, 255), outline=(90, 60, 40, 255), width=int(sc(4)))
ld.rectangle(box(320, 428, 500, 452), fill=(52, 46, 60, 255))
for x in range(328, 498, 22):
    ld.line(pts([(x, 428), (x, 398)]), fill=(40, 38, 54, 255), width=int(sc(4)))
ld.line(pts([(322, 400), (498, 400)]), fill=(40, 38, 54, 255), width=int(sc(5)))
ld.rectangle(box(344, 262, 476, 400), fill=(255, 192, 86, 255))
for x in (344, 377, 410, 443, 476):
    ld.line(pts([(x, 262), (x, 400)]), fill=(58, 44, 52, 255), width=int(sc(6)))
ld.line(pts([(344, 262), (476, 262)]), fill=(58, 44, 52, 255), width=int(sc(7)))
ld.line(pts([(344, 400), (476, 400)]), fill=(58, 44, 52, 255), width=int(sc(7)))
for r in (60, 46, 32, 18):
    ld.ellipse(box(410-r, 331-r, 410+r, 331+r), outline=(255, 240, 194, 240), width=int(sc(5)))
ld.ellipse(box(390, 311, 430, 351), fill=(255, 252, 230, 255))
ld.polygon(pts([(322, 266), (498, 266), (410, 168)]), fill=(178, 44, 44, 255))
ld.polygon(pts([(410, 168), (498, 266), (410, 266)]), fill=(122, 30, 38, 255))
ld.ellipse(box(398, 146, 422, 172), fill=(240, 190, 90, 255))
img.alpha_composite(soft(lh, 1.1))
glow = Image.new("L", (W, W), 0)
ImageDraw.Draw(glow).ellipse(box(216, 136, 604, 524), fill=185)
glow = glow.filter(ImageFilter.GaussianBlur(sc(68)))
warm = Image.new("RGBA", (W, W), (255, 180, 80, 0)); warm.putalpha(glow.point(lambda a: int(a * 0.52)))
img.alpha_composite(warm)

# giant penguin, right, leaning left into the lamp
body = [(520, 470), (548, 312), (644, 208), (780, 182), (894, 262), (946, 430),
        (940, 640), (862, 792), (716, 852), (578, 826), (508, 700)]
pen = layer(); ImageDraw.Draw(pen).polygon(pts(body), fill=(26, 32, 52, 255))
img.alpha_composite(soft(pen, 2.2))
brush(img, mask_of(lambda dd: dd.polygon(pts(body), fill=(255,)*3 + (255,))),
      [(40, 50, 78), (18, 24, 44), (56, 68, 100), (32, 40, 66)], 480, 54, 9, 54, 1.15, 0.55)
belly = layer(); ImageDraw.Draw(belly).ellipse(box(566, 410, 862, 830), fill=(246, 240, 228, 255))
img.alpha_composite(soft(belly, 2))
belly_m = mask_of(lambda dd: dd.ellipse(box(566, 410, 862, 830), fill=(255,)*3 + (255,)))
brush(img, belly_m, [(255, 250, 238), (232, 222, 204), (250, 232, 198)], 260, 44, 8, 46, 1.2, 0.5)
spill = layer(); ImageDraw.Draw(spill).ellipse(box(470, 320, 760, 780), fill=(255, 178, 84, 70))
spill.putalpha(ImageChops.multiply(soft(spill, 95).split()[3], belly_m.split()[3]))
img.alpha_composite(spill)
d = ImageDraw.Draw(img)
for row in range(7):
    for col in range(5):
        x = 626 + col * 42 + (row % 2) * 20; y = 512 + row * 44
        d.arc(box(x-20, y-12, x+20, y+16), 15, 165, fill=(206, 192, 168, 115), width=int(sc(2.6)))
# face turned toward lamp (left), cheek near glass
face = layer(); ImageDraw.Draw(face).ellipse(box(540, 214, 812, 466), fill=(248, 243, 232, 255))
img.alpha_composite(soft(face, 2))
cap = layer(); ImageDraw.Draw(cap).pieslice(box(530, 158, 826, 482), 172, 368, fill=(26, 32, 52, 255))
img.alpha_composite(soft(cap, 2))
# amber rim on the lamp side of the head
d = ImageDraw.Draw(img)
d.arc(box(528, 196, 700, 470), 96, 236, fill=(255, 198, 112, 235), width=int(sc(7)))
# closed eyes, beak pointing left at the lamp, blush
d.arc(box(584, 330, 644, 372), 8, 172, fill=(24, 26, 40, 255), width=int(sc(7)))
d.arc(box(684, 330, 744, 372), 8, 172, fill=(24, 26, 40, 255), width=int(sc(7)))
d.polygon(pts([(596, 384), (560, 410), (624, 428)]), fill=(244, 150, 52, 255))
d.polygon(pts([(596, 384), (560, 410), (610, 406)]), fill=(252, 178, 84, 255))
for cx in (580, 762):
    bl = layer(); ImageDraw.Draw(bl).ellipse(box(cx-34, 382, cx+34, 424), fill=(244, 138, 128, 105))
    img.alpha_composite(soft(bl, 10))
d = ImageDraw.Draw(img)
# proper nightcap: dome + droop to the right + pompom
d.pieslice(box(566, 138, 812, 330), 180, 360, fill=(92, 126, 200, 255))
d.polygon(pts([(742, 176), (862, 268), (896, 386), (824, 398), (756, 292), (700, 220)]), fill=(92, 126, 200, 255))
for (sx, sy) in [(626, 196), (688, 172), (748, 196), (792, 300), (820, 348)]:
    d.ellipse(box(sx-7, sy-7, sx+7, sy+7), fill=(244, 220, 150, 220))
d.pieslice(box(556, 196, 822, 330), 180, 360, fill=(68, 98, 170, 255))
d.rectangle(box(556, 244, 822, 268), fill=(68, 98, 170, 255))
d.ellipse(box(828, 366, 894, 432), fill=(250, 244, 228, 255))
# hugging flipper across the lamp room front
flip = layer(); ImageDraw.Draw(flip).polygon(
    pts([(578, 492), (470, 448), (384, 420), (344, 392), (356, 360), (430, 384), (520, 420), (596, 442)]),
    fill=(22, 28, 48, 255))
img.alpha_composite(soft(flip, 1.6))
d = ImageDraw.Draw(img)
d.arc(box(338, 352, 470, 448), 92, 238, fill=(255, 198, 112, 225), width=int(sc(6)))
# resting flipper + cocoa mug
flip2 = layer(); ImageDraw.Draw(flip2).polygon(
    pts([(884, 478), (946, 626), (910, 732), (842, 674), (828, 546)]), fill=(22, 28, 48, 255))
img.alpha_composite(soft(flip2, 1.6))
d = ImageDraw.Draw(img)
d.rounded_rectangle(box(812, 656, 888, 728), radius=sc(12), fill=(196, 52, 48, 255))
d.arc(box(868, 668, 920, 718), -70, 80, fill=(196, 52, 48, 255), width=int(sc(10)))
d.ellipse(box(816, 648, 884, 670), fill=(110, 66, 40, 255))
for i, x in enumerate((832, 854, 874)):
    d.arc(box(x-9, 598 - i*6, x+13, 648 - i*6), 300, 130, fill=(240, 244, 250, 165), width=int(sc(4)))
for cx in (620, 782):
    d.ellipse(box(cx-66, 812, cx+66, 858), fill=(244, 150, 52, 255))
    for dx in (-34, 0, 34):
        d.line(pts([(cx+dx, 824), (cx+dx, 852)]), fill=(196, 108, 36, 255), width=int(sc(4)))
for (x, y, r, a) in [(884, 262, 13, 185), (922, 206, 19, 155), (958, 140, 26, 125)]:
    d.ellipse(box(x-r, y-r, x+r, y+r), outline=(226, 238, 252, a), width=int(sc(4)))
    d.ellipse(box(x-r*0.45, y-r*0.55, x-r*0.1, y-r*0.2), fill=(255, 255, 255, a))

# sleepy boat, lower left, inside the beam
boat = layer(); bod = ImageDraw.Draw(boat)
bod.polygon(pts([(84, 856), (300, 856), (262, 904), (120, 904)]), fill=(122, 66, 44, 255))
bod.rectangle(box(80, 844, 304, 860), fill=(162, 94, 58, 255))
bod.line(pts([(192, 848), (192, 712)]), fill=(90, 58, 40, 255), width=int(sc(7)))
bod.polygon(pts([(198, 718), (276, 798), (202, 842), (176, 788)]), fill=(246, 238, 220, 255))
bod.polygon(pts([(186, 726), (126, 804), (186, 842)]), fill=(228, 216, 194, 255))
for cx in (146, 226):
    bod.ellipse(box(cx-14, 862, cx+14, 890), fill=(255, 206, 112, 255), outline=(90, 58, 40, 255), width=int(sc(3)))
img.alpha_composite(soft(boat, 1.1))
d = ImageDraw.Draw(img)
for (x, y, r, a) in [(292, 692, 10, 165), (324, 654, 15, 135)]:
    d.ellipse(box(x-r, y-r, x+r, y+r), outline=(226, 238, 252, a), width=int(sc(3.4)))

# light grain + vignette, keep file under the 1 MiB gate
noise = Image.effect_noise((W, W), 22).convert("L")
img.alpha_composite(Image.merge("RGBA", (noise, noise, noise, Image.new("L", (W, W), 11))))
vig = Image.new("L", (W, W), 0)
ImageDraw.Draw(vig).ellipse(box(-260, -260, 1284, 1284), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(190)))
dark = Image.new("RGBA", (W, W), (4, 6, 20, 0))
dark.putalpha(ImageChops.invert(vig).point(lambda a: int(a * 0.6)))
img.alpha_composite(dark)
out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")
