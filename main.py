"""One image: grandpa napping through his own birthday surprise.

Pure-stdlib 1024x1024 PNG. The calm sleeper sits dead center in his
armchair; the family bursts around him with cake, balloons and party
hats, frozen between shouting and whispering.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, c)


def tri(x0, y0, x1, y1, x2, y2, c):
    lo_x, hi_x = min(x0, x1, x2), max(x0, x1, x2)
    lo_y, hi_y = min(y0, y1, y2), max(y0, y1, y2)
    d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
    for y in range(lo_y, hi_y + 1):
        for x in range(lo_x, hi_x + 1):
            a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, c)


def line(x0, y0, x1, y1, c, w=5):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, w, w, c)


def zzz(cx, cy, s, c):
    line(cx - s, cy - s, cx + s, cy - s, c, 6)
    line(cx + s, cy - s, cx - s, cy + s, c, 6)
    line(cx - s, cy + s, cx + s, cy + s, c, 6)


# palette
WALL = (250, 232, 200)
FLOOR = (196, 140, 92)
RUG = (176, 62, 72)
CHAIR = (92, 128, 92)
CHAIR_D = (66, 98, 68)
SKIN = (246, 196, 156)
SKIN2 = (232, 168, 124)
SKIN3 = (196, 128, 88)
GREY = (226, 226, 230)
NAVY = (52, 70, 110)
RED = (214, 64, 72)
TEAL = (36, 150, 150)
GOLD = (244, 178, 52)
PINK = (244, 130, 170)
PURPLE = (138, 96, 196)
WHITE = (255, 252, 244)
BROWN = (110, 72, 44)
DARK = (52, 40, 36)

# room
rect(0, 0, W, 760, WALL)
rect(0, 760, W, H, FLOOR)
ellipse(512, 920, 430, 86, RUG)
ellipse(512, 920, 360, 64, (196, 84, 92))

# bunting across the top
cols = [RED, GOLD, TEAL, PINK, PURPLE]
for i in range(11):
    x = 30 + i * 96
    y = 66 + int(34 * math.sin(i / 10 * math.pi))
    tri(x, y, x + 76, y, x + 38, y + 88, cols[i % 5])

# balloons left and right
for cx, cy, c in [(96, 250, RED), (176, 190, TEAL), (78, 390, GOLD),
                  (928, 250, PINK), (848, 190, PURPLE), (946, 390, TEAL)]:
    line(cx, cy + 84, cx + (512 - cx) // 9, 640, (150, 120, 100), 2)
    ellipse(cx, cy, 62, 80, c)
    ellipse(cx - 20, cy - 30, 16, 26, WHITE)


def person(cx, skin, shirt, hair, hat, arm_up=True, mouth_open=True):
    """A family member frozen mid-surprise: hat on, hands up or shushing."""
    # body
    ellipse(cx, 700, 78, 150, shirt)
    rect(cx - 78, 700, cx + 78, 880, shirt)
    # head
    ellipse(cx, 500, 62, 70, skin)
    ellipse(cx, 452, 64, 34, hair)
    # party hat
    tri(cx - 34, 448, cx + 34, 448, cx + 6, 336, hat)
    ellipse(cx + 6, 332, 16, 16, WHITE)
    # wide eyes, glancing toward grandpa
    look = 10 if cx < 512 else -10
    ellipse(cx - 24, 502, 11, 13, WHITE)
    ellipse(cx + 24, 502, 11, 13, WHITE)
    ellipse(cx - 24 + look, 504, 5, 6, DARK)
    ellipse(cx + 24 + look, 504, 5, 6, DARK)
    if mouth_open:  # caught mid-shout
        ellipse(cx, 548, 16, 20, (140, 52, 52))
    else:  # shushing instead
        line(cx, 520, cx, 566, skin, 9)
        ellipse(cx, 516, 10, 12, skin)
    # arms
    if arm_up:
        line(cx - 66, 640, cx - 128, 500, shirt, 20)
        line(cx + 66, 640, cx + 128, 500, shirt, 20)
        ellipse(cx - 132, 492, 18, 18, skin)
        ellipse(cx + 132, 492, 18, 18, skin)
    else:
        line(cx - 66, 640, cx - 110, 760, shirt, 20)
        line(cx + 66, 640, cx + 30, 560, shirt, 20)


# family: two shouters outside, two shushers inside
person(150, SKIN2, TEAL, BROWN, GOLD, arm_up=True, mouth_open=True)
person(874, SKIN3, PURPLE, DARK, RED, arm_up=True, mouth_open=True)
person(300, SKIN, PINK, (70, 44, 30), TEAL, arm_up=False, mouth_open=False)
person(724, SKIN2, GOLD, BROWN, PINK, arm_up=False, mouth_open=False)

# ---- grandpa, calm in the middle, fast asleep ----
# armchair
rect(392, 420, 632, 830, CHAIR)
ellipse(512, 430, 122, 60, CHAIR)
rect(368, 620, 440, 860, CHAIR_D)   # armrests
rect(584, 620, 656, 860, CHAIR_D)
ellipse(404, 630, 40, 34, CHAIR)
ellipse(620, 630, 40, 34, CHAIR)
rect(400, 820, 624, 880, CHAIR_D)
# body slumped in a cardigan, belly rising
ellipse(512, 700, 104, 140, NAVY)
rect(408, 700, 616, 850, NAVY)
ellipse(512, 726, 74, 84, (70, 92, 138))
# arms resting on the armrests, newspaper slipping from one hand
line(428, 640, 404, 700, NAVY, 24)
line(596, 640, 620, 700, NAVY, 24)
ellipse(402, 706, 20, 18, SKIN)
ellipse(622, 706, 20, 18, SKIN)
tri(560, 700, 700, 760, 640, 850, WHITE)      # sliding newspaper
line(590, 740, 664, 782, (170, 170, 180), 3)
line(584, 766, 650, 806, (170, 170, 180), 3)
# slippers poking out
ellipse(462, 892, 44, 22, RED)
ellipse(566, 892, 44, 22, RED)
rect(430, 830, 494, 884, (90, 90, 100))
rect(532, 830, 596, 884, (90, 90, 100))
# head tilted, white hair, glasses askew, mouth open in a snore
ellipse(512, 520, 76, 84, SKIN)
ellipse(512, 452, 80, 40, GREY)
ellipse(442, 512, 20, 52, GREY)
ellipse(582, 512, 20, 52, GREY)
ellipse(512, 584, 52, 40, GREY)               # beard
line(462, 522, 500, 530, DARK, 5)             # closed eyes, curved down
line(524, 530, 562, 522, DARK, 5)
ellipse(512, 560, 15, 19, (150, 70, 64))      # snoring mouth
ellipse(474, 516, 30, 30, (0, 0, 0))          # glasses rims (hollowed next)
ellipse(474, 516, 24, 24, SKIN)
ellipse(550, 516, 30, 30, (0, 0, 0))
ellipse(550, 516, 24, 24, SKIN)
line(462, 522, 500, 530, DARK, 5)
line(524, 530, 562, 522, DARK, 5)
# a party hat someone perched on him; he has not noticed
tri(548, 452, 612, 428, 612, 330, RED)
ellipse(614, 326, 17, 17, GOLD)
# one hopeful party blower unrolled toward him; still no reaction
line(724, 560, 648, 600, GOLD, 7)
ellipse(644, 602, 14, 10, RED)

# floating Zzz, growing as they drift up
zzz(636, 470, 16, NAVY)
zzz(688, 404, 24, NAVY)
zzz(756, 320, 34, NAVY)

# birthday cake on a side table in front, candles lit, untouched
rect(452, 884, 572, 900, BROWN)
rect(500, 900, 524, 964, BROWN)
rect(428, 812, 596, 884, WHITE)
rect(428, 812, 596, 838, PINK)
rect(452, 756, 572, 814, (255, 240, 220))
rect(452, 756, 572, 778, RED)
for cx in (478, 512, 546):
    rect(cx - 4, 716, cx + 4, 758, TEAL)
    ellipse(cx, 702, 9, 15, GOLD)
    ellipse(cx, 706, 4, 8, (255, 240, 180))
for cx in (452, 488, 524, 560):               # cherries
    ellipse(cx, 826, 11, 11, RED)

# confetti in the air
import random
random.seed(7)
for _ in range(90):
    x, y = random.randrange(30, 994), random.randrange(140, 700)
    if 380 < x < 644 and 400 < y < 900:
        continue
    rect(x, y, x + 12, y + 5, cols[random.randrange(5)])


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def main():
    os.makedirs("/output", exist_ok=True)
    data = png_bytes()
    assert len(data) <= 1024 * 1024
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
