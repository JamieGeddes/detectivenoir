"""Draw every printed item in the game. Run: uv run --with pillow --with numpy tools/make_decals.py"""
import math, pathlib, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / "assets/decals"
rnd = random.Random(3)
nrng = np.random.default_rng(3)
LIME, TYPE, JOS = "Limelight-Regular", "SpecialElite-Regular", "JosefinSans"
INK, CREAM, GOLD, RED, NAVY = "#231a12", "#e9dcbc", "#c9a24b", "#8c1f1c", "#141c33"


def font(n, s, w=None):
    f = ImageFont.truetype(str(R / f"assets/fonts/{n}.ttf"), s)
    if n == JOS:
        f.set_variation_by_axes([w or 500])
    return f

def noise(w, h, cells, amp):
    n = Image.fromarray((nrng.random((cells, cells)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
    return (np.asarray(n, float) / 255 - .5) * amp

def age(im, amount=1.0, edge=True):
    """Foxing, fading and soft creases."""
    a = np.asarray(im.convert("RGB"), float)
    h, w = a.shape[:2]
    n = noise(w, h, 6, 26) + noise(w, h, 24, 14) + noise(w, h, 160, 9)
    a += (n * amount)[..., None] * np.array([1, .95, .8])
    if edge:
        y, x = np.mgrid[0:h, 0:w]
        d = np.minimum(np.minimum(x, w - x) / w, np.minimum(y, h - y) / h)
        a *= (1 - .3 * amount * np.exp(-d * 22))[..., None] ** np.array([.8, 1, 1.4])
    return Image.fromarray(a.clip(0, 255).astype("uint8"))

def T(d, xy, s, f, fill=INK, a="mm", **k):
    d.text(xy, s, font=f, fill=fill, anchor=a, **k)

def fit(d, cx, y, s, n, w, fill, mx=400, wt=None):
    size = mx
    while d.textlength(s, font=font(n, size, wt)) > w:
        size -= 3
    T(d, (cx, y), s, font(n, size, wt), fill)
    return size

def star(d, x, y, r, fill, n=5, k=.42, rot=-90):
    d.polygon([(x + (r if i % 2 == 0 else r * k) * math.cos(math.radians(rot + i * 180 / n)), y + (r if i % 2 == 0 else r * k) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)], fill=fill)

def new(w, h, c=CREAM):
    im = Image.new("RGB", (w, h), c)
    return im, ImageDraw.Draw(im)

def save(im, n):
    im.save(OUT / f"{n}.png", optimize=True)

def para(d, x, y, lines, f, lh, fill=INK, a="lm"):
    for i, l in enumerate(lines):
        T(d, (x, y + i * lh), l, f, fill, a)

def fake(d, x, y, w, h, lh=11, c="#4a3d30"):
    while h > lh:
        d.line((x, y, x + w * (rnd.uniform(.4, .8) if h < 2 * lh else 1), y), fill=c, width=3)
        y += lh; h -= lh

def suit(d, k, x, y, s, fill):
    if k == "diamond":
        d.polygon([(x, y - s), (x + s * .72, y), (x, y + s), (x - s * .72, y)], fill=fill)
    if k in ("heart", "spade"):
        g = 1 if k == "heart" else -1
        for q in (-1, 1):
            d.ellipse((x + q * s * .45 - s * .48, y - g * s * .35 - s * .48, x + q * s * .45 + s * .48, y - g * s * .35 + s * .48), fill=fill)
        d.polygon([(x - s * .88, y - g * s * .12), (x + s * .88, y - g * s * .12), (x, y + g * s)], fill=fill)
    if k == "club":
        for px, py in ((0, -.5), (-.48, .18), (.48, .18)):
            d.ellipse((x + px * s - s * .43, y + py * s - s * .43, x + px * s + s * .43, y + py * s + s * .43), fill=fill)
    if k in ("spade", "club"):
        d.polygon([(x, y), (x + s * .3, y + s), (x - s * .3, y + s)], fill=fill)


# ---------- office ----------
im, d = new(1024, 725, "#e6cf98")
d.rectangle((26, 26, 998, 699), outline=INK, width=4); d.rectangle((36, 36, 988, 165), fill=INK)
T(d, (512, 103), "COMET TELEGRAM", font(LIME, 84), "#e6cf98")
T(d, (60, 200), "TO: DETECTIVE QUILL, ROOM 9", font(TYPE, 34), a="lm"); T(d, (964, 200), "12 NOV 1947  9.40 PM", font(TYPE, 30), a="rm")
for i, l in enumerate(("MIDNIGHT STAR SAPPHIRE VANISHED STOP", "LIGHTS WENT OUT NINE SHARP STOP", "ONE MINUTE LATER GEM GONE STOP", "DOORS LOCKED NOBODY LEFT STOP", "COME AT ONCE")):
    y = 270 + i * 66; d.rectangle((60, y - 26, 80 + len(l) * 23, y + 28), fill="#f3e6c2"); T(d, (70, y + 3), l, font(TYPE, 42), a="lm")
T(d, (964, 640), "A. FINCH, MERIDIAN THEATRE", font(TYPE, 38), a="rm")
save(age(im), "telegram")

im, d = new(900, 1200, "#d8ccae")
fit(d, 450, 85, "The Evening Lantern", LIME, 780, INK, 90); d.line((40, 145, 860, 145), fill=INK, width=4)
T(d, (450, 168), "WEDNESDAY 12 NOVEMBER 1947   •   RAIN, THEN MORE RAIN", font(JOS, 24, 600)); d.line((40, 188, 860, 188), fill=INK, width=4)
fit(d, 450, 255, "SHOW MUST GO ON,", LIME, 800, INK, 88); fit(d, 450, 345, "SAYS THEATRE OWNER", LIME, 800, INK, 88)
T(d, (450, 412), "Meridian deep in debt, but Mr Finch promises a dazzling night", font(JOS, 27, 600))
d.rectangle((60, 450, 500, 830), fill="#54493a")
d.polygon([(90, 830), (90, 610), (280, 500), (470, 610), (470, 830)], fill="#93866c"); d.rectangle((235, 480, 325, 830), fill="#3a3126"); star(d, 280, 555, 38, "#d8ccae")
for x in range(110, 460, 44): d.rectangle((x, 700, x + 22, 800), fill="#2d251c")
T(d, (280, 852), "The Meridian, Mercury Street", font(JOS, 22, 600))
fake(d, 530, 460, 310, 370); fake(d, 60, 890, 360, 270); d.rectangle((450, 880, 850, 1160), outline=INK, width=4)
T(d, (650, 925), "ON DISPLAY TONIGHT", font(JOS, 32, 700)); fit(d, 650, 985, "THE MIDNIGHT STAR", LIME, 360, INK)
star(d, 650, 1062, 46, INK); T(d, (650, 1135), "World's bluest star sapphire", font(JOS, 24, 600))
save(age(im), "newspaper")

im, d = new(700, 1000, "#efe6cf"); T(d, (60, 80), "CASE NOTES", font(TYPE, 40), a="lm")
para(d, 60, 160, ["Lost parrot, Pier 9:", "found. It was in the", "chandelier all along.", "", "Lesson: always look up."], font(TYPE, 36), 54); save(age(im, .5), "letter")

S = 1024; im, d = new(S, S, "#eadfc4")
for i in range(60):
    a = math.radians(i * 6); r0 = 455 if i % 5 else 430
    d.line((512 + r0 * math.sin(a), 512 - r0 * math.cos(a), 512 + 475 * math.sin(a), 512 - 475 * math.cos(a)), fill=INK, width=5 if i % 5 else 14)
for i in range(1, 13):
    a = math.radians(i * 30); T(d, (512 + 360 * math.sin(a), 512 - 360 * math.cos(a)), str(i), font(LIME, 130))
T(d, (512, 690), "BELL & HOLLIS", font(JOS, 36, 600)); save(age(im, .7), "clockface")

im, d = new(1024, 512, "#3d6470")
for _ in range(17):
    x, y = rnd.uniform(0, 1024), rnd.uniform(90, 420); c = rnd.choice(["#b39a5c", "#a7854b", "#8f9a5a", "#c2ab72"])
    for _ in range(26):
        x2, y2, r = x + rnd.gauss(0, 48), y + rnd.gauss(0, 34), rnd.uniform(12, 36)
        for o in (-1024, 0, 1024): d.ellipse((x2 + o - r, y2 - r, x2 + o + r, y2 + r), fill=c)
for x in range(0, 1024, 86): d.line((x, 0, x, 512), fill="#2f4d56", width=1)
for y in range(0, 512, 64): d.line((0, y, 1024, y), fill="#2f4d56", width=1)
save(age(im.filter(ImageFilter.ModeFilter(7)), .8, False), "globe")

im, d = new(1024, 1024, "#22392f")   # deco fan wallpaper, tileable
for row in range(-1, 5):
    for col in range(-1, 5):
        cx, cy = col * 256 + (128 if row % 2 else 0), row * 256 + 256
        for r in range(124, 20, -26): d.arc((cx - r, cy - r * 1.6, cx + r, cy + r * 1.6), 180, 360, fill="#8d7a45", width=5 if r == 124 else 3)
        for k in range(-3, 4): a = math.radians(k * 24); d.line((cx, cy, cx + 118 * math.sin(a), cy - 190 * math.cos(a)), fill="#5f6040", width=3)
im = Image.fromarray((np.asarray(im, float) + (nrng.random((1024, 1024, 1)) - .5) * 14).clip(0, 255).astype("uint8")); save(im, "wallpaper")

im, d = new(1536, 1104, "#4d1418")
for k, c in ((30, "#b08a4a"), (44, "#17120f"), (100, "#b08a4a"), (110, "#4d1418"), (150, "#1d2b30"), (300, "#4d1418")): d.rectangle((k, k, 1536 - k, 1104 - k), fill=c)
for x in range(75, 1500, 60):
    for y in (72, 1032): star(d, x, y, 19, "#b08a4a", 4, .4)
for y in range(130, 1010, 60):
    for x in (72, 1464): star(d, x, y, 19, "#b08a4a", 4, .4)
for x in range(190, 1400, 75):
    for y in (225, 879): star(d, x, y, 32, "#a67c3f", 8, .5)
for y in range(300, 850, 72):
    for x in (225, 1311): star(d, x, y, 32, "#a67c3f", 8, .5)
for r, c in ((210, "#b08a4a"), (196, "#1d2b30"), (150, "#a67c3f"), (100, "#4d1418")): star(d, 768, 552, r, c, 8, .62)
a = np.asarray(im, float); a *= .86 + .28 * nrng.random((1104, 1536, 1)); a[::4] *= .84; save(Image.fromarray(a.clip(0, 255).astype("uint8")), "rug")

im = Image.fromarray((np.array([150, 108, 66]) + (nrng.random((800, 1224, 1)) - .5) * 70).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1)); d = ImageDraw.Draw(im)
def pin(x, y, w, h, c, lines, r):
    p = Image.new("RGBA", (w, h), c); q = ImageDraw.Draw(p)
    for i, l in enumerate(lines): T(q, (w / 2, 34 + i * 34), l, font(TYPE, 25), INK)
    if not lines: q.rectangle((14, 14, w - 14, h - 50), fill="#4f463b"); q.ellipse((w / 2 - 30, 40, w / 2 + 30, 110), fill="#a5967c"); q.pieslice((w / 2 - 65, 110, w / 2 + 65, 260), 180, 360, fill="#a5967c")
    p = p.rotate(r, expand=True, resample=Image.BICUBIC); im.paste(p, (x, y), p); return (x + p.width // 2, y + 16)
P = [pin(60, 60, 190, 220, "#e6dcc2", [], 5), pin(340, 90, 280, 160, "#efe3b8", ["WHO TOOK", "MRS PLUM'S", "PRIZE MARROW?"], -4), pin(700, 50, 190, 220, "#e6dcc2", [], -6), pin(960, 120, 210, 150, "#d8e0d4", ["ALIBI?", "(asleep)"], 4), pin(130, 440, 260, 180, "#e6dcc2", ["CLUES:", "one muddy", "wheelbarrow"], 3), pin(560, 420, 300, 200, "#efe3b8", ["CASE CLOSED!", "It was the goat."], -3)]
for a, b in ((0, 1), (1, 2), (2, 3), (1, 4), (4, 5), (3, 5)): d.line((*P[a], *P[b]), fill="#a3201c", width=5)
for p in P: d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), fill="#d23a30")
save(im, "corkboard")

im, d = new(1024, 730, "#efe6cd"); d.rectangle((34, 34, 990, 696), outline="#7a6330", width=8); d.rectangle((52, 52, 972, 678), outline="#7a6330", width=2)
T(d, (512, 135), "Certificate of Detection", font(LIME, 68)); T(d, (512, 235), "awarded to", font(JOS, 34)); T(d, (512, 310), "A. QUILL", font(LIME, 84))
T(d, (512, 405), "for Outstanding Noticing of Things", font(JOS, 38)); T(d, (512, 455), "and Asking Perfectly Good Questions", font(JOS, 38)); star(d, 512, 570, 68, GOLD, 12, .8); star(d, 512, 570, 34, RED); save(age(im, .6), "certificate")

im, d = new(1400, 1000, "#dccda2")
xs, ys = [0], [0]
while xs[-1] < 1400: xs.append(xs[-1] + rnd.randint(60, 130))
while ys[-1] < 1000: ys.append(ys[-1] + rnd.randint(55, 105))
for x0, x1 in zip(xs, xs[1:]):
    for y0, y1 in zip(ys, ys[1:]): d.rectangle((x0 + 7, y0 + 7, x1 - 7, y1 - 7), fill=rnd.choice(["#c6ae78", "#bfa56f", "#cfb984", "#9caa78"]))
d.line([(-20, 760), (300, 700), (620, 790), (950, 690), (1420, 750)], fill="#6f98a3", width=95, joint="curve")
d.rectangle((0, 0, 1400, 80), fill="#dccda2"); T(d, (700, 42), "CITY OF NEW ALBERY", font(LIME, 58)); d.ellipse((760, 330, 810, 380), outline=RED, width=8); T(d, (785, 300), "Meridian Theatre", font(JOS, 32, 700), RED); save(age(im), "citymap")

# ---------- theatre print ----------
im, d = new(1000, 1500, NAVY)
for i in range(36):
    if i % 2: a = i * 10; d.pieslice((-900, -500, 1900, 2300), a, a + 10, fill="#1c2748")
d.ellipse((190, 380, 810, 1000), fill="#efe2b4"); d.ellipse((330, 330, 900, 900), fill=NAVY)
star(d, 610, 640, 190, "#4f86d8"); star(d, 610, 640, 95, "#bcd8ff")
for _ in range(60): star(d, rnd.uniform(60, 940), rnd.uniform(330, 1050), rnd.uniform(4, 13), GOLD, 4, .3)
d.rectangle((30, 30, 970, 1470), outline=GOLD, width=10); d.rectangle((50, 50, 950, 1450), outline=GOLD, width=3)
T(d, (500, 115), "THE MERIDIAN THEATRE presents", font(JOS, 50, 600), CREAM); fit(d, 500, 220, "MOONLIGHT REVUE", LIME, 840, GOLD)
T(d, (500, 1085), "starring VIVIENNE VALE", font(LIME, 62), CREAM); T(d, (500, 1160), "and the world-famous MIDNIGHT STAR", font(JOS, 46, 500), CREAM)
T(d, (500, 1265), "Curtain up at 8 o'clock", font(LIME, 70), GOLD); T(d, (500, 1370), "24 MERCURY STREET", font(JOS, 58, 700), CREAM); save(age(im, .5, False), "poster_show")

im, d = new(1000, 1500, "#6e1518")
for i in range(36):
    if i % 2: a = i * 10; d.pieslice((-900, -650, 1900, 2150), a, a + 10, fill="#851d1d")
d.rectangle((30, 30, 970, 1470), outline=GOLD, width=10); fit(d, 500, 140, "THE GREAT ZOLTAN", LIME, 860, GOLD); T(d, (500, 235), "Master of the Vanishing Cabinet", font(JOS, 52, 600), CREAM)
d.rectangle((385, 330, 615, 600), fill="#120d0d"); d.ellipse((290, 560, 710, 640), fill="#120d0d"); d.rectangle((385, 530, 615, 566), fill=GOLD)
d.ellipse((400, 590, 600, 850), fill="#e2b58e"); d.ellipse((290, 555, 710, 625), fill="#120d0d")
for q in (-1, 1):
    d.ellipse((500 + q * 48 - 15, 680, 500 + q * 48 + 15, 706), fill=INK); d.arc((500 + q * 48 - 34, 640, 500 + q * 48 + 34, 700), 200, 340, fill=INK, width=9); d.arc((500 + q * 45 - 50, 715, 500 + q * 45 + 50, 790), 20 if q > 0 else 60, 120 if q > 0 else 160, fill=INK, width=13)
d.polygon([(465, 835), (535, 835), (500, 920)], fill=INK); d.pieslice((180, 830, 820, 1500), 180, 360, fill="#120d0d"); d.polygon([(430, 850), (570, 850), (500, 1010)], fill=CREAM)
d.rectangle((0, 1080, 1000, 1500), fill="#6e1518"); d.rectangle((30, 30, 970, 1470), outline=GOLD, width=10)
T(d, (500, 1125), '"Love comes first, and luck comes second,', font(JOS, 42, 600), CREAM); T(d, (500, 1180), 'riches third, or so I reckoned.', font(JOS, 42, 600), CREAM); T(d, (500, 1235), 'Last of all, pick up your spade', font(JOS, 42, 600), CREAM); T(d, (500, 1290), 'and dig for treasure in the shade!"', font(JOS, 42, 600), CREAM)
T(d, (500, 1390), "TWICE NIGHTLY", font(LIME, 64), GOLD); save(age(im, .5, False), "poster_zoltan")

im, d = new(1024, 1024, "#5a1216")   # auditorium carpet, tileable
for r in range(3):
    for c in range(3):
        x, y = c * 512 + (0 if r % 2 == 0 else 256), r * 512
        for k, col in ((190, "#9b7738"), (176, "#33101a"), (120, "#9b7738"), (108, "#5a1216"), (60, "#b98f45")): star(d, x, y, k, col, 8, .72)
for x in range(0, 1025, 256): d.line((x, 0, x, 1024), fill="#7a5a2c", width=3)
a = np.asarray(im, float) * (.82 + .36 * nrng.random((1024, 1024, 1))); save(Image.fromarray(a.clip(0, 255).astype("uint8")), "carpet_deco")

W, H = 2048, 1024   # painted moonlit backdrop
y, x = np.mgrid[0:H, 0:W]; t = (y / H)[..., None]; a = np.array([14, 20, 54]) * (1 - t) + np.array([74, 82, 138]) * t
g = np.exp(-(((x - 1450) / 420) ** 2 + ((y - 300) / 420) ** 2))[..., None]; a = a + g * np.array([90, 96, 110]); a += (noise(W, H, 40, 10) + noise(W, H, 200, 10))[..., None]
im = Image.fromarray(a.clip(0, 255).astype("uint8")); d = ImageDraw.Draw(im)
for _ in range(260): star(d, rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(1.5, 6), "#e6e2c8", 4, .35)
for k, col in ((0, "#39406f"), (1, "#252b52"), (2, "#14183a")):
    x = -20
    while x < W:
        w, h = rnd.randint(60, 170), rnd.randint(130, 430) - k * 60; d.rectangle((x, H - h, x + w, H), fill=col)
        if rnd.random() < .3: d.polygon([(x + w * .3, H - h), (x + w / 2, H - h - 90), (x + w * .7, H - h)], fill=col)
        for wx in range(x + 12, x + w - 14, 24):
            for wy in range(H - h + 16, H - 10, 34):
                if rnd.random() < .33: d.rectangle((wx, wy, wx + 10, wy + 17), fill=rnd.choice(["#e4bd62", "#c99a47", "#f0d68c"]))
        x += w + rnd.randint(-10, 25)
save(im, "backdrop")

# ---------- backstage ----------
im, d = new(800, 1100, "#ece2c6"); T(d, (400, 80), "CREW CALL SHEET", font(TYPE, 58)); d.line((50, 120, 750, 120), fill=INK, width=4)
para(d, 60, 185, ["7.30  Tea and buns", "8.00  Curtain up", "8.40  Zoltan practises", "      in the cabinet", "8.50  Zoltan STUCK", "      in the cabinet", "9.00  LIGHTS OUT!", "9.01  Lights back on", "9.20  Zoltan let out.", "      Very hungry."], font(TYPE, 46), 80); T(d, (60, 1030), "Signed: the whole crew", font(TYPE, 34), a="lm"); save(age(im, .7), "callsheet")

im, d = new(900, 1200, "#e8e2cc"); d.rectangle((28, 28, 872, 1172), outline="#355a44", width=12); T(d, (450, 120), "ALBION & BLOOM", font(LIME, 78), "#355a44"); T(d, (450, 190), "INSURANCE COMPANY", font(JOS, 44, 600), "#355a44")
para(d, 80, 300, ["ITEM:   The Midnight Star", "        (one star sapphire)", "", "If this gem should be STOLEN", "we will pay the full sum of", "", "", "", "to:  Mr AUGUSTUS FINCH", "", "Policy begins: 5 Nov 1947"], font(TYPE, 43), 64); T(d, (450, 650), "£50,000", font(LIME, 130), RED); star(d, 720, 1060, 72, RED, 14, .85); T(d, (720, 1060), "PAID", font(JOS, 32, 700), CREAM); save(age(im, .6), "policy")

im, d = new(900, 1200, "#e9dccb"); T(d, (450, 110), "New Albery Bank", font(LIME, 80)); d.line((60, 170, 840, 170), fill=INK, width=4)
para(d, 80, 270, ["Dear Mr Finch,", "", "The Meridian Theatre owes", "this bank £48,000.", "", "Unless it is paid by the", "30th of November, the", "theatre must close.", "", "We are sorry. We rather", "liked the pantomime."], font(TYPE, 46), 68)
o = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(o); q.rectangle((180, 1030, 720, 1160), outline=(165, 30, 25, 220), width=12); T(q, (450, 1099), "FINAL NOTICE", font(JOS, 78, 700), (165, 30, 25, 220)); o = o.rotate(5, center=(450, 1095), resample=Image.BICUBIC); im.paste(o, (0, 0), o); save(age(im, .7), "notice")

def portrait(n, bg, skin, hair, cloth, kind):
    im, d = new(800, 1000, bg)
    d.ellipse((150, 100, 650, 800), fill=tuple(min(255, int(c * 1.35)) for c in Image.new("RGB", (1, 1), bg).getpixel((0, 0))))
    d.pieslice((90, 690, 710, 1400), 180, 360, fill=cloth); d.rectangle((345, 590, 455, 740), fill=skin); d.ellipse((265, 280, 535, 650), fill=skin)
    if kind == "finch":
        d.pieslice((250, 230, 550, 560), 195, 345, fill=hair); d.ellipse((290, 250, 510, 420), fill=skin); d.polygon([(330, 730), (470, 730), (400, 900)], fill="#e8e0d0"); d.polygon([(400, 750), (345, 715), (345, 790)], fill="#5b1518"); d.polygon([(400, 750), (455, 715), (455, 790)], fill="#5b1518")
        for q in (-1, 1): d.chord((400 + q * 48 - 58, 525, 400 + q * 48 + 58, 595), 180, 360, fill=hair)
    else:
        d.pieslice((215, 210, 585, 640), 150, 390, fill=hair); d.ellipse((285, 320, 515, 650), fill=skin); d.ellipse((490, 420, 600, 650), fill=hair); d.ellipse((205, 420, 310, 650), fill=hair); d.ellipse((365, 575, 435, 605), fill="#9c1f27"); star(d, 520, 330, 40, GOLD)
        d.arc((320, 640, 480, 800), 20, 160, fill="#e8dfc4", width=10)
    for q in (-1, 1): d.ellipse((400 + q * 58 - 17, 445, 400 + q * 58 + 17, 468), fill=INK); d.arc((400 + q * 58 - 36, 408, 400 + q * 58 + 36, 460), 200, 340, fill=hair, width=9)
    d.line([(400, 470), (388, 535), (412, 538)], fill="#8c5f45", width=6)
    im = im.filter(ImageFilter.GaussianBlur(5)); save(age(im, 1.1), n)
portrait("portrait_finch", "#3a3020", "#d6a584", "#8f8a82", "#17171c", "finch"); portrait("portrait_vivienne", "#23304a", "#e0ad8a", "#5b2614", "#1f4a56", "viv")

im, d = new(1024, 768, "#ede5cf"); T(d, (512, 70), "SAFE REMINDER", font(TYPE, 58)); para(d, 512, 220, ["1. The hour the curtain goes up", "2. Our house number on Mercury Street", "3. The number on the star's door"], font(TYPE, 40), 110, a="mm"); T(d, (512, 660), "(Do NOT leave this lying around. A.F.)", font(TYPE, 34), RED); save(age(im, .6), "safenote")

im, d = new(512, 200, "#e9dcbc"); T(d, (256, 60), "WATCH, 14ct", font(TYPE, 40)); T(d, (256, 105), "engraved A.F.", font(TYPE, 36)); T(d, (256, 155), "sold 3 Nov", font(TYPE, 36), RED); save(age(im, .5), "watchtag")
im, d = new(512, 128, "#120d0a"); T(d, (256, 40), "KC  550  700  900  1200", font(JOS, 24, 600), "#ffcf73"); d.line((30, 80, 482, 80), fill="#ffcf73", width=4); d.line((300, 60, 300, 104), fill="#ff5030", width=6); save(im, "dial")
im, d = new(1024, 1024, "#efe6cf"); star(d, 512, 512, 500, "#cbb27a", 16, .9); T(d, (512, 420), "LIGHTING PLOT", font(TYPE, 78))
para(d, 512, 540, ["Red + Green = Sunshine", "Green + Blue = Sea", "Red + Blue = Moondust!"], font(TYPE, 58), 90, a="mm"); save(age(im, .5), "lightplot")

# ---------- The Clockwork Nightingale: aboard the Northern Comet ----------
BLUE = "#1c3557"
def comet(d, x, y, s, fill):
    star(d, x, y, s, fill)
    for k in (-1, 0, 1): d.polygon([(x - s * .5, y + k * s * .3 - s * .1), (x - s * 3.4, y + k * s * .55), (x - s * .5, y + k * s * .3 + s * .1)], fill=fill)
def punch(d, k, x, y, s, fill):
    """The four ticket punches. The moon is a crescent."""
    if k == "star": star(d, x, y, s, fill)
    if k == "heart": suit(d, "heart", x, y, s * .85, fill)
    if k == "moon":
        out = [(x + s * math.cos(a), y + s * math.sin(a)) for a in [math.pi - 2.2 + 4.4 * i / 40 for i in range(41)]]
        inn = [(x + s * .42 + s * .81 * math.cos(a), y + s * .81 * math.sin(a)) for a in [math.pi + 2.2 - 4.4 * i / 40 for i in range(41)]]
        d.polygon(out + inn, fill=fill)
    if k == "bell":
        d.polygon([(x + a * s, y + b * s) for a, b in ((-.95, .6), (-.6, .3), (-.55, -.3), (-.3, -.75), (0, -.9), (.3, -.75), (.55, -.3), (.6, .3), (.95, .6))], fill=fill); d.ellipse((x - s * .2, y + s * .55, x + s * .2, y + s * .95), fill=fill)
def little_bird(d, x, y, s, c, eye=CREAM):
    d.ellipse((x - s, y - s * .55, x + s * .7, y + s * .65), fill=c); d.ellipse((x + s * .2, y - s * .95, x + s, y - s * .15), fill=c); d.polygon([(x + s * .95, y - s * .65), (x + s * 1.35, y - s * .5), (x + s * .93, y - s * .4)], fill=c)
    d.polygon([(x - s * .8, y - s * .2), (x - s * 1.8, y - s * .55), (x - s * 1.65, y - s * .1), (x - s * .8, y + s * .3)], fill=c); d.ellipse((x + s * .6, y - s * .68, x + s * .72, y - s * .56), fill=eye)
    for q in (-.1, .2): d.line((x + q * s, y + s * .6, x + q * s, y + s * 1.05), fill=c, width=max(2, int(s * .07)))

im, d = new(1024, 1024, "#1b2740")   # coach carpet, tileable
for r in range(5):
    for c in range(5):
        x, y = c * 256, r * 256
        star(d, x, y, 74, "#8a6d3a", 8, .5); star(d, x, y, 56, "#1b2740", 8, .5); star(d, x, y, 30, "#a8863f", 4, .35); star(d, x + 128, y + 128, 40, "#6d2430", 4, .5)
for k in range(-4, 9): d.line((k * 256 - 128, 0, k * 256 + 896, 1024), fill="#33425f", width=4); d.line((k * 256 + 128, 0, k * 256 - 896, 1024), fill="#33425f", width=4)
a = np.asarray(im, float) * (.82 + .36 * nrng.random((1024, 1024, 1))); save(Image.fromarray(a.clip(0, 255).astype("uint8")), "carpet_train")

def ticket(kind, torn):
    im, d = new(1000, 540, "#b9c9b2"); d.rectangle((24, 24, 976, 516), outline=BLUE, width=6); d.rectangle((24, 24, 976, 120), fill=BLUE)
    T(d, (60, 74), "NORTHERN COMET", font(LIME, 60), "#b9c9b2", "lm"); comet(d, 900, 72, 26, GOLD)
    T(d, (60, 180), "SLEEPING CAR", font(TYPE, 46), a="lm"); T(d, (60, 250), "New Albery to Frostwick", font(TYPE, 38), a="lm")
    T(d, (60, 320), "22 DEC 1947" if torn else "22 DEC 1947     CABIN 1", font(TYPE, 38), a="lm"); T(d, (60, 440), "Keep this ticket safe", font(JOS, 32, 600), BLUE, "lm")
    d.ellipse((730, 210, 930, 410), outline="#8fa58a", width=4); punch(d, kind, 830, 310, 66, "#14110e")
    return im
save(age(ticket("star", False), .5), "ticket_quill")
im = age(ticket("moon", True), .7); edge = [(430, 0)] + [(430 + rnd.randint(-26, 26), y) for y in range(20, 540, 24)] + [(430, 540)]; m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(edge + [(1000, 540), (1000, 0)], fill=255)
bg = Image.new("RGB", im.size, "#2a211a"); bg.paste(im, (0, 0), m); save(bg.crop((390, 0, 1000, 540)).resize((915, 810), Image.LANCZOS).crop((0, 0, 915, 810)), "ticket")

im, d = new(900, 1200, "#ece2c6"); T(d, (450, 90), "DRIVER'S LOG", font(LIME, 84)); T(d, (450, 160), "Northern Comet, 22 December 1947", font(TYPE, 36)); d.line((60, 200, 840, 200), fill=INK, width=4)
for i, (t, *ls) in enumerate((("9.00", "Left New Albery, on time."), ("10.15", "Tolling. Snow getting heavy."), ("10.50", "Mr Pike came up to the cab", "to help watch the line."), ("11.10", "Harrow Bank. Can't see a thing!"), ("11.20", "BUMP! Stuck in a snowdrift.", "Mr Pike fell in the coal."), ("11.25", "Mr Pike gone back to help.", "I'm off to the signal box."))):
    y = 265 + i * 142; T(d, (60, y), t, font(TYPE, 44), RED if t == "11.20" else INK, "lm"); para(d, 235, y, ls, font(TYPE, 36), 52, RED if t == "11.20" else INK); d.line((60, y + 92, 840, y + 92), fill="#b9a988", width=2)
T(d, (840, 1140), "A. Brindle, driver", font(TYPE, 36), a="rm"); save(age(im, .8), "driverlog")

im, d = new(620, 1240, "#efe6cf"); T(d, (310, 70), "BELL RECORDER", font(JOS, 48, 700)); T(d, (310, 122), "Northern Comet, 22 Dec", font(TYPE, 32)); d.line((40, 160, 580, 160), fill=INK, width=4)
for i, (t, l, c) in enumerate((("9.30", "Van locked", INK), ("10.25", "VAN DOOR OPEN", INK), ("", "(Pike, sweeping)", "#6a5a44"), ("10.32", "VAN DOOR SHUT", INK), ("10.58", "Cabin 3 bell", BLUE), ("11.00", "VAN DOOR OPEN", RED), ("11.02", "Cabin 3 bell", BLUE), ("11.06", "VAN DOOR SHUT", RED), ("11.20", "ALL BELLS!", INK))):
    y = 225 + i * 104; T(d, (50, y), t, font(TYPE, 44), c, "lm"); T(d, (205, y), l, font(TYPE, 40), c, "lm")
for y in range(30, 1230, 46): d.ellipse((8, y, 24, y + 16), fill="#2a211a"); d.ellipse((596, y, 612, y + 16), fill="#2a211a")
T(d, (310, 1185), "Bell in cabin 3: COCOA", font(TYPE, 34), BLUE); save(age(im, .5), "strip")

im, d = new(900, 1240, "#ece2c6"); T(d, (450, 85), "TICKET PUNCHES", font(TYPE, 62)); d.line((60, 135, 840, 135), fill=INK, width=4)
for i, k in enumerate(("star", "heart", "moon", "bell")): punch(d, k, 165 + i * 190, 235, 58, INK)
para(d, 60, 370, ["Four passengers, four", "shapes, one each.", "", "The star went to the", "detective. Seemed right.", "", "The Professor got neither", "the moon nor the heart.", "", "Miss Lark would not have", "the bell. Said it was out", "of tune.", "", "Lady Blythe told me that", "hearts are soppy."], font(TYPE, 46), 55); T(d, (840, 1185), "B. Pike", font(TYPE, 40), a="rm"); save(age(im, .7), "punchlist")

S = 1024; im, d = new(S, S, "#33251b"); d.ellipse((20, 20, 1004, 1004), fill="#5b3a22"); d.ellipse((62, 62, 962, 962), fill="#eadfc4")
for i in range(60):
    a = math.radians(i * 6); r0 = 400 if i % 5 else 380; d.line((512 + r0 * math.sin(a), 512 - r0 * math.cos(a), 512 + 420 * math.sin(a), 512 - 420 * math.cos(a)), fill=INK, width=5 if i % 5 else 13)
for i in range(1, 13): a = math.radians(i * 30); T(d, (512 + 318 * math.sin(a), 512 - 318 * math.cos(a)), str(i), font(LIME, 112))
T(d, (512, 640), "NORTHERN COMET", font(JOS, 34, 600))
for deg, ln, w in ((350, 210, 26), (240, 345, 15)):
    a = math.radians(deg); u = (math.sin(a), -math.cos(a)); v = (-u[1], u[0]); d.polygon([(512 - u[0] * 50 + v[0] * w, 512 - u[1] * 50 + v[1] * w), (512 + u[0] * ln, 512 + u[1] * ln), (512 - u[0] * 50 - v[0] * w, 512 - u[1] * 50 - v[1] * w)], fill="#14110e")
d.ellipse((488, 488, 536, 536), fill=GOLD); save(age(im, .6, False), "stoppedclock")

im, d = new(1000, 1240, "#efe6cf"); T(d, (500, 85), "The Nightingale's Song", font(LIME, 72)); T(d, (500, 150), "Play these five notes and it will answer", font(JOS, 38, 600))
for s in range(5): d.line((90, 300 + s * 40, 910, 300 + s * 40), fill=INK, width=4)
d.arc((110, 290, 190, 480), 60, 330, fill=INK, width=9); d.line((158, 262, 158, 510), fill=INK, width=8); d.ellipse((132, 500, 162, 526), fill=INK)
for i, (n, st) in enumerate((("G", 2), ("E", 0), ("C", -2), ("D", -1), ("A", 3))):
    x, y = 290 + i * 135, 460 - st * 20
    if st == -2: d.line((x - 42, y, x + 42, y), fill=INK, width=4)
    d.ellipse((x - 27, y - 19, x + 27, y + 19), fill=INK); d.line((x + 24, y, x + 24, y - 135), fill=INK, width=6); T(d, (x, 580), n, font(LIME, 74), RED)
little_bird(d, 480, 760, 86, "#8a6a30", CREAM)
lb = Image.new("RGB", (720, 270), "#d9d2bc"); q = ImageDraw.Draw(lb); q.rectangle((8, 8, 712, 262), outline=BLUE, width=6); T(q, (360, 58), "ALBERY MUSEUM", font(JOS, 40, 700), BLUE); T(q, (360, 125), "The Clockwork Nightingale, 1898", font(TYPE, 36)); T(q, (360, 200), "Maker unknown", font(LIME, 56), RED)
lb = lb.convert("RGBA").rotate(-3, expand=True, resample=Image.BICUBIC); im.paste(lb, (140, 905), lb); d.ellipse((488, 905, 518, 935), fill="#c03028"); save(age(im, .5), "score")

im, d = new(900, 1200, "#efe6cf"); T(d, (450, 80), "Tunes I Have Heard", font(LIME, 68)); T(d, (450, 140), "Clara Lark", font(JOS, 40, 600))
for r, (t, w) in enumerate((("The dining car door, squeaking", "9.30, C sharp"), ("Wheels over the bridge", "10.05, a sort of waltz"), ("The Professor, SNORING,", "through the wall. 11.00. B flat!"))):
    y = 230 + r * 310
    for s in range(5): d.line((70, y + s * 24, 830, y + s * 24), fill=INK, width=3)
    for i in range(9):
        x, h = 130 + i * 78, (rnd.randint(0, 8) if r < 2 else [6, 6, 5, 3, 1, 0, 0, 3, 6][i]) * 12; d.ellipse((x - 16, y + h - 11, x + 16, y + h + 11), fill=INK); d.line((x + 14, y + h, x + 14, y + h - 70), fill=INK, width=4)
    T(d, (70, y + 150), t, font(TYPE, 38), RED if r == 2 else INK, "lm"); T(d, (70, y + 198), w, font(TYPE, 38), RED if r == 2 else INK, "lm")
save(age(im, .5), "musicbook")

im, d = new(900, 1240, "#4a2a5e"); d.rectangle((28, 28, 872, 1212), outline=GOLD, width=8); T(d, (450, 110), "FROSTWICK AUCTION ROOMS", font(JOS, 50, 700), CREAM); fit(d, 450, 205, "GRAND WINTER SALE", LIME, 780, GOLD); T(d, (450, 290), "Friday 2 January 1948", font(JOS, 44, 600), CREAM)
d.ellipse((170, 340, 730, 820), fill="#6a4480"); little_bird(d, 440, 570, 140, GOLD, "#1a0f22"); T(d, (450, 880), "LOT 1", font(LIME, 80), GOLD); T(d, (450, 960), "The Clockwork Nightingale", font(LIME, 56), CREAM)
T(d, (450, 1040), "the property of", font(JOS, 40, 500), CREAM); T(d, (450, 1105), "LADY H. BLYTHE", font(JOS, 62, 700), GOLD); T(d, (450, 1170), "No offers under £20,000", font(JOS, 36, 600), CREAM); save(age(im, .5, False), "catalogue")

im, d = new(900, 1300, "#17364a"); d.ellipse((130, 230, 770, 870), fill="#efe2b4"); d.rectangle((30, 30, 870, 1270), outline=GOLD, width=10); T(d, (450, 120), "ALBERY MUSEUM presents", font(JOS, 50, 600), CREAM)
d.line([(120, 760), (400, 720), (790, 770)], fill="#4a3420", width=26); little_bird(d, 430, 590, 150, "#a8782c", CREAM)
fit(d, 450, 960, "THE CLOCKWORK", LIME, 740, GOLD); fit(d, 450, 1060, "NIGHTINGALE", LIME, 740, GOLD); T(d, (450, 1150), "Frostwick Town Hall, from 24 December", font(JOS, 42, 600), CREAM); T(d, (450, 1210), "It sings when you play its song!", font(JOS, 42, 600), CREAM); save(age(im, .5, False), "poster_bird")

im, d = new(720, 1000, "#efe6cf"); d.rectangle((24, 24, 696, 976), outline=BLUE, width=8); comet(d, 420, 95, 34, GOLD); T(d, (360, 175), "DINING CAR", font(LIME, 76), BLUE)
para(d, 360, 280, ["Pea soup", "~", "Chicken pie, or", "a different chicken pie", "~", "Jam roly-poly", "~", "Cocoa, all night long"], font(TYPE, 44), 72, a="mm"); T(d, (360, 910), "(No swan. Sorry, your ladyship.)", font(TYPE, 32), RED); save(age(im, .6), "menu")

im, d = new(1500, 480, "#e4d8b8"); T(d, (750, 60), "ROUTE OF THE NORTHERN COMET", font(LIME, 58), BLUE); pts = [(130, 320), (310, 230), (520, 300), (740, 210), (960, 290), (1180, 200), (1390, 270)]; d.line(pts, fill=BLUE, width=14, joint="curve")
for i, (p, n) in enumerate(zip(pts, ("New Albery", "Marsh End", "Tolling", "Harrow Bank", "Pinewick", "Owlcote", "Frostwick"))): d.ellipse((p[0] - 26, p[1] - 26, p[0] + 26, p[1] + 26), fill=RED if i else GOLD, outline=BLUE, width=6); T(d, (p[0], p[1] + (-54 if i % 2 else 58)), n, font(JOS, 38, 700)); T(d, (p[0], p[1] + 2), str(i) if i else "", font(JOS, 32, 700), CREAM)
save(age(im, .6), "routemap")

im, d = new(720, 900, "#8a7a5e"); d.ellipse((60, 40, 660, 760), fill="#b5a482"); d.rectangle((0, 690, 720, 900), fill="#4a3c2a"); [d.line((60 + i * 90, 90, 60 + i * 90, 90 + rnd.randint(60, 150)), fill="#5a4a34", width=12) for i in range(7)]
d.pieslice((130, 470, 590, 1100), 180, 360, fill="#3c3024"); d.polygon([(290, 500), (430, 500), (410, 720), (310, 720)], fill="#8f7d5f"); d.ellipse((265, 200, 455, 480), fill="#d3bf98"); d.pieslice((250, 185, 470, 420), 175, 365, fill="#e8dcc0"); d.ellipse((280, 235, 440, 360), fill="#d3bf98"); d.pieslice((272, 350, 448, 540), 0, 180, fill="#e8dcc0")
for q in (-1, 1): d.ellipse((360 + q * 40 - 26, 312, 360 + q * 40 + 26, 356), outline="#3c3024", width=5); d.ellipse((360 + q * 40 - 6, 328, 360 + q * 40 + 6, 342), fill="#2a2018")
d.line([(360, 340), (350, 392), (370, 394)], fill="#9a8460", width=6); d.arc((320, 390, 400, 440), 20, 160, fill="#5a4430", width=7); d.ellipse((225, 700, 330, 770), fill="#d3bf98"); d.ellipse((400, 700, 505, 770), fill="#d3bf98"); little_bird(d, 360, 660, 52, "#e2c777", "#2a2018")
im = im.filter(ImageFilter.GaussianBlur(3)); save(age(im, 1.3), "photo")

im, d = new(512, 512, "#e9e2cc"); d.arc((60, 60, 452, 452), 150, 390, fill=INK, width=8); d.arc((74, 74, 438, 438), 235, 275, fill="#2f7a48", width=30); d.arc((74, 74, 438, 438), 340, 390, fill="#a8281e", width=22)
for i in range(13): a = math.radians(150 + i * 20); d.line((256 + 150 * math.cos(a), 256 + 150 * math.sin(a), 256 + 190 * math.cos(a), 256 + 190 * math.sin(a)), fill=INK, width=6)
T(d, (256, 370), "STEAM", font(JOS, 44, 700)); save(age(im, .5, False), "gauge")
# ---------- The Phantom of Gull Rock ----------
SEA = "#1f4a58"
def bell_shape(d, x, y, s, c):
    d.polygon([(x + a * s, y + b * s) for a, b in ((-1, .8), (-.72, .45), (-.6, -.25), (-.38, -.7), (0, -.85), (.38, -.7), (.6, -.25), (.72, .45), (1, .8))], fill=c); d.ellipse((x - s * .2, y + s * .7, x + s * .2, y + s * 1.08), fill=c); d.arc((x - s * .22, y - s * 1.2, x + s * .22, y - s * .76), 0, 360, fill=c, width=max(3, int(s * .1)))

im, d = new(900, 1240, "#16323e"); d.pieslice((-500, -500, 1400, 1400), 18, 34, fill="#2c5260"); d.pieslice((-500, -500, 1400, 1400), 146, 162, fill="#2c5260"); d.rectangle((28, 28, 872, 1212), outline=GOLD, width=10)
T(d, (450, 110), "GULL ROCK LIGHTHOUSE", font(JOS, 54, 700), CREAM); fit(d, 450, 215, "A PARTY FOR", LIME, 560, CREAM); fit(d, 450, 325, "THE MARIGOLD", LIME, 760, GOLD)
d.polygon([(385, 860), (515, 860), (490, 480), (410, 480)], fill=CREAM); [d.polygon([(410 - 25 * t0, 480 + 380 * t0), (490 + 25 * t0, 480 + 380 * t0), (490 + 25 * t1, 480 + 380 * t1), (410 - 25 * t1, 480 + 380 * t1)], fill=RED) for t0, t1 in ((.2, .42), (.64, .86))]; d.rectangle((405, 420, 495, 480), fill="#ffe08a"); d.polygon([(395, 422), (505, 422), (450, 375)], fill=RED)
d.polygon([(130, 910), (250, 850), (420, 845), (620, 850), (780, 915)], fill="#0c1c24"); bell_shape(d, 210, 640, 70, GOLD); bell_shape(d, 690, 640, 70, GOLD)
T(d, (450, 985), "Saturday 20 March 1948", font(LIME, 56), CREAM); T(d, (450, 1060), "A hundred years since the wreck", font(JOS, 42, 600), CREAM); T(d, (450, 1130), "Cake at nine.  Bell at midnight.", font(JOS, 46, 700), GOLD); save(age(im, .5, False), "poster_marigold")

im, d = new(900, 1200, "#ece6d0"); T(d, (450, 80), "COASTGUARD RADIO LOG", font(JOS, 56, 700), SEA); T(d, (450, 140), "Saturday 20 March 1948", font(TYPE, 38)); d.line((50, 180, 850, 180), fill=INK, width=4)
for i, (t, c, *ls) in enumerate((("9.02", INK, "Gull Rock calling. Hester Crane", "says her light is OUT."), ("9.02", RED, "Can hear a bell ringing. Can", "also hear somebody singing."), ("9.08", INK, "Hester still on the air, warning", "ships. Bell still ringing."), ("9.14", RED, "It is Captain Dredge, on his", "boat. He is on verse twelve."), ("9.20", INK, "Bell stops. Hester signs off to", "look for it."), ("9.21", RED, "Verse nineteen. At last."))):
    y = 240 + i * 145; T(d, (55, y), t, font(TYPE, 42), c, "lm"); para(d, 185, y, ls, font(TYPE, 36), 50, c); d.line((50, y + 92, 850, y + 92), fill="#b9b196", width=2)
T(d, (845, 1150), "Kept by: P. Winkle", font(TYPE, 34), a="rm"); save(age(im, .6), "radiolog")

im, d = new(900, 1200, "#e8e6da"); T(d, (450, 90), "The Lights Board", font(LIME, 76), SEA); T(d, (450, 155), "New Albery", font(JOS, 38, 600), SEA); d.line((60, 195, 840, 195), fill=SEA, width=5)
para(d, 75, 285, ["Dear Miss Crane,", "", "Gull Rock costs a great deal", "to run. We are thinking of", "closing it this summer.", "", "If enough visitors come to", "see the famous golden bell,", "we shall think again.", "", "Please polish it.", "", "Yours, in triplicate,", "The Board"], font(TYPE, 45), 62); save(age(im, .5), "boardletter")

im, d = new(760, 1080, "#e6dcc0"); T(d, (380, 85), "PISTON & SONS", font(LIME, 72)); T(d, (380, 145), "Boat Engines", font(JOS, 40, 600)); d.line((50, 185, 710, 185), fill=INK, width=4)
para(d, 60, 260, ["To: Captain S. Dredge", "For: one new engine", "", "Price            £120", "Paid, October     £10", "Paid, November    £10", "Paid, December    £10", "Paid, January     £10"], font(TYPE, 40), 62); d.line((50, 735, 710, 735), fill=INK, width=3); T(d, (60, 790), "STILL TO PAY", font(TYPE, 46), RED, "lm"); T(d, (700, 790), "£80", font(LIME, 76), RED, "rm")
T(d, (380, 915), "Please hurry up. We are", font(TYPE, 38)); T(d, (380, 965), "running out of red ink.", font(TYPE, 38)); save(age(im, .8), "bill")

S = 1024; im, d = new(S, S, "#a83028"); d.ellipse((0, 0, 1024, 1024), fill="#e3d6b0"); d.ellipse((24, 24, 1000, 1000), outline="#a83028", width=14)
T(d, (512, 170), "ALBERY RADIO", font(JOS, 74, 700), "#a83028"); T(d, (512, 265), "SOUND EFFECTS  No. 12", font(JOS, 56, 700)); T(d, (512, 375), "Ship's bell,", font(LIME, 92)); T(d, (230, 512), "tolling", font(LIME, 74)); T(d, (800, 512), "3 mins", font(LIME, 74)); d.ellipse((472, 472, 552, 552), fill="#100d0c"); T(d, (512, 690), "(Not a real ship)", font(JOS, 50, 500))
q = Image.new("RGBA", (S, S), (0, 0, 0, 0)); T(ImageDraw.Draw(q), (512, 820), "O. Wisp", font(TYPE, 100), (60, 60, 90, 255)); im.paste(q, (0, 0), q); save(age(im, .4, False), "recordlabel")

def bootsole(d, x, y, s, dark, bare):
    d.ellipse((x - 150 * s, y - 470 * s, x + 150 * s, y + 90 * s), fill=dark); d.polygon([(x - 118 * s, y + 130 * s), (x + 118 * s, y + 130 * s), (x + 112 * s, y + 330 * s), (x + 60 * s, y + 390 * s), (x - 60 * s, y + 390 * s), (x - 112 * s, y + 330 * s)], fill=dark)
    d.polygon([(x - 28 * s, y + 396 * s), (x + 82 * s, y + 396 * s), (x + 27 * s, y + 290 * s)], fill=bare)
    for r in range(-3, 4):
        w = 104 * math.sqrt(max(.1, 1 - (r / 4) ** 2)) * s
        for q in (-1, 0, 1): px, py = x + q * w * .74, y + (-190 + r * 68) * s; d.polygon([(px, py - 25 * s), (px + 25 * s, py), (px, py + 25 * s), (px - 25 * s, py)], fill=bare)
    for n in range(6):
        if n != 4: px, py = x + (-68 + (n % 3) * 68) * s, y + (172 + (n // 3) * 58) * s; d.ellipse((px - 15 * s, py - 15 * s, px + 15 * s, py + 15 * s), fill=bare)
im, d = new(900, 1200, "#a68a5c"); bootsole(d, 450, 590, 1.12, "#5c4628", "#a68a5c"); im = im.filter(ImageFilter.GaussianBlur(3)); a = np.asarray(im, float) + (nrng.random((1200, 900, 1)) - .5) * 34; im = Image.fromarray(a.clip(0, 255).astype("uint8")); d = ImageDraw.Draw(im)
d.rectangle((40, 60, 96, 1140), fill="#d9b24a"); [d.line((40, 60 + 36 * i, 40 + (40 if i % 5 == 0 else 22), 60 + 36 * i), fill=INK, width=4) for i in range(31)]; save(age(im, .7), "bootprint")

im, d = new(1100, 1000, "#4a3a28")
def torn(w, h, c):
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0)); e = [(rnd.randint(4, 30), y) for y in range(0, h, 26)]; ImageDraw.Draw(p).polygon(e + [(20, h), (w - 6, h - 6), (w - 6, 6), (20, 0)][0:3] + [(w - 6, 4)], fill=c); return p, ImageDraw.Draw(p)
def puffin(d, x, y, s):
    d.ellipse((x - s * .6, y - s, x + s * .6, y + s), fill="#1c1a1c"); d.ellipse((x - s * .2, y - s * .75, x + s * .6, y + s * .92), fill="#efe8d4"); d.ellipse((x - s * .35, y - s * 1.6, x + s * .5, y - s * .7), fill="#1c1a1c"); d.ellipse((x - s * .05, y - s * 1.5, x + s * .5, y - s * .82), fill="#efe8d4"); d.polygon([(x + s * .42, y - s * 1.42), (x + s * 1.0, y - s * 1.12), (x + s * .42, y - s * .88)], fill="#d8642a"); d.ellipse((x + s * .17, y - s * 1.3, x + s * .29, y - s * 1.18), fill="#1c1a1c"); [d.polygon([(x + q * s, y + s * .95), (x + q * s + s * .3, y + s * 1.2), (x + q * s - s * .2, y + s * 1.2)], fill="#d8642a") for q in (-.2, .25)]
p, q = torn(560, 780, "#e4d8b6"); T(q, (300, 70), "Birds of the Coast", font(LIME, 42)); T(q, (300, 130), "48. The Puffin", font(TYPE, 40)); puffin(q, 280, 370, 120); para(q, 60, 580, ["A small, stout seabird", "with a very big beak.", "It is not a parrot."], font(TYPE, 34), 50)
for x, y0 in ((180, 0), (390, 0), (90, 0)): q.line([(x, y0), (x + 50, 260), (x - 30, 520), (x + 40, 780)], fill="#b8a77e", width=4)
o = p.rotate(9, expand=True, resample=Image.BICUBIC); im.paste(o, (30, 60), o)
p, q = torn(500, 640, "#dccfa8"); T(q, (270, 70), "49. The Oystercatcher", font(TYPE, 34)); para(q, 50, 150, ["Black and white, with", "a long orange beak.", "Lives on the beach.", "Goes to bed when", "the tide comes in."], font(TYPE, 34), 54); [q.line([(x, 0), (x - 40, 220), (x + 30, 430), (x, 640)], fill="#b8a77e", width=4) for x in (150, 340)]
o = p.rotate(-13, expand=True, resample=Image.BICUBIC); im.paste(o, (500, 250), o); save(age(im, .8), "stuffing")

im, d = new(1400, 960, "#e8deC0".lower()); d.rectangle((690, 0, 710, 960), fill="#b9a988"); T(d, (345, 80), "Birds I Have Seen", font(LIME, 58)); T(d, (345, 140), "Dr A. Tull", font(TYPE, 38))
para(d, 60, 240, ["Seagulls ........ 60", "Oystercatchers .. 41", "A brown one ..... 1", "Penguins ........ 3", "Another brown one 1", "Flamingo ........ 1", "    (or a pink towel)"], font(TYPE, 44), 88); d.line((60, 535, 620, 535), fill=RED, width=4)
T(d, (1050, 80), "46. The Cormorant", font(TYPE, 40)); d.ellipse((960, 260, 1120, 500), fill="#23262a"); d.line([(1050, 290), (1090, 200), (1060, 150)], fill="#23262a", width=44, joint="curve"); d.polygon([(1070, 135), (1175, 160), (1070, 172)], fill="#c09a4a"); [d.line((x, 490, x, 560), fill="#23262a", width=12) for x in (1015, 1065)]; para(d, 780, 640, ["Large, black, and always", "looks slightly cross."], font(TYPE, 40), 58)
for k in range(4): d.polygon([(712 + k * 9, 960)] + [(716 + k * 9 + rnd.randint(0, 22), y) for y in range(960, -1, -30)] + [(712 + k * 9, 0)], fill=("#d8cba4", "#cfc198")[k % 2])
T(d, (1050, 850), "(pages 47 to 50 are missing)", font(TYPE, 36), RED); save(age(im, .6), "birdbook")

im, d = new(760, 1040, "#e9e2cb"); d.rectangle((24, 24, 736, 1016), outline=SEA, width=10); fit(d, 380, 95, "TIDE TABLE", LIME, 600, SEA); T(d, (380, 165), "Gull Rock, 20 March 1948", font(TYPE, 38)); d.rectangle((60, 205, 700, 262), fill=SEA); T(d, (190, 236), "Time", font(JOS, 38, 700), CREAM); T(d, (520, 236), "Height of sea", font(JOS, 38, 700), CREAM)
for i, (t, h) in enumerate((("6 pm", "1.2 metres"), ("7 pm", "2.5 metres"), ("8 pm", "3.8 metres"), ("9 pm", "4.7 metres"), ("10 pm", "4.3 metres"), ("11 pm", "3.0 metres"), ("Midnight", "1.6 metres"))): y = 305 + i * 72; T(d, (190, y), t, font(TYPE, 44)); T(d, (520, y), h, font(TYPE, 44)); d.line((60, y + 36, 700, y + 36), fill="#b9b196", width=2)
T(d, (380, 850), "The beach is 2 metres up.", font(TYPE, 42), RED); T(d, (380, 905), "When the sea is higher than", font(TYPE, 36)); T(d, (380, 950), "that, there is no beach.", font(TYPE, 36)); save(age(im, .5), "tidetable")

im, d = new(900, 1200, "#e2d6b4"); T(d, (450, 95), "GRUBB & GRUBB", font(LIME, 84)); T(d, (450, 160), "Gold bought and melted", font(JOS, 40, 600)); d.line((60, 200, 840, 200), fill=INK, width=4)
para(d, 75, 290, ["Dear Dr Tull,", "", "Yes, we will take one gold", "ship's bell. We will pay", "", "", "", "No questions asked.", "Bring it on Sunday. We melt", "on Mondays.", "", "P.S. Good idea about the", "birds. Do read up on them."], font(TYPE, 46), 62); T(d, (450, 603), "£9,000", font(LIME, 130), RED); save(age(im, .8), "order")

im, d = new(1400, 1000, "#7f9c9a")   # the smugglers' chart: south at the top
pts = [(700 + (610 + 26 * math.sin(a * 5)) * math.cos(a), 500 + (420 + 24 * math.cos(a * 7)) * math.sin(a)) for a in [2 * math.pi * i / 90 for i in range(90)]]; d.polygon(pts, fill="#d9c592"); d.line(pts + pts[:2], fill="#5a4426", width=8, joint="curve")
for i in range(26): a = i * .7; x, y = 700 + 670 * math.cos(a), 500 + 470 * math.sin(a); d.arc((x - 26, y - 12, x + 26, y + 16), 200, 340, fill="#56706e", width=5)
d.ellipse((880, 330, 1120, 570), outline="#5a4426", width=9); T(d, (1000, 300), "Lighthouse", font(TYPE, 38)); d.rectangle((300, 650, 520, 760), outline="#5a4426", width=9); T(d, (410, 800), "Cottage", font(TYPE, 38)); d.ellipse((370, 260, 450, 340), fill="#5a4426"); d.ellipse((386, 276, 434, 324), fill="#7f9c9a"); T(d, (410, 230), "Well", font(TYPE, 38))
c = (720, 780); d.line((c[0], c[1] - 80, c[0], c[1] + 80), fill="#5a4426", width=7); d.line((c[0] - 80, c[1], c[0] + 80, c[1]), fill="#5a4426", width=7); d.polygon([(c[0], c[1] + 105), (c[0] - 22, c[1] + 40), (c[0] + 22, c[1] + 40)], fill=RED); T(d, (c[0] + 46, c[1] + 84), "N", font(LIME, 50), RED); T(d, (c[0] + 36, c[1] - 84), "S", font(LIME, 40)); T(d, (c[0] - 106, c[1]), "E", font(LIME, 40)); T(d, (c[0] + 108, c[1]), "W", font(LIME, 40))
T(d, (700, 150), "Ye Chart of Gull Rock", font(LIME, 58)); para(d, 660, 400, ["Start at the well", "and don't be slow..."], font(TYPE, 32), 44, a="mm"); save(age(im), "chart")
print(len(list(OUT.glob("*.png"))), "decals")
