import math, os, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def put(x, y, c):
    x, y = int(x), int(y)
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, int(y0)), min(H, int(y1))):
        for x in range(max(0, int(x0)), min(W, int(x1))):
            put(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            rect(cx - dx, y, cx + dx, y + 1, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def ring(cx, cy, rx, ry, thick, c):
    for a in range(720):
        t = a * math.pi / 360
        circle(cx + rx * math.cos(t), cy + ry * math.sin(t), thick, c)

def line(x0, y0, x1, y1, thick, c):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0)))
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, thick, c)

def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i + 1], y + 1, c)

def arc(cx, cy, rx, ry, a0, a1, thick, c):
    steps = 90
    prev = None
    for i in range(steps + 1):
        t = a0 + (a1 - a0) * i / steps
        p = (cx + rx * math.cos(t), cy + ry * math.sin(t))
        if prev:
            line(prev[0], prev[1], p[0], p[1], thick, c)
        prev = p

# --- room: warm wall, crooked picture, wooden counter ---
for y in range(650):
    t = y / 650
    rect(0, y, W, y + 1, (int(246 - 28 * t), int(226 - 30 * t), int(190 - 34 * t)))
rect(0, 650, W, H, (154, 102, 66))
for i, y in enumerate(range(650, H, 62)):
    rect(0, y, W, y + 5, (116, 72, 44))
    for x in range((i * 173) % 300, W, 300):
        rect(x, y, x + 5, y + 62, (126, 80, 50))
rect(0, 632, W, 654, (255, 244, 214))
# window with morning light, left
rect(66, 84, 330, 420, (112, 78, 54))
rect(88, 106, 308, 398, (174, 220, 232))
circle(250, 168, 42, (255, 214, 92))
ellipse(150, 330, 95, 42, (128, 190, 132))
ellipse(268, 352, 82, 38, (102, 172, 118))
rect(190, 106, 206, 398, (112, 78, 54))
rect(88, 242, 308, 258, (112, 78, 54))
# crooked framed fish picture, right (collateral damage)
poly([(700, 96), (934, 132), (902, 336), (668, 300)], (96, 64, 44))
poly([(724, 124), (906, 152), (882, 308), (698, 278)], (250, 240, 216))
ellipse(798, 218, 58, 30, (232, 126, 74))
poly([(850, 218), (892, 188), (890, 252)], (232, 126, 74))
circle(772, 210, 7, (45, 38, 34))
arc(742, 226, 20, 14, 0.4, 2.6, 4, (160, 78, 48))
# rug
ellipse(500, 918, 430, 92, (176, 76, 70))
ellipse(500, 918, 378, 74, (214, 118, 96))
ellipse(500, 918, 316, 56, (238, 176, 132))

# --- coffee spill spreading from the mug toward the cat ---
coffee, coffee_hi = (74, 42, 26), (116, 72, 40)
ellipse(742, 884, 238, 58, coffee)
ellipse(640, 862, 168, 44, coffee)
ellipse(560, 896, 128, 34, coffee)
ellipse(806, 848, 118, 32, coffee)
ellipse(690, 872, 150, 30, coffee_hi)
for cx, cy, r in [(486, 842, 17), (522, 932, 13), (918, 922, 20), (954, 856, 12), (610, 946, 15)]:
    ellipse(cx, cy, r * 1.7, r * 0.62, coffee)
# incriminating paw-print trail from spill to cat
def paw(cx, cy, s, c):
    ellipse(cx, cy, 17 * s, 13 * s, c)
    for dx, dy in [(-20, -13), (-7, -19), (7, -19), (20, -13)]:
        ellipse(cx + dx * s, cy + dy * s, 7 * s, 9 * s, c)
paw(612, 838, 0.9, coffee)
paw(556, 884, 0.85, coffee)
paw(512, 842, 0.8, coffee)

# --- tipped-over red mug on its side, mouth toward the spill ---
ellipse(828, 902, 150, 30, (96, 58, 38))          # shadow
poly([(742, 742), (918, 700), (946, 842), (770, 884)], (198, 52, 48))
poly([(742, 742), (918, 700), (928, 756), (754, 800)], (224, 82, 72))
poly([(760, 828), (938, 786), (946, 842), (770, 884)], (158, 36, 38))
ellipse(756, 812, 34, 72, (250, 238, 222))        # mug mouth rim
ellipse(752, 812, 24, 58, (58, 32, 22))           # dark coffee inside
ellipse(744, 796, 10, 26, (122, 78, 44))
arc(930, 772, 58, 66, -1.25, 1.25, 15, (198, 52, 48))   # handle
arc(930, 772, 58, 66, -1.25, 1.25, 6, (238, 120, 104))
poly([(782, 762), (852, 746), (858, 776), (788, 792)], (255, 240, 220))  # stripe
circle(820, 812, 17, (255, 240, 220))
line(806, 824, 834, 824, 5, (198, 52, 48))        # tiny heart-ish mark base
poly([(820, 800), (838, 820), (820, 838), (802, 820)], (255, 240, 220))

