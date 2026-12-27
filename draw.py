"""Program-drawn entry: a giant penguin whose glowing belly is the lamp.

One gag only. The penguin sits on a lighthouse far too small for it, its
belly shines warm gold, and one beam reaches one sleepy boat.
"""
from PIL import Image, ImageDraw
import math
import random

S = 2048
img = Image.new("RGB", (S, S), (13, 27, 62))
d = ImageDraw.Draw(img, "RGBA")

# Night sky, darker at the top.
for y in range(0, 1500):
    t = y / 1500
    d.line([(0, y), (S, y)], fill=(int(10 + 26 * t), int(22 + 34 * t), int(58 + 52 * t)))

random.seed(7)
for _ in range(90):
    x, y = random.randrange(S), random.randrange(0, 1050)
    r = random.choice([3, 4, 5, 7])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 244, 200, 210))

# Sea.
d.rectangle([0, 1480, S, S], fill=(10, 58, 86))
for row, y in enumerate(range(1580, 2020, 150)):
    for x in range(-60 + (row % 2) * 180, S, 380):
        d.arc([x, y, x + 260, y + 80], 180, 360, fill=(90, 170, 205, 130), width=13)

# Light beam first, so the penguin and boat sit on top of it.
beam = [(760, 860), (1720, 1400), (1720, 1640), (760, 1040)]
d.polygon(beam, fill=(255, 198, 88, 175))
beam_core = [(760, 920), (1720, 1470), (1720, 1580), (760, 990)]
d.polygon(beam_core, fill=(255, 234, 160, 190))

# Rocky island.
d.polygon([(240, 1660), (430, 1460), (900, 1460), (1120, 1660), (1040, 1760), (330, 1760)],
          fill=(38, 44, 66))

# Tiny lighthouse under the penguin: red and white bands, one dark window.
lx0, lx1, ly0, ly1 = 500, 880, 1120, 1520
bands = [(255, 92, 78), (250, 244, 226), (255, 92, 78), (250, 244, 226)]
for i, colour in enumerate(bands):
    top = ly0 + i * 100
    inset_top = 26 - i * 7
    inset_bot = 19 - i * 7
    d.polygon([(lx0 + inset_top, top), (lx1 - inset_top, top),
               (lx1 - inset_bot, top + 100), (lx0 + inset_bot, top + 100)], fill=colour)
d.rounded_rectangle([655, 1305, 725, 1405], 34, fill=(38, 48, 80))
# Lamp-room rim the penguin is sitting on.
d.rounded_rectangle([470, 1055, 910, 1145], 34, fill=(30, 38, 70))

# Giant penguin body.
body = [250, 150, 1130, 1180]
d.ellipse(body, fill=(43, 58, 92), outline=(120, 160, 205), width=14)
# Raised flipper, mid-yawn, on the right.
d.polygon([(1000, 640), (1280, 380), (1365, 470), (1120, 850)], fill=(43, 58, 92))
# Resting flipper on the left.
d.polygon([(330, 620), (150, 980), (300, 1050), (470, 780)], fill=(34, 47, 78))

# Face patch.
d.ellipse([470, 250, 910, 650], fill=(252, 248, 238))
# Half-closed sleepy eyes: thick downward arcs.
d.arc([540, 380, 660, 500], 15, 165, fill=(24, 34, 58), width=26)
d.arc([720, 380, 840, 500], 15, 165, fill=(24, 34, 58), width=26)
# Small orange beak, open in a yawn.
d.polygon([(640, 500), (745, 500), (692, 585)], fill=(255, 145, 45))
d.ellipse([660, 520, 725, 590], fill=(120, 45, 40))
# Cheek blush.
d.ellipse([500, 500, 590, 565], fill=(255, 165, 150, 150))
d.ellipse([795, 500, 885, 565], fill=(255, 165, 150, 150))

# Glowing belly: the lamp. Layered gold ellipses for a soft halo.
for grow, alpha in [(110, 38), (55, 62)]:
    d.ellipse([470 - grow, 640 - grow, 915 + grow, 1150 + grow],
              fill=(255, 190, 80, alpha))
d.ellipse([470, 640, 915, 1150], fill=(255, 216, 118))
d.ellipse([610, 770, 800, 1020], fill=(255, 240, 185))

# Orange feet gripping either side of the lamp room.
d.ellipse([430, 1080, 640, 1185], fill=(255, 145, 45))
d.ellipse([760, 1080, 970, 1185], fill=(255, 145, 45))

# One tiny sleepy boat in the beam: tilted mast, drooping sail, no crew.
bx, by = 1690, 1560
d.line([(bx, by - 300), (bx + 55, by)], fill=(240, 226, 200), width=20)
d.polygon([(bx + 18, by - 285), (bx + 215, by - 40), (bx + 48, by - 30)],
          fill=(252, 246, 230))
d.polygon([(bx - 210, by), (bx + 250, by), (bx + 165, by + 105), (bx - 125, by + 105)],
          fill=(214, 74, 58))
d.ellipse([bx - 60, by + 118, bx + 150, by + 152], fill=(255, 205, 105, 120))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png")
print("entry.png", img.size)
