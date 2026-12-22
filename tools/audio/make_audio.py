"""Synthesise all sound and music from scratch. Run: uv run --with numpy --with soundfile tools/audio/make_audio.py"""
import pathlib
import numpy as np
import soundfile as sf

SR = 44100
OUT = pathlib.Path(__file__).resolve().parents[2] / "assets/audio"
rng = np.random.default_rng(9)
T = lambda d: np.arange(int(SR * d)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def filt(x, lo=0, hi=20000, soft=.25):
    """Smooth FFT band-pass."""
    n = len(x); f = np.fft.rfftfreq(n, 1 / SR); X = np.fft.rfft(x)
    g = 1 / (1 + (f / hi) ** (2 / soft)) if hi < 20000 else np.ones_like(f)
    if lo: g = g * (1 - 1 / (1 + (f / lo) ** (2 / soft)))
    return np.fft.irfft(X * g, n)

noise = lambda d: rng.standard_normal(int(SR * d))
def env(n, a=.005, r=None, d=3.0):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t * d); k = int((r or .02) * SR); e[-k:] *= np.linspace(1, 0, k); return e
def reverb(x, secs=1.8, wet=.25, hi=4500):
    ir = filt(noise(secs) * np.exp(-T(secs) * 5 / secs), 150, hi); ir /= np.sqrt((ir ** 2).sum()); n = len(x) + len(ir); return np.concatenate([x, np.zeros(len(ir))]) * (1 - wet) + np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n) * wet
def loop_wrap(x, n):
    y = x[:n].copy(); tail = x[n:]; y[:len(tail)] += tail[:n]; return y
def save(name, x, peak=.8, stereo=None, ogg=True):
    x = np.atleast_2d(x if stereo is None else np.stack([x, stereo])); x = x / max(1e-9, np.abs(x).max()) * peak
    if not ogg: return sf.write(str(OUT / f"{name}.wav"), x.T, SR, subtype="PCM_16")
    with sf.SoundFile(str(OUT / f"{name}.ogg"), "w", SR, len(x), format="OGG", subtype="VORBIS") as f:
        for i in range(0, x.shape[1], 4096): f.write(x.T[i:i + 4096])   # long single writes crash libsndfile

# ---------- instruments ----------
def bass(m, d, v=1.0):
    t = T(d + .15); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * t * (1 + .0002 * k * k)) * a * np.exp(-t * (1.6 + k * 1.3)) for k, a in enumerate((1, .55, .32, .16, .08, .04), 1)); y += filt(rng.standard_normal(len(t)), 500, 2200) * np.exp(-t * 70) * .12; return y * env(len(t), .004, .12, .4) * v
def vibes(m, d, v=1.0):
    t = T(d + 1.2); f = hz(m); y = (np.sin(2 * np.pi * f * t) + .28 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 6) + .1 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 18)) * (1 + .22 * np.sin(2 * np.pi * 5.2 * t)); return y * env(len(t), .003, .4, 1.6) * v
def piano(m, d, v=1.0):
    t = T(d + .7); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * np.sqrt(1 + .0004 * k * k) * t + k) * a * np.exp(-t * (1.1 + .7 * k)) for k, a in enumerate((1, .6, .35, .25, .12, .08, .04), 1)); return y * env(len(t), .004, .35, .5) * v
def trumpet(m, d, v=1.0):
    t = T(d + .1); vib = 1 + .006 * np.sin(2 * np.pi * 5.3 * t) * np.clip(t / .35 - .4, 0, 1); ph = 2 * np.pi * np.cumsum(hz(m) * vib * (1 - .03 * np.exp(-t * 28))) / SR; bright = .5 + .5 * np.clip(t / .12, 0, 1); y = sum(np.sin(k * ph) * a * bright ** k for k, a in enumerate((.5, .8, 1, .75, .5, .28, .14, .07), 1)); y = filt(y, 350, 3200) + .02 * filt(rng.standard_normal(len(t)), 1500, 5000); return y * np.clip(t / .05, 0, 1) * np.clip((d + .1 - t) / .14, 0, 1) * v * .35
def strings(m, d, v=1.0):
    t = T(d + 1.0); y = sum(np.sin(2 * np.pi * hz(m) * det * k * t + 3 * sd + .003 * k * np.sin(2 * np.pi * 5 * t + sd)) / k ** 1.4 for det, sd in ((1, 0), (1.004, 1), (.9965, 2)) for k in range(1, 7)); return y * np.clip(t / .7, 0, 1) * np.clip((d + 1 - t) / 1.1, 0, 1) * v * .3
def pizz(m, d, v=1.0):
    t = T(.7); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * t) * a * np.exp(-t * (6 + 3 * k)) for k, a in enumerate((1, .5, .4, .2, .12), 1)); return y * env(len(t), .002, .1, 1) * v
