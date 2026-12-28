import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
reset()
L, C0, CW = 15.6, 1.0, 3.3
cabins = [C0 + i * CW for i in range(4)]
T.shell(L, "d_carpet_train", north=[x + 2.2 for x in cabins], south=[1.6, 4.4, 7.2, 10.0, 12.8])
T.end_door("P_dining_door", L, label="DINING CAR")
T.ceiling_lamps([x + 1.6 for x in cabins], .1, 2.59)
T.ceiling_lamps([2.6, 7.0, 11.4], -1.0, 2.5)
with group("S_partitions"):
    for x in cabins + [C0 + 4 * CW]:
        box((.06, 2.0, 2.62), (x, .6, 0), "mahogany", bevel=0, swap=True)
        for s in (-1, 1):
            box((.02, 1.9, .05), (x + s * .035, .6, .84), "walnut", bevel=.006); box((.02, 1.9, .12), (x + s * .035, .6, 0), "walnut", bevel=.006)
    for x in cabins:
        box((.2, .06, 2.62), (x + .1, -.4, 0), "mahogany", bevel=0, swap=True)
        box((.95, .06, .57), (x + .675, -.4, 2.05), "mahogany", bevel=0)
        box((2.15, .06, .95), (x + 2.225, -.4, 0), "mahogany", bevel=0); box((2.15, .06, .82), (x + 2.225, -.4, 1.8), "mahogany", bevel=0)
        for q in (1.25, 3.2): box((.2, .06, .85), (x + q, -.4, .95), "mahogany", bevel=0, swap=True)
        box((1.76, .012, .85), (x + 2.225, -.4, .95), "glass_frosted", bevel=0)
        for q in (1.94, 2.52): box((.035, .05, .85), (x + q, -.4, .95), "walnut", swap=True)
        for q in range(3): box((.56, .09, .6), (x + 1.55 + q * .68, -.4, .2), "mahogany", swap=True, bevel=.012)
with group("N_cabintrim"):
    for i, x in enumerate(cabins):
        for q in (.175, 1.175): box((.05, .1, 2.09), (x + q, -.4, 0), "walnut", swap=True, bevel=.01)
        box((1.05, .1, .06), (x + .675, -.4, 2.04), "walnut", bevel=.01)
        lathe([(0, 0), (.06, 0), (.066, .008), (.055, .014), (0, .014)], (x + 1.3, -.432, 1.5), "brass", 32, rot=(90, 0, 0)); text(str(i + 1), .075, (x + 1.3, -.449, 1.5), "c_1a1208_50_0", "Limelight-Regular", .002)
        box((.04, .012, .012), (x + 1.3, -.44, 1.38), "brass"); box((.12, .006, .035), (x + 1.3, -.436, 1.33), "paper", bevel=0)
    tube([(.4, -1.5, 1.0 - .12), (14.1, -1.5, 1.0 - .12)], .014, "brass", 10, smooth_path=False)
for i, x in enumerate(cabins):
    m = ["velvet_blue", "leather_green", "velvet_red", "c_54396a_90_0"][i]
    with group("B_bunk", (x + 2.2, 1.21, 0)):
        box((2.04, .74, .3), (0, 0, .06), "mahogany", bevel=.012); box((1.98, .7, .16), (0, 0, .36), "linen", bevel=.05, seg=4)
        for s in (-1, 1): box((.05, .76, .62 if s < 0 else .82), (s * 1.02, 0, 0), "mahogany", bevel=.014)
    with group("N_bedding", (x + 2.2, 1.21, 0)):
        hump = lambda u, v: .535 + .05 * sin(pi * v) * (.5 + .5 * sin(u * 8 + i)) + .012 * sin(u * 23 + v * 9 + i)
        grid(lambda u, v: (-1.0 + 1.35 * u, -.37 + .73 * v, hump(u, v) - (.2 * max(0, .08 - v) / .08)), 40, 24, m, uvscale=(1.4, .8), angle=180)
        grid(lambda u, v: (.33 + .16 * u, -.37 + .73 * v, hump(1, v) + .014 + .012 * sin(pi * u)), 6, 20, "linen", angle=180)
        sphere(.2, (.72, 0, .6), "linen", (1.0, 1.45, .42), 28, (0, -12, 0))
    with group("N_tablelamp", (x + .22, 1.42, .74)):
        lathe([(0, 0), (.045, 0), (.045, .01), (.012, .02), (.01, .15), (0, .15)], (0, 0, 0), "brass", 20); lathe([(.05, .13), (.075, .13), (.05, .23), (.04, .23)], (0, 0, 0), "linen", 24)
    with group("N_foldtable", (x + .4, 1.32, 0)):
        box((.68, .5, .03), (0, 0, .71), "walnut", bevel=.008); [tube([(q, .22, .35), (q, -.1, .7)], .012, "brass", 8, smooth_path=False) for q in (-.25, .25)]
    with group("N_hook", (x + 3.24, .35, 1.75), -90): lathe([(0, 0), (.03, 0), (.03, .008), (0, .01)], (0, 0, 0), "brass", 16, rot=(90, 0, 0)); tube([(0, -.01, 0), (0, -.06, -.02), (0, -.07, .03)], .006, "brass")
    with group("N_rack", (x + 2.2, 1.5, 2.0)):
        [tube([(-.9, -y, 0), (.9, -y, 0)], .009, "brass", 8, smooth_path=False) for y in (.0, .1, .2, .3)]; [tube([(q, .08, -.12), (q, -.3, 0)], .01, "brass", 8, smooth_path=False) for q in (-.8, 0, .8)]
