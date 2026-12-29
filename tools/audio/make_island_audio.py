"""Sound and music for The Phantom of Gull Rock. Run: uv run --with numpy --with soundfile tools/audio/make_island_audio.py"""
from make_audio import *


def island():
    s = Song(76, 64)
    prog = ["Cm9", "Ab", "Fm9", "G7", "Cm9", "Eb", "Db", "G7"] * 2
    for i, c in enumerate(prog):
        root, v = CH[c]
        s.add(i * 4, bass(root, s.b * 1.8, .8)); s.add(i * 4 + 2, bass(root + 7, s.b * 1.6, .6))
        for j, m in enumerate(v): s.add(i * 4 + .03 * j, strings(m, s.b * 3.6, .32), (-.5, .5, -.2, .2)[j])
        for k in (1, 3): [s.add(i * 4 + k + .02 * j, pizz(m + 12, .5, .1), .35) for j, m in enumerate(v[:3])]
        for k in range(4): s.add(i * 4 + k, brush(.09, .5), -.15)
    tune = ((0, 67, 1.5), (2, 72, 1), (3, 74, 1), (4, 75, 3), (8, 72, 1), (9, 68, 1), (10, 65, 1.5), (12, 67, 3), (16, 67, 1), (17, 72, 1), (18, 79, 1.5), (20, 77, 1), (21, 75, 1), (22, 74, 1.5), (24, 73, 1), (25, 77, 1), (26, 80, 1.5), (28, 79, 3))
    for off, inst, vol in ((0, vibes, .24), (32, trumpet, .26)):
        for b, m, d in tune: s.add(swing(b + off), inst(m, d * s.b, vol), .15)
    s.out("island", .3)


def looped(x, n, X):
    f = np.linspace(0, 1, X); y = x[:n].copy(); y[:X] = y[:X] * np.sqrt(f) + x[n:n + X] * np.sqrt(1 - f); return y


def sea():
    n, X = SR * 16, SR
    def ch(p):
        t = np.arange(n + X) / SR; x = 0
        for period, off, lo, hi, k in ((8, 0, 120, 900, 1), (5.333, 2.1, 300, 2600, .5), (4, 1.0, 1200, 6000, .16)):
            q = ((t + off + p) % period) / period; e = np.where(q < .35, (q / .35) ** 2, np.exp(-(q - .35) * 5)); w = filt(rng.standard_normal(n + X), lo, hi, .4); x = x + k * w / w.std() * (.18 + e)
        return looped(x, n, X)
    save("sea", ch(0), .5, ch(.35))


def cave():
    n, X = SR * 13, SR
    def ch(p):
        t = np.arange(n + X) / SR; w = filt(rng.standard_normal(n + X), 50, 260, .5); x = .35 * w / w.std() * (.5 + .5 * np.sin(2 * np.pi * t / 6.5 + p) ** 2)
        for at in np.sort(rng.uniform(.3, 12, 15)):   # drips
            d = T(.16); f = rng.uniform(900, 2100); y = np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * d / .16)) / SR) * np.exp(-d * 38) * rng.uniform(.5, 1.3); i = int(at * SR); y = reverb(y, 1.1, .55)[:n + X - i]; x[i:i + len(y)] += y
        return looped(x, n, X)
    save("cave", ch(0), .5, ch(1))


def effects():
    w = lambda n, x, p=.7: save(n, x, p, ogg=False)
    t = T(.26); w("step_sand", filt(noise(.26), 400, 3600) * np.sin(np.pi * t / .26) ** 1.6 + .5 * filt(noise(.26), 70, 260) * np.exp(-t * 26), .5)
    t = T(.9); f = 260 + 420 * t / .9; glug = np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(2 * np.pi * 9 * t))) / SR) * (.5 + .5 * np.sin(2 * np.pi * 9 * t)); w("pour", (.5 * glug + .35 * filt(noise(.9), 500, 3500)) * np.minimum(1, t / .05) * np.clip((.9 - t) / .2, 0, 1), .5)
    t = T(.5); w("glass", sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t * k) for f, a, k in ((2093, 1, 9), (3320, .6, 13), (5274, .35, 20))) * np.minimum(1, t / .003), .5)
    t = T(4.2); f0 = 392; toll = lambda: sum(np.sin(2 * np.pi * f0 * r * t + r) * a * np.exp(-t * k) for r, a, k in ((.5, .5, .7), (1, 1, 1.1), (1.19, .6, 1.4), (1.5, .45, 1.8), (2, .6, 2.2), (2.67, .3, 3.4), (4.1, .2, 6))) * np.minimum(1, t / .002)
    y = np.zeros(int(SR * 5.6)); b = toll(); [y.__setitem__(slice(i, i + len(b)), y[i:i + len(b)] + b[:len(y) - i] * v) for i, v in ((0, 1), (int(1.3 * SR), .7))]; w("toll", reverb(y, 2, .35), .6)
    t = T(3.4); r = 5 + 10 * np.clip(t / 1.6, 0, 1); ph = np.cumsum(r) / SR; chug = np.exp(-(ph % 1) * 7); w("engine", (chug * (np.sin(2 * np.pi * 62 * t) + .6 * filt(noise(3.4), 80, 900)) + .12 * np.sin(2 * np.pi * 100 * t) * np.clip(t - 1.2, 0, 1)) * np.minimum(1, t / .02) * np.clip((3.4 - t) / 1.2, 0, 1), .7)


if __name__ == "__main__":
    for f in (island, sea, cave, effects): f()