def ride(v=1.0): t = T(.7); return (filt(noise(.7), 5500, 14000) * np.exp(-t * 7) + .3 * np.sin(2 * np.pi * 5200 * t) * np.exp(-t * 25)) * v
def brush(v=1.0, d=.34): t = T(d); return filt(noise(d), 1200, 7000) * np.sin(np.pi * t / d) ** 1.5 * v
def hat(v=1.0): t = T(.07); return filt(noise(.07), 7000, 16000) * np.exp(-t * 60) * v

class Song:
    def __init__(s, bpm, beats): s.b = 60 / bpm; s.n = int(beats * s.b * SR); s.L = np.zeros(s.n + SR * 6); s.R = np.zeros(s.n + SR * 6)
    def add(s, beat, y, pan=0.0):
        i = max(0, int((beat * s.b + rng.normal(0, .004)) * SR)); s.L[i:i + len(y)] += y[:len(s.L) - i] * (1 - max(0, pan)); s.R[i:i + len(y)] += y[:len(s.R) - i] * (1 + min(0, pan))
    def out(s, name, wet=.22, peak=.75):
        l, r = (loop_wrap(reverb(c, 2.2, wet), s.n) for c in (s.L, s.R)); save(name, l, peak, r)

swing = lambda x: np.floor(x) + (x % 1) * (4 / 3 if x % 1 == .5 else 1)
CH = {"Cm9": (36, (51, 55, 58, 62)), "Fm9": (41, (51, 56, 60, 67)), "G7": (43, (53, 59, 63, 68)), "Ab": (44, (51, 55, 60, 63)), "Dm": (38, (53, 56, 60, 65)), "Eb": (39, (55, 58, 62, 65)), "Bb": (46, (56, 62, 65, 67)), "Db": (37, (53, 56, 60, 63))}

def jazz(name, prog, bpm, melody, lead=trumpet, dens=1.0, wet=.24):
    s = Song(bpm, len(prog) * 4)
    for i, c in enumerate(prog):
        root, v = CH[c]; nxt = CH[prog[(i + 1) % len(prog)]][0]
        walk = [root, root + (3 if c.endswith("m9") or c == "Dm" else 4), root + 7, nxt + (1 if nxt < root + 7 else -1)]
        for k, m in enumerate(walk): s.add(i * 4 + k, bass(m, s.b * .92, .95 if k % 2 == 0 else .8))
        for k, m in enumerate(v): s.add(i * 4 + swing(.5) + .02 * k, piano(m, s.b * 1.2, .13), -.35); s.add(i * 4 + 2.67 + .02 * k, piano(m, s.b * .5, .09), -.35)
        for k in range(4):
            s.add(i * 4 + k, ride(.1 * dens), .4); s.add(i * 4 + k, brush(.13 * dens, .4), .15)
            if k % 2: s.add(i * 4 + swing(k + .5), ride(.07 * dens), .4); s.add(i * 4 + k, hat(.16 * dens), -.2)
    for b, m, d, v in melody: s.add(swing(b), lead(m, d * s.b, v * .5), .12)
    s.out(name, wet)