# 1: Detective Quill
with group("B_stand", (3.85, -.1, 0)):
    for s in (-1, 1): tube([(s * .24, -.18, 0), (s * .24, .18, .45)], .015, "walnut", smooth_path=False); tube([(s * .24, .18, 0), (s * .24, -.18, .45)], .015, "walnut", smooth_path=False)
    box((.56, .42, .02), (0, 0, .45), "c_6a4a2a_90_0", bevel=.004)
with group("P_suitcase", (3.85, -.1, .47), 180): T.suitcase(.56, .38, .19)
with group("N_coat", (4.16, .35, 1.72), -90): P.coat()
with group("N_hat", (3.0, 1.36, 2.02), 30): P.fedora()
with group("P_ownticket", (1.42, 1.2, .745), 12): card(.16, .08, (0, 0, .002), "d_ticket_quill")
with group("N_book", (1.58, 1.42, .741), -20): box((.13, .19, .03), (0, 0, 0), "c_5a1f1a_70_0", bevel=.004); box((.122, .186, .022), (.006, 0, .004), "paper", bevel=0)
# 2: Professor Thrupp
with group("P_briefcase", (5.6, 1.17, .535), 14): T.suitcase(.44, .3, .11, "leather_green"); [cyl(.011, .012, (q, -.155, .055), "brass", rot=(90, 0, 0), seg=14) for q in (-.03, -.01, .01, .03)]
with group("N_profbooks", (4.72, 1.4, .74)):
    [box((.2 - i * .012, .27 - i * .014, .035), (rnd.uniform(-.01, .01), 0, i * .036), c, bevel=.004, rot=(0, 0, rnd.uniform(-14, 14))) for i, c in enumerate(("c_2a2f4a_70_0", "c_5a1f1a_70_0", "c_1f3a2e_70_0", "c_7a6a4a_80_0"))]
