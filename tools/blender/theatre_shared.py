"""Pleated cloth and the moondust footprint trail."""
from nb import *

exp_ = math.exp


def curtain(w, h, folds, depth, m="curtain_red", gather=0.0, n=None):
    """Hanging cloth in X/Z with pleats; gather pulls the lower part to x=0."""
    def f(u, v):
        z = h * (1 - v)
        pinch = 1 - gather * exp_(-((v - .62) / .16) ** 2)
        fold = depth * sin(u * folds * tau + .7 * sin(v * 3)) * (.45 + .55 * v) + depth * .3 * sin(u * folds * 2.7 * tau + 1)
        return (w * u * pinch, fold, z)
    return grid(f, int(folds * 12), 18, m, uvscale=(w * 1.8, h), angle=180)



def path(pts, step):
    out, i, carry = [], 0, 0
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b); t = carry
        while t < L:
            out.append((a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L, math.atan2(b[1] - a[1], b[0] - a[0]))); t += step
        carry = t - L
    return out
def footprints(pts, z, step=.62, m="em_moondust"):
    for i, (x, y, a) in enumerate(path(pts, step)):
        s = -1 if i % 2 else 1
        c, n = cos(a), sin(a)
        def at(f, l): return (x + c * f - n * l, y + n * f + c * l, z)
        with group("f", at(0, s * .1), math.degrees(a)):
            loft([ellipse(.07, 0, q, .095, .046, 20, 2.4) for q in (0, .003)], m); loft([ellipse(-.085, 0, q, .042, .036, 16, 2.4) for q in (0, .003)], m)
        if s < 0: cyl(.022, .003, at(.05, -.3), m, seg=16)