def theme(): jazz("theme", ["Cm9", "Ab", "Dm", "G7", "Cm9", "Fm9", "G7", "Cm9", "Ab", "Eb", "Fm9", "Bb", "Ab", "Dm", "G7", "Cm9"], 76, [(0, 67, 1.5, .8), (1.5, 70, .5, .7), (2, 72, 2, .9), (5, 70, .5, .7), (5.5, 68, .5, .7), (6, 67, 2, .8), (9, 65, 1, .7), (10, 68, 1.6, .8), (12, 67, .5, .7), (12.5, 65, .5, .7), (13, 62, 2.2, .75), (17, 63, .5, .7), (17.5, 67, .5, .7), (18, 72, 1.8, .9), (21, 74, .5, .8), (21.5, 72, .5, .8), (22, 68, 2, .8), (25, 67, .5, .7), (25.5, 65, .5, .7), (26, 63, .5, .7), (26.5, 62, 1, .7), (28, 60, 3, .8), (33, 72, 1, .8), (34, 75, 1.6, .9), (37, 74, .5, .8), (37.5, 72, .5, .8), (38, 70, 2, .85), (41, 68, 1, .8), (42, 72, 1.6, .85), (45, 70, .5, .7), (45.5, 68, .5, .7), (46, 65, 1.8, .8), (49, 67, 1, .75), (50, 68, 1.4, .8), (53, 65, .5, .7), (53.5, 63, .5, .7), (54, 62, 1.8, .75), (57, 63, .5, .7), (57.5, 62, .5, .7), (58, 59, 1.2, .7), (60, 60, 3, .8)])
def street(): jazz("street", ["Cm9", "Cm9", "Fm9", "Fm9", "Ab", "G7", "Cm9", "G7", "Cm9", "Eb", "Ab", "Db", "Fm9", "G7", "Cm9", "Cm9"], 66, [(2, 72, 1, .5), (3, 75, 1, .5), (6, 79, 2, .6), (10, 77, 1, .5), (11, 75, 2, .5), (18, 72, 1, .5), (19, 74, .5, .5), (20, 71, 2, .5), (26, 70, 1, .5), (27, 67, 2, .5), (34, 75, 1, .5), (35, 79, 2, .6), (40, 80, 1, .5), (41, 79, 1, .5), (42, 75, 2, .5), (50, 77, 1, .5), (51, 74, 1, .5), (52, 71, 2, .5), (58, 72, 3, .5)], vibes, .8, .32)
def theatre():
    s = Song(92, 48)
    for i, c in enumerate(["Cm9", "Cm9", "Fm9", "Cm9", "Ab", "Dm", "G7", "Cm9"] * 2):
        root, v = CH[c]; s.add(i * 3, pizz(root + 12, 1, .9), -.1); [s.add(i * 3 + k, pizz(m + 12, 1, .3), .3) for k in (1, 2) for m in v[:3]]; [s.add(i * 3, strings(m, s.b * 2.9, .1), -.3) for m in v[1:3]]
    for b, m, d in ((0, 79, 1), (1, 78, 1), (2, 79, 1), (3, 75, 2), (6, 80, 1), (7, 79, 1), (8, 77, 1), (9, 75, 2), (12, 84, 1), (13, 82, 1), (14, 80, 1), (15, 77, 1.5), (17, 74, 1), (18, 71, 1), (19, 74, 1), (20, 77, 1), (21, 75, 2), (24, 79, .5), (24.5, 80, .5), (25, 79, 1), (26, 75, 1), (27, 72, 2), (30, 77, 1), (31, 80, 1), (32, 84, 1), (33, 79, 2), (36, 80, 1), (37, 77, 1), (38, 75, 1), (39, 74, 2), (42, 71, 1), (43, 74, 1), (44, 71, 1), (45, 72, 2.5)): s.add(b, vibes(m, d * s.b, .24), .25); s.add(b, pizz(m, d, .3), .1)
    s.out("theatre", .3)
def roof():
    s = Song(60, 32)
    for i, c in enumerate(["Ab", "Eb", "Fm9", "Cm9", "Ab", "Eb", "Db", "Bb"]):
        root, v = CH[c]; s.add(i * 4, bass(root, s.b * 3.6, .7)); [s.add(i * 4, strings(m + (12 if k == 3 else 0), s.b * 3.9, .2), (-.4, .4, -.2, .2)[k]) for k, m in enumerate(v)]; [s.add(i * 4 + k * .5, vibes(v[(0, 1, 2, 3, 2, 1, 2, 3)[k]] + 12, 1, .15), .3) for k in range(8)]
    for b, m, d in ((1, 75, 2), (3, 79, 1), (4.5, 77, 2.5), (8, 75, 1), (9, 72, 2.5), (13, 70, 2), (17, 75, 1), (18, 79, 1.5), (20, 82, 3), (24, 80, 1.5), (26, 77, 1.5), (28, 74, 3)): s.add(b, trumpet(m, d * s.b, .3), 0)
    s.out("roof", .4)

# ---------- ambience ----------
def rain(name, lo, hi, drops):
    n = SR * 16; X = SR * 1
    def ch():
        x = filt(rng.standard_normal(n + X), lo, hi, .6) * (1 + .15 * np.sin(np.linspace(0, 6 * np.pi, n + X)))
        for _ in range(drops): i = rng.integers(0, n); d = rng.uniform(.004, .02); t = T(d); f = rng.uniform(900, 3800); x[i:i + len(t)] += np.sin(2 * np.pi * f * t * (1 + 6 * t)) * np.exp(-t * 260) * rng.uniform(.3, 1.4) * x.std() * 4
        f = np.linspace(0, 1, X); x[:X] = x[:X] * np.sqrt(f) + x[n:] * np.sqrt(1 - f); return x[:n]
    save(name, ch(), .5, ch())

