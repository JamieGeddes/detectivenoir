"""Sound and music for The Clockwork Nightingale. Run: uv run --with numpy --with soundfile tools/audio/make_train_audio.py"""
from make_audio import *


def train():
    s = Song(84, 64)
    prog = ["Cm9", "Fm9", "Bb", "Eb", "Ab", "Dm", "G7", "Cm9"] * 2
    for i, c in enumerate(prog):
        root, v = CH[c]
        for k, m in enumerate((root, root + 7, root + 12, root + 7)): s.add(i * 4 + k, bass(m, s.b * .8, .7 if k % 2 == 0 else .5))
        for k in (1, 2.67, 3): [s.add(i * 4 + k + .02 * j, piano(m, s.b * .8, .1), -.3) for j, m in enumerate(v)]
        for k in range(4): s.add(i * 4 + k, brush(.13, .3), .15); s.add(i * 4 + swing(k + .5), brush(.07, .16), .25)   # wheels on rails
    tune = ((0, 79, 1), (1, 75, 1), (2, 72, 1), (3, 74, 1), (4, 77, 2.5), (8, 74, 1), (9, 77, 1), (10, 82, 1.5), (12, 79, 2.5), (16, 80, 1), (17, 79, 1), (18, 75, 1), (19, 72, 1), (20, 77, 2), (24, 74, 1), (25, 71, 1), (26, 67, 1), (28, 72, 3))
    for off, inst, vol in ((0, vibes, .26), (32, piano, .3)):
        for b, m, d in tune: s.add(swing(b + off), inst(m, d * s.b, vol), .2)
    s.out("train", .28)


def wind():
    n, X = SR * 14, SR
    def ch(p):
        t = np.arange(n + X) / SR; lo, hi = filt(rng.standard_normal(n + X), 90, 420, .5), filt(rng.standard_normal(n + X), 500, 1100, .4)
        x = lo / lo.std() * (.6 + .3 * np.sin(2 * np.pi * t / 7 + p)) + .5 * hi / hi.std() * np.clip(np.sin(2 * np.pi * t / 14 + p), 0, 1) ** 2
        f = np.linspace(0, 1, X); x[:X] = x[:X] * np.sqrt(f) + x[n:] * np.sqrt(1 - f); return x[:n]
    save("wind", ch(0), .5, ch(.7))


def effects():
    w = lambda n, x, p=.7: save(n, x, p, ogg=False)
    t = T(.24); w("step_snow", filt(noise(.24), 700, 5200) * np.sin(np.pi * t / .24) ** 1.4 * (.55 + .45 * np.sign(np.sin(2 * np.pi * 74 * t))) + .4 * filt(noise(.24), 80, 400) * np.exp(-t * 22), .5)
    w("piano_note", piano(60, .9), .75)
    t = T(.6); w("steam", filt(noise(.6), 1800, 11000) * np.minimum(1, t / .03) * np.exp(-t * 6), .5)
    t = T(1.7); e = np.minimum(1, t / .08) * np.clip((1.7 - t) / .5, 0, 1); f = 1 - .05 * np.exp(-t * 9)
    w("whistle", reverb((sum(np.sin(2 * np.pi * np.cumsum(h * f) / SR + .3 * np.sin(2 * np.pi * 6 * t)) for h in (587, 740, 880)) * .3 + .25 * filt(noise(1.7), 600, 5000)) * e, 1.8, .35), .6)
    y = np.zeros(int(SR * 3.4))   # the bird answers with its own tune, two octaves up, then trills
    def chirp(at, m, d, trill=0):
        t = T(d); f = hz(m) * (1 + .05 * np.exp(-t * 40) + trill * np.sin(2 * np.pi * 24 * t)); x = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .18 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * t / d) ** .6; i = int(at * SR); y[i:i + len(x)] += x
    for k, m in enumerate((91, 88, 84, 86, 93)): chirp(.1 + k * .27, m, .22)
    chirp(1.55, 93, .7, .06); chirp(2.35, 96, .25); chirp(2.65, 91, .5, .05); w("birdsong", reverb(y, 1.4, .3), .6)


if __name__ == "__main__":
    for f in (train, wind, effects): f()