with group("N_slippers", (6.6, .62, 0), 20): [loft([ellipse(q, 0, z, a, b, 20) for z, a, b in ((0, .042, .12), (.03, .046, .125), (.06, .035, .07))], "c_6a2a22_90_0", subsurf=1, angle=180) for q in (-.06, .06)]
with group("N_nightcap", (7.38, 1.21, .78)): lathe([(.085, 0), (.09, .02), (.07, .08), (.03, .16), (0, .2)], (0, 0, 0), "c_c8b48a_95_0", 24, rot=(20, 0, 0)); sphere(.025, (0, -.075, .195), "c_a03a2a_95_0", seg=14)
# 3: Clara Lark
with group("P_photo", (8.22, 1.38, .74), 15): P.picture(.12, .16, "d_photo", "brass", .012)
with group("P_musicbook", (8.02, 1.2, .742), -10): box((.23, .3, .012), (0, 0, 0), "c_24485a_70_0", bevel=.003); card(.21, .28, (0, 0, .0135), "d_musicbook")
with group("N_scarf", (10.86, .35, 1.72), -90): grid(lambda u, v: (-.06 + .14 * u + .02 * sin(v * 6), -.05 - .02 * sin(u * 9), .02 - .95 * v), 14, 16, "c_b0522a_95_0", angle=180)
with group("N_mugs", (8.36, 1.18, .74), 60): P.mug("c_5a7a8a_30_0")
# 4: Lady Blythe
with group("P_catalogue", (11.35, 1.24, .742), 8): box((.2, .28, .01), (0, 0, 0), "paper", bevel=.002); card(.2, .28, (0, 0, .0115), "d_catalogue")
with group("B_stand2", (13.75, -.08, 0)): box((.62, .4, .03), (0, 0, .5), "walnut", bevel=.006); [box((.035, .035, .5), (x, y, 0), "walnut", bevel=.004) for x in (-.27, .27) for y in (-.16, .16)]
def hat(m, band, r=.2):
    S = [(r * 1.0, .012), (r * 1.02, .02), (r * .62, .02), (r * .5, .03), (r * .5, .1), (r * .4, .13), (0, .14)]
    lathe(S, (0, 0, 0), m, 36, scale=(1, 1.08, 1), angle=60); lathe([(r * .515, .025), (r * .52, .06), (r * .505, .062)], (0, 0, 0), band, 36, scale=(1, 1.08, 1))
    for k in range(3): grid(lambda u, v, k=k: (r * .45 + .02 * k + .1 * u, (v - .5) * .05 * sin(pi * min(1, u + .1)) - .1 + .16 * u * k * .5, .06 + .26 * u - .16 * u * u), 10, 2, band, angle=180)
def pin(x, y): tube([(x - .13, y, .055), (x + .14, y + .02, .075)], .0018, "steel", 6, smooth_path=False); sphere(.009, (x + .145, y + .02, .075), "crystal", seg=12)
with group("P_hats", (13.75, -.08, .53)):
    with group("h1", (-.12, .02, 0)): hat("c_54306a_80_0", "c_b89ac8_60_0", .17); pin(0, -.02)
    with group("h2", (.16, -.03, .07), 60): hat("c_1a1a20_70_0", "c_d8c8a0_60_0", .16); pin(0, -.03); pin(0, .03)
    with group("h3", (0, .02, .19), 200): hat("c_7a2436_80_0", "c_d8a0a0_60_0", .15); pin(0, -.03); pin(0, .03)
with group("N_hatboxes", (12.35, .6, 0)): T.hatbox();
with group("N_hatboxes2", (12.36, .59, .2), 40): T.hatbox(.16, .17, "c_3a5a5a_80_0")
with group("N_perfume", (11.12, 1.3, .74)): lathe([(0, 0), (.03, 0), (.036, .03), (.012, .06), (.012, .075), (0, .075)], (0, 0, 0), "crystal", 8, angle=20); sphere(.014, (0, 0, .088), "gold", seg=14)
# ends of the corridor
with group("P_clipboard", (14.245, .45, 1.5), 90):
    box((.24, .012, .34), (0, 0, -.17), "walnut", bevel=.004); card(.21, .29, (0, -.008, -.01), "d_punchlist", rot=(90, 0, 0)); box((.09, .02, .03), (0, -.01, .135), "steel", bevel=.004); tube([(0, 0, .16), (0, .0, .24)], .003, "brass", 6, smooth_path=False)
with group("N_oillamp", (14.9, .2, 2.02)): tube([(0, 0, .5), (0, 0, .16)], .005, "brass", 6, smooth_path=False); lathe([(0, 0), (.05, 0), (.055, .03), (.03, .05)], (0, 0, 0), "brass", 24); lathe([(.03, .05), (.045, .09), (.025, .15)], (0, 0, 0), "glass", 20); sphere(.018, (0, 0, .085), "em_flame", (1, 1, 1.7), 12); lathe([(.07, .15), (.02, .18), (0, .18)], (0, 0, 0), "brass", 24)
with group("B_stool", (.5, 1.1, 0)): cyl(.2, .06, (0, 0, .42), "velvet_red", seg=28, bevel=.02); [tube([(.14 * cos(a), .14 * sin(a), .42), (.18 * cos(a), .18 * sin(a), 0)], .014, "mahogany") for a in (.5, 2.1, 3.7, 5.2)]
with group("P_cat", (.5, 1.1, .48), 65): P.cat()
with group("N_extinguisher", (14.32, -1.42, .5)): lathe([(0, 0), (.07, 0), (.075, .02), (.075, .4), (.03, .47), (.02, .52), (0, .52)], (0, 0, 0), "copper", 24)
T.outside(0, L, -1.1)
export("sleeper")