# ---------- effects ----------
def fx():
    click = lambda f, d=.03: np.sin(2 * np.pi * f * T(d)) * np.exp(-T(d) * 160) + .4 * filt(noise(d), 1500, 9000) * np.exp(-T(d) * 300)
    pad = lambda *xs: np.concatenate(xs); gap = lambda d: np.zeros(int(SR * d))
    def mixat(d, parts):
        y = np.zeros(int(SR * d))
        for t, x in parts: i = int(t * SR); k = min(len(x), len(y) - i); y[i:i + k] += x[:k]
        return y
    w = lambda n, x, p=.7: save(n, x, p, ogg=False)
    w("click", click(900)); w("tick", click(1700, .02), .5); w("clunk", pad(np.sin(2 * np.pi * 130 * T(.18)) * np.exp(-T(.18) * 28) + .3 * filt(noise(.18), 300, 2500) * np.exp(-T(.18) * 60)))
    for n, lo, hi, dc, th in (("wood", 90, 1400, 34, 120), ("stone", 500, 5200, 60, 160), ("carpet", 70, 600, 40, 80)): t = T(.16); w("step_" + n, filt(noise(.16), lo, hi) * np.exp(-t * dc) + .5 * np.sin(2 * np.pi * th * t) * np.exp(-t * 45) * filt(noise(.16), 0, 900).std() * 2, .6)
    w("blip", (np.sin(2 * np.pi * 330 * T(.06)) + .4 * np.sin(2 * np.pi * 660 * T(.06)) + .2 * np.sin(2 * np.pi * 990 * T(.06))) * np.sin(np.pi * T(.06) / .06) ** 1.3, .6)
    w("paper", filt(noise(.38), 1800, 9000) * (np.sin(np.pi * T(.38) / .38) ** 2) * (.6 + .4 * np.sin(2 * np.pi * 21 * T(.38))), .4); w("pickup", mixat(.4, [(0, click(1200)), (.05, vibes(84, .1, .4)[:int(.3 * SR)] * np.linspace(1, 0, int(.3 * SR)))]))
    w("discover", reverb(mixat(1.6, [(0, vibes(79, .3, .6)), (.11, vibes(84, .3, .6)), (.22, vibes(91, .6, .7))]), 1.2, .3)); w("success", reverb(mixat(2.2, [(i * .1, vibes(m, .5, .6)) for i, m in enumerate((67, 72, 75, 79, 84))]), 1.4, .3)); w("hint", reverb(mixat(1.2, [(0, vibes(75, .3, .6)), (.16, vibes(82, .5, .6))]), 1, .25))
    t = T(1.2); w("eye", filt(noise(.7), 300, 3000) * np.sin(np.pi * T(.7) / .7) ** 2 + .25 * np.sin(2 * np.pi * (220 + 260 * T(.7)) * T(.7)) * np.sin(np.pi * T(.7) / .7), .45)
    w("power", mixat(2.0, [(0, np.sin(2 * np.pi * 95 * T(.3)) * np.exp(-T(.3) * 14) * 1.5), (.02, filt(noise(.25), 800, 8000) * np.exp(-T(.25) * 24)), (.1, (np.sin(2 * np.pi * 100 * T(1.8)) + .5 * np.sin(2 * np.pi * 200 * T(1.8)) + .25 * np.sin(2 * np.pi * 400 * T(1.8))) * np.clip(T(1.8) / .5, 0, 1) * np.clip((1.8 - T(1.8)) / .8, 0, 1) * .3)]))
    w("magic", reverb(mixat(2.2, [(i * .055, vibes(m, .2, .4)) for i, m in enumerate((72, 75, 79, 82, 84, 87, 91, 94, 96, 99, 103))]), 1.8, .4)); t = T(.9); f = 160 + 90 * np.sin(2 * np.pi * 1.1 * t) + 30 * t; w("creak", filt(np.sign(np.sin(2 * np.pi * np.cumsum(f / 3) / SR)) * .4 + .2 * noise(.9), 250, 2600) * np.sin(np.pi * t / .9) ** .7, .4)
    w("door", mixat(1.0, [(0, click(500, .05)), (.08, filt(noise(.4), 150, 1500) * np.sin(np.pi * T(.4) / .4) * .3), (.55, np.sin(2 * np.pi * 85 * T(.3)) * np.exp(-T(.3) * 18) + .3 * filt(noise(.3), 100, 1200) * np.exp(-T(.3) * 30))])); w("locked", mixat(.4, [(0, click(420, .05)), (.1, click(380, .05)), (.19, click(400, .05))]))
    t = T(2.0); w("purr", filt(noise(2.0), 40, 420) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 24 * t))) * (.6 + .4 * np.sin(2 * np.pi * .9 * t)) * np.sin(np.pi * t / 2) ** .5, .6)
    x = np.zeros(SR * 5); [np.add.at(x, np.arange(i, i + 500), filt(rng.standard_normal(500), 700, 4500) * np.exp(-np.arange(500) / 70) * rng.uniform(.3, 1)) for i in (rng.beta(1.3, 2.2, 1500) * (SR * 5 - 600)).astype(int)]; w("applause", reverb(x, 1.4, .35)[:SR * 6], .7)

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for f in (theme, street, theatre, roof, lambda: rain("rain_out", 300, 7500, 900), lambda: rain("rain_in", 120, 1500, 260), fx): f()
    print(len(list(OUT.glob("*.*g*"))), "loops;", len(list(OUT.glob("*.wav"))), "effects")
