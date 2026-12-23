#!/usr/bin/env python3
"""Caught Red-Pawed: a guilty dog blames the cat for the ruined Christmas dinner.

Deterministic Pillow illustration, no network, no randomness, no clock.
Writes /output/entry.png (1024x1024). An output path may be passed as argv[1]
for local verification.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; all coordinates are in 1024-space
W = 1024 * S
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

INK = (74, 44, 32)
CREAM = (252, 240, 214)
WALL = (246, 226, 190)
WALL_D = (238, 210, 166)
PINE = (38, 102, 66)
PINE_D = (27, 78, 50)
RED = (190, 44, 48)
RED_D = (150, 30, 38)
GOLD = (238, 178, 84)
DOG = (232, 164, 86)
DOG_D = (198, 126, 58)
DOG_L = (250, 222, 172)
GRAVY = (128, 76, 38)
TURKEY = (186, 104, 52)
TURKEY_D = (146, 74, 36)
CAT = (128, 138, 156)
CAT_D = (96, 106, 126)
WHITE = (255, 252, 246)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, sc(size))
    return ImageFont.load_default()


def ell(d, b, fill, outline=INK, width=5):
    d.ellipse(box(*b), fill=fill, outline=outline, width=sc(width) if width else 1)


def poly(d, seq, fill, outline=INK, width=5):
    d.polygon(pts(seq), fill=fill)
    if outline and width:
        d.line(pts(seq + [seq[0]]), fill=outline, width=sc(width), joint="curve")


def line(d, seq, fill=INK, width=5):
    d.line(pts(seq), fill=fill, width=sc(width), joint="curve")


def pawprint(d, cx, cy, r, angle_flip=1):
    ell(d, (cx - r, cy - r * 0.75, cx + r, cy + r * 0.75), GRAVY, None, 0)
    for dx, dy in ((-1.15, -0.95), (-0.4, -1.3), (0.4, -1.3), (1.15, -0.95)):
        ell(d, (cx + dx * r * angle_flip - r * 0.42, cy + dy * r - r * 0.42,
                cx + dx * r * angle_flip + r * 0.42, cy + dy * r + r * 0.42),
            GRAVY, None, 0)


def background(d):
    d.rectangle(box(0, 0, 1024, 1024), fill=WALL)
    # warm wall panels
    for x in range(0, 1024, 170):
        d.rectangle(box(x, 0, x + 84, 720), fill=WALL_D)
    # garland with lights across the top
    import math
    for i in range(25):
        x = 20 + i * 41
        y = 26 + int(34 * math.sin(i / 24 * math.pi * 3))
        ell(d, (x - 13, y - 13, x + 13, y + 13), PINE_D, None, 0)
    cols = [RED, GOLD, (84, 160, 220), (240, 120, 170)]
    for i in range(13):
        x = 40 + i * 82
        y = 40 + int(34 * math.sin((i * 2) / 24 * math.pi * 3))
        ell(d, (x - 9, y - 9, x + 9, y + 9), cols[i % 4], None, 0)
        ell(d, (x - 3, y - 4, x + 2, y + 1), WHITE, None, 0)
    # Christmas tree, right background
    poly(d, [(872, 120), (772, 420), (972, 420)], PINE)
    poly(d, [(872, 250), (748, 560), (996, 560)], PINE_D)
    poly(d, [(872, 390), (724, 720), (1020, 720)], PINE)
    d.rectangle(box(852, 700, 892, 770), fill=(110, 70, 40), outline=INK, width=sc(4))
    for x, y, c in [(872, 210, RED), (830, 320, GOLD), (915, 330, (84, 160, 220)),
                    (800, 470, GOLD), (872, 440, RED), (945, 480, (240, 120, 170)),
                    (770, 610, (84, 160, 220)), (855, 590, GOLD), (950, 620, RED)]:
        ell(d, (x - 14, y - 14, x + 14, y + 14), c)
        ell(d, (x - 5, y - 7, x + 1, y - 1), WHITE, None, 0)
    # star
    cx, cy, r = 872, 96, 34
    star = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        star.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(d, star, GOLD)
    # framed picture, left wall: a very innocent turkey portrait
    d.rectangle(box(56, 250, 216, 410), fill=CREAM, outline=(120, 80, 44), width=sc(10))
    ell(d, (96, 300, 176, 372), TURKEY)
    ell(d, (126, 272, 150, 306), TURKEY_D)
    line(d, [(112, 372), (104, 392)], INK, 4)
    line(d, [(160, 372), (168, 392)], INK, 4)


def table(d):
    # tabletop + cloth
    d.rectangle(box(0, 716, 1024, 1024), fill=(146, 92, 52))
    d.rectangle(box(0, 716, 1024, 884), fill=(250, 244, 228))
    for x in range(0, 1024, 128):
        d.rectangle(box(x, 884, x + 64, 1024), fill=RED)
        d.rectangle(box(x + 64, 884, x + 128, 1024), fill=(250, 244, 228))
    d.rectangle(box(0, 716, 1024, 1024), outline=INK, width=sc(5))
    line(d, [(0, 884), (1024, 884)], INK, 4)


def dog(d):
    # body behind table
    ell(d, (238, 470, 612, 800), DOG)
    ell(d, (330, 540, 520, 790), DOG_L, None, 0)  # chest
    # tail thumping guiltily at left
    poly(d, [(250, 640), (140, 560), (118, 620), (215, 710)], DOG_D)
    # ears (pinned back)
    poly(d, [(272, 250), (196, 330), (214, 520), (300, 540), (322, 360)], DOG_D)
    poly(d, [(566, 250), (650, 330), (636, 520), (548, 540), (526, 360)], DOG_D)
    # head
    ell(d, (252, 196, 596, 560), DOG)
    # forehead worry wrinkles
    d.arc(box(340, 238, 508, 330), start=200, end=340, fill=DOG_D, width=sc(6))
    d.arc(box(362, 262, 486, 344), start=200, end=340, fill=DOG_D, width=sc(5))
    # muzzle
    ell(d, (330, 392, 518, 548), DOG_L)
    ell(d, (386, 396, 462, 452), (60, 38, 34))  # nose
    ell(d, (398, 404, 424, 420), WHITE, None, 0)
    # nervous toothy grin
    d.pieslice(box(352, 440, 496, 548), start=15, end=165, fill=WHITE, outline=INK, width=sc(5))
    line(d, [(352, 492), (496, 492)], INK, 4)
    poly(d, [(452, 492), (472, 492), (462, 520)], WHITE)
    # drumstick bone sticking out of the mouth corner (left)
    line(d, [(360, 490), (278, 444)], (250, 240, 220), 20)
    ell(d, (240, 408, 290, 456), (250, 240, 220))
    ell(d, (252, 442, 302, 490), (250, 240, 220))
    ell(d, (352, 470, 384, 502), GRAVY, None, 0)  # gravy smear on cheek
    # eyes: huge, glancing hard right at the cat
    for cx in (352, 496):
        ell(d, (cx - 44, 300, cx + 44, 392), WHITE)
        ell(d, (cx + 6, 322, cx + 42, 372), (52, 34, 28), None, 0)
        ell(d, (cx + 24, 330, cx + 36, 344), WHITE, None, 0)
    # raised guilty brows
    line(d, [(306, 292), (392, 268)], INK, 9)
    line(d, [(452, 268), (540, 292)], INK, 9)
    # sweat drops
    for x, y in [(238, 300), (616, 286), (640, 360)]:
        poly(d, [(x, y - 22), (x - 13, y + 12), (x + 13, y + 12)], (110, 190, 235), INK, 4)
        ell(d, (x - 13, y - 2, x + 13, y + 24), (110, 190, 235), None, 0)
    # Santa hat, knocked sideways
    poly(d, [(330, 240), (470, 196), (648, 168), (664, 226), (540, 258), (400, 266)], RED)
    d.rectangle(box(288, 216, 548, 268), fill=WHITE, outline=INK, width=sc(5))
    ell(d, (628, 196, 692, 260), WHITE)
    # ornament dangling from the right ear
    line(d, [(612, 470), (612, 512)], INK, 4)
    ell(d, (586, 510, 638, 562), RED)
    ell(d, (596, 518, 612, 534), WHITE, None, 0)
    # tinsel tangled round the neck
    for i, x in enumerate(range(300, 560, 36)):
        y = 566 + (18 if i % 2 else 0)
        ell(d, (x, y, x + 40, y + 40), GOLD if i % 2 else RED, INK, 3)
    # left paw raised: "who, me?" palm, clean
    poly(d, [(300, 620), (196, 520), (150, 540), (226, 700), (320, 720)], DOG)
    ell(d, (128, 452, 232, 566), DOG_L)
    for dx in (-32, 0, 32):
        ell(d, (180 + dx - 17, 424, 180 + dx + 17, 478), DOG_L)
    ell(d, (158, 492, 202, 540), (226, 150, 140), None, 0)  # pad
    # right arm pointing accusingly at the cat, paw dripping gravy
    poly(d, [(540, 600), (700, 540), (724, 596), (580, 700)], DOG)
    ell(d, (688, 512, 780, 606), DOG_L)
    poly(d, [(756, 540), (822, 556), (756, 584)], DOG_L)  # pointing toe
    ell(d, (700, 560, 756, 612), GRAVY, None, 0)  # gravy-covered paw
    for x, y in [(716, 626), (742, 648)]:
        poly(d, [(x, y - 18), (x - 10, y + 8), (x + 10, y + 8)], GRAVY, None, 0)
        ell(d, (x - 10, y - 2, x + 10, y + 18), GRAVY, None, 0)


def cat(d):
    # chair back
    d.rectangle(box(782, 560, 962, 800), fill=(120, 76, 44), outline=INK, width=sc(5))
    d.rectangle(box(806, 584, 938, 760), fill=(150, 98, 58), outline=INK, width=sc(4))
    # body + head
    ell(d, (800, 620, 944, 800), CAT)
    ell(d, (806, 486, 938, 626), CAT)
    poly(d, [(822, 512), (812, 440), (868, 486)], CAT)   # ears
    poly(d, [(922, 512), (932, 440), (876, 486)], CAT)
    poly(d, [(828, 498), (824, 462), (852, 488)], (240, 170, 180), None, 0)
    poly(d, [(916, 498), (920, 462), (892, 488)], (240, 170, 180), None, 0)
    # halo of innocence
    d.ellipse(box(826, 404, 918, 440), outline=GOLD, width=sc(10))
    # serene closed eyes + tiny smug smile
    d.arc(box(832, 530, 868, 562), start=20, end=160, fill=INK, width=sc(6))
    d.arc(box(878, 530, 914, 562), start=20, end=160, fill=INK, width=sc(6))
    poly(d, [(866, 566), (880, 566), (873, 578)], (226, 130, 150), None, 0)
    d.arc(box(848, 566, 898, 602), start=15, end=165, fill=INK, width=sc(5))
    for sgn in (-1, 1):
        line(d, [(872 + sgn * 34, 566), (872 + sgn * 78, 556)], INK, 3)
        line(d, [(872 + sgn * 34, 580), (872 + sgn * 78, 584)], INK, 3)
    # paws folded primly
    ell(d, (824, 712, 876, 764), CAT_D)
    ell(d, (870, 712, 922, 764), CAT_D)
    # tail curled round, tip twitching
    d.arc(box(770, 660, 920, 810), start=90, end=250, fill=CAT_D, width=sc(22))


def dinner(d):
    # wrecked turkey on a platter, foreground left
    ell(d, (96, 856, 560, 972), (214, 220, 228))          # platter
    ell(d, (126, 866, 530, 956), (188, 196, 208), None, 0)
    ell(d, (176, 736, 486, 916), TURKEY)                  # body
    ell(d, (206, 756, 400, 856), (206, 128, 70), None, 0)  # highlight
    # exposed rib bones where the breast was demolished
    for i in range(4):
        x = 300 + i * 44
        d.arc(box(x - 34, 748, x + 40, 856), start=300, end=80,
              fill=(250, 242, 224), width=sc(11))
    ell(d, (292, 742, 486, 830), (120, 64, 34), None, 0)  # cavity shadow (under ribs redraw)
    for i in range(4):
        x = 300 + i * 44
        d.arc(box(x - 34, 748, x + 40, 856), start=300, end=80,
              fill=(250, 242, 224), width=sc(11))
    for bx, by in [(252, 748), (312, 734)]:
        d.arc(box(bx - 26, by - 26, bx + 26, by + 26), start=200, end=340,
              fill=TURKEY_D, width=sc(6))
    for sx, sy in [(470, 842), (498, 862), (452, 872)]:
        ell(d, (sx - 16, sy - 12, sx + 16, sy + 12), (232, 196, 130))
    # one drumstick left, the other is in the dog's mouth
    ell(d, (420, 812, 540, 900), TURKEY_D)
    line(d, [(516, 856), (584, 830)], (250, 240, 220), 15)
    ell(d, (570, 800, 610, 838), (250, 240, 220))
    ell(d, (578, 826, 618, 864), (250, 240, 220))
    # carving fork stuck in the remains, gravy splashes
    line(d, [(262, 758), (306, 678)], (170, 178, 190), 11)
    line(d, [(248, 770), (280, 706)], (170, 178, 190), 7)
    line(d, [(276, 746), (308, 682)], (170, 178, 190), 7)
    ell(d, (294, 662, 326, 694), (120, 76, 44))
    for x, y, r in [(250, 830, 26), (452, 770, 20), (360, 892, 30)]:
        ell(d, (x - r, y - r // 2, x + r, y + r // 2), GRAVY, None, 0)
    # overturned gravy boat, puddle spreading
    ell(d, (596, 880, 800, 950), GRAVY, None, 0)
    ell(d, (648, 856, 812, 916), (226, 232, 240))          # saucer
    poly(d, [(652, 822), (724, 796), (788, 822), (764, 878), (684, 878)], WHITE)  # boat
    ell(d, (676, 800, 772, 842), WHITE)                    # rim
    ell(d, (692, 808, 756, 836), GRAVY, None, 0)           # gravy inside
    d.arc(box(756, 806, 822, 876), start=300, end=120, fill=INK, width=sc(7))  # handle
    # cranberry splat + scattered peas + a rolling sprout
    for x, y, r in [(140, 800, 18), (112, 828, 12), (168, 826, 11)]:
        ell(d, (x - r, y - r, x + r, y + r), (168, 26, 52), None, 0)
    for x, y in [(580, 820), (620, 846), (560, 880), (520, 930), (660, 940),
                 (470, 950), (820, 920), (860, 880)]:
        ell(d, (x - 11, y - 11, x + 11, y + 11), (86, 168, 76))
    ell(d, (884, 936, 932, 984), (104, 176, 92))
    d.arc(box(890, 942, 926, 978), start=0, end=300, fill=PINE_D, width=sc(4))
    # gravy pawprints: from the platter straight to the dog. None to the cat.
    pawprint(d, 612, 776, 16)
    pawprint(d, 552, 752, 15, -1)
    pawprint(d, 496, 734, 14)


def bubble(d):
    # speech bubble top-left
    d.rounded_rectangle(box(44, 66, 604, 192), radius=sc(46), fill=WHITE,
                        outline=INK, width=sc(6))
    poly(d, [(440, 184), (404, 286), (512, 188)], WHITE, None, 0)
    line(d, [(440, 184), (404, 286)], INK, 6)
    line(d, [(512, 188), (404, 286)], INK, 6)
    f = font(52)
    d.text((sc(324), sc(129)), "IT WAS THE CAT.", font=f, fill=INK, anchor="mm")


def main():
    img = Image.new("RGB", (W, W), WALL)
    d = ImageDraw.Draw(img)
    background(d)
    dog(d)
    cat(d)
    table(d)
    dinner(d)
    bubble(d)
    img = img.resize((1024, 1024), Image.LANCZOS)
    parent = os.path.dirname(os.path.abspath(OUT))
    os.makedirs(parent, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