# --- the cat: sitting very calmly, very neatly, nowhere near it ---
fur, fur_dark, cream = (238, 158, 76), (196, 108, 48), (255, 238, 214)
ellipse(408, 896, 218, 42, (96, 58, 38))          # shadow
# tail curling around the front, striped, tip dipped in coffee
arc(408, 806, 212, 118, 0.15, 2.85, 34, fur)
arc(408, 792, 212, 118, 0.35, 2.65, 10, (250, 182, 104))
for a in (0.55, 1.05, 1.55, 2.05, 2.5):
    x, y = 408 + 212 * math.cos(a), 806 + 118 * math.sin(a)
    line(x - 12, y - 22, x + 12, y + 22, 9, fur_dark)
ellipse(610, 852, 34, 26, coffee)                 # coffee-dipped tail tip
# haunches and body
ellipse(292, 792, 104, 128, fur)
ellipse(524, 792, 104, 128, fur)
ellipse(408, 742, 168, 196, fur)
ellipse(408, 786, 104, 142, cream)                # chest bib
for x, y in [(262, 730), (252, 790), (554, 730), (564, 790)]:
    line(x - 22, y, x + 22, y + 10, 8, fur_dark)   # haunch stripes
paw(408, 756, 1.15, coffee)                       # paw print stamped on chest
# front legs placed with suspicious precision
for x in (356, 460):
    rect(x - 30, 764, x + 30, 896, fur)
    ellipse(x, 898, 46, 26, fur)
    line(x - 16, 884, x - 16, 908, 4, fur_dark)
    line(x + 14, 884, x + 14, 908, 4, fur_dark)
ellipse(460, 900, 40, 20, coffee)                 # one paw is coffee-brown
ellipse(356, 900, 40, 20, cream)
# head
poly([(292, 372), (316, 214), (404, 316)], fur)   # ears
poly([(524, 372), (500, 214), (412, 316)], fur)
poly([(316, 340), (330, 258), (380, 322)], (248, 168, 168))
poly([(500, 340), (486, 258), (436, 322)], (248, 168, 168))
circle(408, 442, 158, fur)
ellipse(408, 512, 104, 76, cream)                 # muzzle
for dx in (-58, -20, 20, 58):                     # forehead stripes
    line(408 + dx, 300, 408 + dx * 0.8, 352, 9, fur_dark)
ellipse(288, 492, 34, 20, (250, 176, 160))        # blush
ellipse(528, 492, 34, 20, (250, 176, 160))
circle(540, 452, 9, coffee)                       # coffee freckle on cheek
circle(558, 478, 6, coffee)
# huge innocent eyes, gazing up and away from the mug
for cx in (344, 472):
    ellipse(cx, 438, 40, 48, (255, 252, 244))
    circle(cx - 13, 420, 21, (52, 96, 62))
    circle(cx - 13, 420, 12, (28, 24, 22))
    circle(cx - 20, 412, 6, (255, 255, 255))
    circle(cx - 4, 432, 4, (255, 255, 255))
arc(344, 376, 42, 20, 3.35, 5.9, 7, fur_dark)     # raised brows
arc(472, 376, 42, 20, 3.35, 5.9, 7, fur_dark)
poly([(392, 496), (424, 496), (408, 516)], (226, 110, 118))   # nose
arc(384, 516, 24, 16, 0.2, 2.7, 5, (120, 70, 52))             # tiny flat mouth
arc(432, 516, 24, 16, 0.45, 2.95, 5, (120, 70, 52))
for side in (-1, 1):                              # whiskers
    for dy, tilt in [(-14, -22), (2, 0), (18, 22)]:
        line(408 + side * 62, 500 + dy, 408 + side * 196, 500 + dy + tilt, 4, (255, 250, 238))
# a slightly crooked halo, for emphasis
ring(408, 238, 104, 30, 11, (250, 196, 64))
ring(408, 238, 104, 30, 5, (255, 226, 130))
for cx, cy in [(300, 196), (516, 196), (408, 168)]:
    line(cx - 16, cy, cx + 16, cy, 5, (250, 210, 92))
    line(cx, cy - 16, cx, cy + 16, 5, (250, 210, 92))

def save_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

os.makedirs("/output", exist_ok=True)
save_png("/output/entry.png")
