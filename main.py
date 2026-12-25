#!/usr/bin/env python3
"""Golden retriever, exploded sofa cushion, total innocence. Drawn with PIL."""
import os, random
from PIL import Image, ImageDraw

W = H = 1024
INK = (74, 48, 32)
random.seed(25)
img = Image.new("RGB", (W, H), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")

# wall panels and floor
for x in range(0, W, 128):
    d.line([(x, 0), (x, 700)], fill=(243, 214, 168), width=6)
d.rectangle([0, 700, W, H], fill=(196, 138, 92))
for y in range(735, H, 55):
    d.line([(0, y), (W, y - 18)], fill=(172, 112, 70), width=5)
d.ellipse([70, 770, 954, 990], fill=(222, 96, 84), outline=INK, width=7)
d.ellipse([130, 800, 894, 960], outline=(250, 205, 150), width=8)

# picture frame, slightly crooked after the "accident"
d.polygon([(105, 80), (330, 55), (345, 250), (120, 275)], fill=(255, 250, 235), outline=INK, width=9)
d.ellipse([175, 105, 275, 205], fill=(250, 190, 80), outline=INK, width=6)
d.polygon([(130, 250), (215, 165), (300, 245)], fill=(110, 175, 120), outline=INK, width=5)

# sofa: back, arms, seat
d.rounded_rectangle([95, 360, 930, 760], 70, fill=(43, 133, 140), outline=INK, width=10)
d.rounded_rectangle([135, 395, 470, 650], 55, fill=(55, 155, 160), outline=INK, width=7)
d.rounded_rectangle([555, 395, 895, 650], 55, fill=(55, 155, 160), outline=INK, width=7)
d.rounded_rectangle([70, 545, 235, 805], 65, fill=(35, 116, 125), outline=INK, width=10)
d.rounded_rectangle([790, 545, 955, 805], 65, fill=(35, 116, 125), outline=INK, width=10)
d.rounded_rectangle([210, 640, 820, 790], 45, fill=(67, 168, 170), outline=INK, width=8)
for x in (150, 850):
    d.rectangle([x, 790, x + 34, 855], fill=(110, 70, 42), outline=INK, width=6)

# the murdered cushion, right seat: torn cover + stuffing volcano
d.polygon([(600, 700), (700, 585), (830, 610), (865, 730), (745, 775), (625, 760)],
          fill=(244, 164, 62), outline=INK, width=9)
d.polygon([(665, 680), (735, 600), (800, 675), (740, 735)], fill=(255, 246, 225), outline=INK, width=6)
for cx, cy, r in [(700, 600, 62), (770, 575, 72), (825, 630, 55), (735, 640, 66), (660, 650, 48)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 242), outline=(205, 190, 165), width=5)
# flying fluff cloudlets everywhere
for _ in range(46):
    cx, cy = random.randint(60, 970), random.randint(300, 940)
    r = random.randint(16, 44)
    for dx, dy in [(0, 0), (-r // 2, 6), (r // 2, 6)]:
        d.ellipse([cx + dx - r, cy + dy - r * 2 // 3, cx + dx + r, cy + dy + r * 2 // 3],
                  fill=(255, 252, 242), outline=(212, 196, 170), width=4)

GOLD, GOLD_D, CREAM = (238, 172, 74), (205, 130, 48), (255, 232, 190)
# tail wagging innocently behind, with wag motion arcs
d.polygon([(310, 810), (185, 885), (130, 830), (175, 745), (275, 720)], fill=GOLD, outline=INK, width=8)
for i in range(3):
    d.arc([105 + i * 26, 700 + i * 22, 255 + i * 26, 850 + i * 22], 130, 215, fill=GOLD_D, width=8)
# jagged tear across the cushion cover and a scrap of its fabric
tear = [(615, 735), (665, 700), (700, 740), (745, 695), (785, 738), (835, 705)]
d.line(tear, fill=INK, width=9, joint="curve")
d.polygon([(640, 820), (730, 790), (760, 855), (670, 885)], fill=(244, 164, 62), outline=INK, width=7)
d.line([(655, 835), (700, 820), (725, 850)], fill=INK, width=6)
# sitting body
d.ellipse([300, 545, 610, 905], fill=GOLD, outline=INK, width=10)
d.ellipse([385, 640, 540, 880], fill=CREAM)
# front legs, very properly placed
for x in (365, 500):
    d.rounded_rectangle([x, 720, x + 72, 905], 34, fill=GOLD, outline=INK, width=8)
    d.ellipse([x - 12, 862, x + 88, 918], fill=CREAM, outline=INK, width=7)
    for t in (18, 42, 66):
        d.line([(x + t, 878), (x + t, 902)], fill=INK, width=5)
# haunches
d.ellipse([285, 745, 430, 905], fill=GOLD, outline=INK, width=8)
d.ellipse([490, 745, 635, 905], fill=GOLD, outline=INK, width=8)
# floppy ears
d.polygon([(345, 300), (255, 380), (285, 575), (375, 520)], fill=GOLD_D, outline=INK, width=9)
d.polygon([(565, 300), (655, 380), (625, 575), (535, 520)], fill=GOLD_D, outline=INK, width=9)
# head held high
d.ellipse([320, 255, 600, 590], fill=GOLD, outline=INK, width=10)
d.ellipse([390, 430, 545, 580], fill=CREAM, outline=INK, width=6)
# guilty-not-guilty eyes: big, shiny, looking up and away from cushion
for cx in (405, 520):
    d.ellipse([cx - 42, 350, cx + 42, 445], fill=(255, 255, 255), outline=INK, width=7)
    d.ellipse([cx - 8, 360, cx + 34, 408], fill=(52, 36, 26))
    d.ellipse([cx + 8, 368, cx + 24, 386], fill=(255, 255, 255))
# raised innocent brows
d.arc([355, 300, 455, 365], 195, 330, fill=INK, width=11)
d.arc([475, 300, 575, 365], 210, 345, fill=INK, width=11)
# nose and tiny whistle-innocent mouth
d.ellipse([432, 452, 505, 508], fill=(60, 40, 34), outline=INK, width=6)
d.ellipse([448, 462, 478, 480], fill=(150, 115, 105))
d.line([(468, 508), (468, 535)], fill=INK, width=7)
d.arc([420, 505, 470, 560], 20, 130, fill=INK, width=8)
d.arc([468, 505, 518, 560], 50, 160, fill=INK, width=8)
# rosy cheeks, one incriminating tuft on the head, fluff on a paw
for cx in (355, 575):
    d.ellipse([cx - 38, 455, cx + 38, 505], fill=(246, 150, 120, 150))
for cx, cy, r in [(455, 252, 40), (505, 238, 34), (415, 240, 30)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 242), outline=(205, 190, 165), width=5)
d.ellipse([500, 835, 590, 895], fill=(255, 252, 242), outline=(205, 190, 165), width=5)
# a halo of pure innocence
d.ellipse([385, 150, 545, 205], outline=(255, 205, 55), width=16)
d.ellipse([385, 150, 545, 205], outline=(255, 235, 150), width=6)

out = "/output/entry.png"
try:
    os.makedirs("/output", exist_ok=True)
    img.save(out, optimize=True)
except OSError:
    out = "/tmp/entry.png"
    img.save(out, optimize=True)
print(out)
