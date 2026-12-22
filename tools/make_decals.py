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
print(len(list(OUT.glob("*.png"))), "decals")
