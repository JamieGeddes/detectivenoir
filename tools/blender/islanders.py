"""The four suspects on Gull Rock. Same parts and naming as characters.py."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from people import *
reset()


def arm(m, pts, t=.05):
    """An arm whose shoulder is rounded and starts inside the body, so no seam shows."""
    x, y, z = pts[0]; tube([(x * .7, y, z + .006)] + pts, t, m, 20, radii=[.62, 1.12, 1.06, .95, .86, .8][:len(pts) + 1])



# ---------- Captain Dredge ----------
SK = "c98a68"; Y = "c_d0a01c_32_0"; C = "c_" + SK + "_55_0"; J = "c_20304a_95_0"
with group("captain_body"):
    legs("c_1e222a_85_0", .84, .115, "c_7a3a2a_90_0", .085)
    S = ((.72, .01, .22, .185), (.82, 0, .23, .205), (.96, -.03, .235, .24), (1.1, -.025, .23, .22), (1.24, 0, .228, .175), (1.35, .005, .218, .138), (1.42, .01, .16, .1), (1.46, .015, .08, .072)); torso(J, S); F = front(S)
    for k in range(9): z = .8 + k * .062; tube([(x, F(x, z, .002), z) for x in [-.13 + .26 * i / 10 for i in range(11)]], .005, "c_2a3c5a_95_0", 6)
    # open oilskin coat
    n = 44; COAT = ((1.455, .125, .1), (1.42, .2, .14), (1.34, .252, .195), (1.2, .262, .262), (1.08, .268, .288), (.95, .272, .292), (.8, .278, .28), (.6, .29, .275), (.45, .305, .28))
    edge = lambda z: [(rx * sin(math.radians(26)), .02 - ry * cos(math.radians(26))) for q, rx, ry in COAT if abs(q - z) < .001][0]
    loft([[(rx * sin(a), .02 - ry * cos(a), z) for a in [rad for rad in [math.radians(26 + 308 * i / n) for i in range(n + 1)]]] for z, rx, ry in COAT], Y, closed=False, caps=False, angle=180)
    for s in (-1, 1):
        tube([(s * edge(q[0])[0], edge(q[0])[1], q[0]) for q in COAT], .011, "c_b0851a_35_0", 8); [box((.045, .014, .03), (s * (edge(z)[0] + .022), edge(z)[1] - .002, z), "brass", bevel=.004, rot=(0, 0, s * 24)) for z in (.8, .95, 1.08, 1.2)]
        box((.13, .02, .13), (s * .2, -.2, .72), Y, bevel=.008, rot=(0, 0, s * 38))
    neck(1.42, 1.5, J, .062, .01); [tube([(.066 * cos(a), .012 + .066 * sin(a), z) for a in [tau * i / 24 for i in range(24)]], .012, J, 10, closed=True) for z in (1.475, 1.495)]
    arm(Y, [(-.215, .01, 1.37), (-.295, .02, 1.22), (-.33, .0, 1.08), (-.29, -.13, .99), (-.22, -.2, .98)], t=.06); cyl(.046, .03, (-.225, -.19, .98), "c_b0851a_35_0", rot=(90, 0, 40), seg=20); hand((-.2, -.225, .975), (.55, -.8, -.05), C, 1, 1.0)
    arm(Y, [(.215, .01, 1.37), (.295, .02, 1.22), (.33, .0, 1.08), (.29, -.13, .99), (.22, -.2, .98)], t=.06); cyl(.046, .03, (.225, -.19, .98), "c_b0851a_35_0", rot=(90, 0, -40), seg=20); hand((.2, -.225, .975), (-.55, -.8, -.05), C, -1, 1.0)
    # a coil of rope in his hands
    for k in range(4): tube([((.12 + .006 * k) * cos(a), -.32 - .02 * k + .02 * sin(a * 2 + k), .92 + .15 * sin(a)) for a in [tau * i / 28 for i in range(28)]], .0125, "rope", 8, closed=True)
def captain_x(f):
    hr = "c_e2ddd2_95_0"
    # beard: grown down and out from the jaw
    def beard(d):
        if d[1] > .25 or d[2] > .05 - .28 * G(d, (0, -1, 0), (.55, .6, 1)): return None
        return .012 + .022 * smooth(-.1, -.7, d[2]) + .003 * sin(d[0] * 34 + d[2] * 13) * sin(d[2] * 27)
    shell(f, beard, hr)
    loft([ellipse(0, y, z, a, b, 28, 2.2) for z, y, a, b in ((-.085, -.045, .07, .055), (-.12, -.052, .072, .054), (-.16, -.06, .06, .044), (-.195, -.066, .036, .028), (-.215, -.07, .01, .01))], hr, angle=180, subsurf=1)
    for i in range(18): a = -1.2 + 2.4 * i / 17; tube([(.066 * sin(a), -.04 - .055 * cos(a), -.08), (.068 * sin(a), -.05 - .062 * cos(a), -.135), (.03 * sin(a), -.068 - .03 * cos(a), -.2)], .0095, hr, 8, radii=[1, 1, .3])
    for s in (-1, 1): tube([(s * .002, -.115, -.03), (s * .02, -.121, -.034), (s * .044, -.108, -.046), (s * .06, -.092, -.062)], .012, hr, 14, radii=[.9, 1.25, 1, .3]); tube([(s * .074, -.02, .05), (s * .078, -.025, .0), (s * .074, -.03, -.05)], .014, hr, 10)
    n = 40; Q = lambda r, z, t=0: [(r * cos(tau * i / n), .008 + r * 1.12 * sin(tau * i / n), z + t * sin(tau * i / n)) for i in range(n)]
    N_ = "c_141a2a_80_0"; loft([Q(.09, .05, .008), Q(.092, .056, .008), Q(.092, .09, .01), Q(.114, .115, .014), Q(.112, .127, .014), Q(.05, .136, .01), Q(.005, .137)], N_, angle=60); loft([Q(.0935, .06, .008), Q(.0935, .074, .008)], "gold", caps=False)
    grid(lambda u, v: ((u - .5) * .15 * (1 - .1 * v), -.083 - (.05 * v + .014) * cos((u - .5) * 2.4) + .03 * abs(u - .5), .054 - .022 * v - .05 * (u - .5) ** 2), 16, 6, "bakelite", angle=180)
    tube([(0, -.101, .078), (0, -.102, .104)], .0035, "gold", 8, smooth_path=False); tube([(-.013, -.101, .087), (0, -.103, .079), (.013, -.101, .087)], .003, "gold", 8); tube([(-.008, -.102, .099), (.008, -.102, .099)], .0028, "gold", 8, smooth_path=False)
head("captain", {"skin": SK, "lid": "a86e50", "iris": "3a6a8a", "hair": "dcd6ca", "w": .09, "jaw": .16, "cheek": 1.6, "nose": 1.35, "chin": .9, "brow": .0066, "tilt": -.003, "lip": "a85a4c", "shadow": "7a4a38"}, captain_x, 1.585)

# ---------- Hester Crane ----------
SK = "d9a98c"; C = "c_" + SK + "_55_0"; K = "c_26405e_95_0"
with group("hester_body"):
    legs("c_2c2a28_90_0", .86, .098, "c_1a1a1a_40_0", .08)
    S = ((.8, .005, .172, .14), (.9, 0, .182, .15), (1.02, -.012, .17, .145), (1.14, -.018, .178, .152), (1.26, 0, .184, .135), (1.35, .008, .17, .11), (1.41, .012, .11, .08), (1.44, .014, .07, .06)); torso(K, S); F = front(S)
    for x in (-.075, -.025, .025, .075): tube([(x + .009 * sin(z * 52), F(x, z, .001), z) for z in [.86 + .5 * i / 40 for i in range(41)]], .006, "c_2e4c6e_95_0", 6)
    tube([(.18 * cos(a), .004 + .15 * sin(a), .83) for a in [tau * i / 36 for i in range(36)]], .014, "c_1e3450_95_0", 8, closed=True)
    neck(1.4, 1.5, C, .044, .008); [tube([(.056 * cos(a), .012 + .054 * sin(a), z) for a in [tau * i / 24 for i in range(24)]], .013, "c_b03a2a_95_0", 10, closed=True) for z in (1.435, 1.455)]; grid(lambda u, v: (.03 + .05 * u + .012 * sin(v * 5), -.068 - .055 * min(1, v * 2.2) - .012 * sin(u * 5), 1.44 - .2 * v), 6, 12, "c_b03a2a_95_0", angle=180)
    for s in (-1, 1): sphere(.052, (s * .168, .01, 1.335), K, (1, 1, .95), 24)
    arm(K, [(-.17, .012, 1.35), (-.245, .02, 1.2), (-.27, -.0, 1.06), (-.2, -.13, 1.0), (-.14, -.2, 1.03)], t=.048); hand((-.12, -.215, 1.035), (.75, -.6, .15), C, 1, .9, up=(0, -.2, 1))
    arm(K, [(.17, .012, 1.35), (.245, .03, 1.2), (.265, .04, 1.05), (.262, .01, .92), (.255, -.015, .86)], t=.048); hand((.255, -.02, .85), (-.03, -.12, -1), C, -1, .6, up=(1, 0, 0))
    # polishing cloth
    grid(lambda u, v: (-.12 + .2 * u, -.29 - .03 * sin(u * 7), 1.05 - .2 * v + .02 * sin(u * 9)), 14, 10, "c_d8c890_95_0", angle=180)
def hester_x(f):
    hr = "c_8a8680_80_0"
    shell(f, lambda d: None if d[2] < .5 - .72 * smooth(-.75, -.05, d[1]) - (.45 if d[1] > .2 else 0) else .013 + .003 * sin(d[0] * 32 + d[1] * 9), hr)
    sphere(.043, (0, .085, .07), hr, (1.1, .85, 1), 22); [tube([(s * .012, -.082, .083), (s * .05, -.072, .068), (s * .078, -.035, .035), (s * .076, .01, .0)], .013, hr, 10, radii=[.5, 1, 1, .6]) for s in (-1, 1)]; tube([(.075, -.03, .03), (.084, -.045, -.02), (.079, -.05, -.05)], .004, hr, 6)
    n = 40; Q = lambda r, z, t=0: [(r * cos(tau * i / n), .012 + r * 1.1 * sin(tau * i / n), z + t * sin(tau * i / n)) for i in range(n)]
    W_ = "c_a83a2c_95_0"; loft([Q(.088, .058, .016), Q(.096, .062, .016), Q(.096, .088, .016), Q(.09, .092, .016), Q(.086, .115, .012), Q(.062, .14, .008), Q(.02, .152), Q(.004, .153)], W_, angle=70); sphere(.021, (0, .012, .162), "c_e0d8c4_95_0", seg=16)
head("hester", {"skin": SK, "lid": "bb8a6e", "iris": "4a6a5a", "hair": "8a8680", "w": .081, "jaw": .25, "len": .11, "nose": 1.0, "chin": 1.15, "cheek": 1.25, "lips": .95, "lip": "a8584c", "brow": .0042, "arch": 1.2, "lidup": 27, "shadow": "8a5c48"}, hester_x, 1.565)

# ---------- Ottoline Wisp ----------
SK = "8a5a3e"; C = "c_" + SK + "_52_0"; D = "c_1c5a58_70_0"; SH = "c_7a2a58_90_0"
with group("ottoline_body"):
    n = 60
    def ring(z, a, b, k=0, y=0): return [(a * cos(t) * (1 + k * sin(t * 10 + 1)), y + b * sin(t) * (1 + k * cos(t * 12)), z) for t in [tau * i / n for i in range(n)]]
    loft([ring(.02, .27, .26, .07, .02), ring(.2, .235, .225, .055, .01), ring(.5, .19, .172, .03), ring(.78, .165, .148, .01), ring(.94, .158, .138), ring(1.04, .125, .11), ring(1.14, .128, .118, 0, -.004), ring(1.24, .148, .134, 0, -.01), ring(1.33, .155, .115, 0, 0), ring(1.4, .145, .092, 0, .01), ring(1.44, .095, .07, 0, .012), ring(1.465, .05, .05, 0, .012)], D, angle=180)
    for s in (-1, 1): loft([ellipse(s * .08, -.18, q, a, b, 20, 2.2) for q, a, b in ((0, .036, .11), (.03, .036, .105), (.05, .026, .07))], "c_3a2418_40_0", subsurf=1)
    tube([(.13 * cos(t), .115 * sin(t), 1.035) for t in [tau * i / 32 for i in range(32)]], .014, "c_c09a3a_60_0", 8, closed=True); [tube([(.05 + q, -.115, 1.03), (.06 + q * 1.5, -.135, .9), (.055 + q * 2, -.15, .74)], .008, "c_c09a3a_60_0", 8) for q in (0, .03)]
    neck(1.45, 1.6, C, .037, .008)
    def shawl(u, v):
        t = math.radians(-78 + 336 * u); drop = .23 + .09 * cos(t + pi / 2) ** 2 + .02 * sin(u * 60); r = 1.04 + .5 * v - .12 * v * v; x, y = .125 * cos(t), .02 + .09 * sin(t)
        return (x * r * (1 + .55 * min(1, v * 2.2)) + .004 * sin(u * 70) * v, y * r * (1 + .5 * min(1, v * 2)) + .006 * sin(u * 50) * v, 1.445 - drop * v ** 1.25)
    grid(shawl, 90, 16, SH, angle=180)
    for i in range(46): p = shawl((i + .5) / 46, 1); tube([p, (p[0] * 1.02, p[1] * 1.02, p[2] - .06)], .0035, "c_c09a3a_80_0", 5, smooth_path=False)
    for r, k in ((.075, 26), (.1, 34)): [sphere(.008, (r * cos(a), .0 + r * .9 * sin(a) - .035, 1.44 - .11 * max(0, -sin(a)) ** 1.5 - (r - .075) * 2 * max(0, -sin(a))), ("c_3aa89a_20_0", "gold", "c_c04a2a_20_0")[j % 3], seg=10) for j, a in [(j, tau * j / k) for j in range(k)] if sin(a) < .25]
    arm(D, [(-.145, .012, 1.37), (-.225, .01, 1.25), (-.255, -.04, 1.13), (-.24, -.17, 1.18), (-.225, -.22, 1.28)], t=.04); hand((-.222, -.226, 1.3), (.1, -.35, .9), C, 1, .25, up=(-.2, .9, .3)); [tube([(-.232 + .038 * cos(a), -.205 + .038 * sin(a), 1.235 + z) for a in [tau * i / 20 for i in range(20)]], .005, "gold", 8, closed=True) for z in (0, .016)]
    arm(D, [(.145, .012, 1.37), (.215, .015, 1.24), (.235, -.01, 1.11), (.16, -.15, 1.04), (.1, -.19, 1.05)], t=.04); hand((.09, -.195, 1.055), (-.85, -.4, .1), C, -1, .9, up=(0, -.2, 1))
    # notebook held to her front
    box((.15, .025, .2), (.0, -.225, 1.0), "c_2a2a5a_60_0", bevel=.004, rot=(-10, 0, 8)); box((.142, .018, .192), (.003, -.225, 1.004), "paper", bevel=0, rot=(-10, 0, 8)); tube([(.055, -.24, 1.02), (.07, -.25, 1.22)], .004, "gold", 6, smooth_path=False)
def otto_x(f):
    hr = "c_140e0e_60_0"
    shell(f, lambda d: None if d[2] < .5 - .75 * smooth(-.75, -.05, d[1]) - (.5 if d[1] > .1 else 0) else .012, hr)
    for i in range(60):
        a = rnd.uniform(-.35, pi + .35); z = rnd.uniform(-.09, .05); r = .088 + .02 * rnd.random(); x, y = r * cos(a), .012 + r * sin(a); sphere(rnd.uniform(.018, .028), (x, y, z), hr, (1, 1, 1.1), 10)
    n = 48; W1, W2 = "c_c0702a_85_0", "c_2a7a74_85_0"
    Q = lambda r, z, k=0: [(r * cos(tau * i / n) * (1 + k * sin(i * tau * 6 / n + z * 60)), .012 + r * 1.1 * sin(tau * i / n), z + .02 * sin(tau * i / n)) for i in range(n)]
    loft([Q(.083, .05), Q(.1, .058, .01), Q(.108, .085, .015), Q(.104, .115, .02), Q(.08, .142, .02), Q(.04, .158, .01), Q(.004, .162)], W1, angle=180)
    for k in range(4): tube([((.1 + .006 * sin(t * 3)) * cos(t + k * .5), .012 + (.112 + .004 * k) * sin(t + k * .5), .068 + .018 * k + .024 * sin(t * 1 + k * .7)) for t in [tau * i / 30 for i in range(30)]], .0115, W2 if k % 2 else W1, 8, closed=True)
    sphere(.016, (0, -.112, .085), "crystal", (1, .5, 1.3), 10); lathe([(.016, 0), (.02, .003), (.016, .006)], (0, -.107, .085), "gold", 20, rot=(90, 0, 0), scale=(1, 1.3, 1))
    for s in (-1, 1): tube([(s * .076 + .016 * cos(tau * i / 20), -.006, -.052 + .02 * sin(tau * i / 20)) for i in range(20)], .003, "gold", 8, closed=True)
head("ottoline", {"skin": SK, "lid": "3f7a76", "iris": "2a160c", "hair": "140e0e", "w": .077, "jaw": .35, "len": .113, "nose": .95, "chin": 1.0, "cheek": 1.15, "lips": 1.3, "lip": "8a2a34", "brow": .0032, "arch": 2.1, "tilt": .004, "lidup": 32, "lashes": True, "shadow": "4a5a50"}, otto_x, 1.63)

# ---------- Dr Ambrose Tull ----------
SK = "e6bda2"; C = "c_" + SK + "_55_0"; T_ = "c_6a5c3a_95_0"
with group("tull_body"):
    for s in (-1, 1):
        loft([ellipse(s * x, y, q, a, b, 24) for q, x, y, a, b in ((.93, .08, 0, .09, .1), (.72, .092, 0, .095, .1), (.55, .096, -.005, .098, .104), (.47, .096, -.004, .085, .09), (.44, .096, -.002, .055, .06))], T_, angle=180); loft([ellipse(s * .096, y, q, a, a * 1.12, 22) for q, y, a in ((.45, 0, .05), (.32, .01, .054), (.15, .006, .04), (.06, .004, .042))], "c_8a3a2a_95_0", angle=180)
        [tube([(s * .096 + .054 * cos(a), .008 + .06 * sin(a), z) for a in [tau * i / 20 for i in range(20)]], .005, "c_d8c8a0_95_0", 6, closed=True) for z in (.39, .36)]
        loft([ellipse(s * .1, -.035, q, a, b, 24, 2.3) for q, a, b in ((0, .044, .125), (.022, .046, .127), (.055, .041, .11), (.08, .036, .07))], "c_5a3018_25_0", subsurf=1)
    S = ((.84, 0, .158, .128), (.95, -.005, .168, .14), (1.1, -.012, .162, .138), (1.26, 0, .18, .128), (1.39, .01, .186, .112), (1.46, .018, .14, .09), (1.5, .02, .07, .064)); torso(T_, S); F = front(S)
    panel(F, "c_e6e0d2_75_0", 1.2, 1.49, .025, .06, .005); panel(F, "c_7a2a22_70_0", 1.2, 1.46, .012, .018, .012); lapels("c_564a2c_95_0", F, 1.12, 1.46, .058, .016, .045)
    for k in range(-3, 4): tube([(k * .045, F(k * .045, z, .003), z) for z in (.88, .98, 1.08, 1.16)], .0016, "c_8a7a4a_95_0", 4); 
    for z in (.92, 1.02, 1.11): sphere(.009, (0, F(0, z, .007), z), "c_3a2114_40_0", (1, .5, 1), 10); tube([(x, F(x, z + .03, .003), z + .03) for x in [-.13 + .26 * i / 10 for i in range(11)]], .0016, "c_8a7a4a_95_0", 4)
    for s in (-1, 1): box((.1, .016, .11), (s * .1, F(.1, .95, .006), .9), T_, bevel=.006, rot=(0, 0, s * 26)); sphere(.053, (s * .176, .012, 1.402), T_, (1, 1, .95), 24)
    neck(1.47, 1.58, "c_e6e0d2_75_0", .047, .01)
    arm(T_, [(-.18, .012, 1.42), (-.262, .03, 1.27), (-.275, .03, 1.12), (-.2, -.13, 1.1), (-.12, -.185, 1.14)], t=.045); cyl(.032, .02, (-.13, -.18, 1.135), "c_e6e0d2_75_0", rot=(80, 0, 50), seg=18); hand((-.105, -.195, 1.145), (.85, -.4, .15), C, 1, .8, up=(0, -.2, 1))
    arm(T_, [(.18, .012, 1.42), (.25, .03, 1.27), (.27, .035, 1.11), (.268, .01, .98), (.262, -.01, .92)], t=.045); cyl(.032, .02, (.263, -.008, .925), "c_e6e0d2_75_0", seg=18); hand((.262, -.012, .91), (-.03, -.12, -1), C, -1, .7, up=(1, 0, 0))
    # field guide under one arm, bird badge
    sphere(.013, (.085, F(.085, 1.31, .012), 1.31), "gold", (1.4, .4, .8), 14); sphere(.007, (.1, F(.1, 1.32, .014), 1.32), "gold", (1, .5, 1), 10)
def tull_x(f):
    hr = "c_7a4a24_70_0"
    shell(f, lambda d: None if (d[2] > .7 or d[2] < -.32 or d[1] < -.3) else .009 + .003 * sin(d[2] * 42 + d[0] * 8), hr)
    for s in (-1, 1): tube([(s * .002, -.113, -.031), (s * .016, -.118, -.034), (s * .034, -.108, -.033), (s * .047, -.1, -.026)], .0062, hr, 12, radii=[.8, 1.2, .9, .2])
    # round spectacles
    for s in (-1, 1): tube([(s * .035 + .024 * cos(tau * i / 28), -.0995 - .005 * s * cos(tau * i / 28), .0135 + .0235 * sin(tau * i / 28)) for i in range(28)], .0017, "gold", 8, closed=True); tube([(s * .059, -.094, .016), (s * .078, -.03, .018), (s * .078, .0, .012)], .0015, "gold", 6)
    tube([(-.011, -.108, .016), (0, -.112, .019), (.011, -.108, .016)], .0016, "gold", 6)
    # tweed hat with a feather
    n = 44; Q = lambda r, z, w=0: [(r * cos(tau * i / n), .01 + r * 1.12 * sin(tau * i / n), z + w * cos(2 * tau * i / n)) for i in range(n)]
    loft([Q(.084, .058), Q(.132, .042, .008), Q(.134, .047, .008), Q(.09, .068), Q(.086, .115), Q(.074, .142), Q(.04, .15), Q(.004, .147)], "c_5a5030_95_0", angle=60); loft([Q(.0915, .069), Q(.0895, .09)], "c_3a2a18_80_0", caps=False)
    grid(lambda u, v: (.092 + .012 * sin(u * 2), -.01 + .06 * u + (v - .5) * .026 * sin(pi * min(1, u * .92 + .08)), .075 + .12 * u), 12, 3, "c_2a6a7a_70_0", angle=180)
head("tull", {"skin": SK, "lid": "cc9c82", "iris": "6a5a2a", "hair": "7a4a24", "w": .08, "jaw": .32, "len": .115, "nose": 1.2, "chin": .9, "cheek": 1.0, "brow": .0038, "arch": 1.9, "tilt": -.006, "lip": "b46a5c", "shadow": "94644e"}, tull_x, 1.648)
export("islanders", morph=True)
