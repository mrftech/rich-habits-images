import math
from rh_hand import *
import rh_shapes as RS

def coin_h(cx, cy, r, seed):
    RS.row([(cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8)], [], ground=False)  # intended small part, not debris
    return [S('circle', cx, cy, 2 * r, fill=GOLD, fillStyle='solid', seed=seed, strokeWidth=3.5),
            raw(f'<text x="{cx}" y="{cy + r * 0.38:.1f}" font-family="Caveat" font-weight="700" font-size="{r * 1.15:.0f}" fill="#9A6A00" text-anchor="middle">$</text>')]

# H1. Leaky bucket: spending leaks
def leaky_bucket(tf=(0, 0, 1.0)):
    cx, top, bot, tw, bw = 540, 600, 1000, 460, 340
    sh = []
    sh.append(S('line', 140, 1050, 940, 1050, seed=3, strokeWidth=4))            # ground
    RS.row([(136, 1040, 944, 1060)], [], ground=False)
    sh.append(S('arc', cx, top - 10, tw * 0.95, 300, math.pi, 2 * math.pi, False, seed=11, strokeWidth=5))  # handle
    sh.append(S('polygon', [[cx - tw / 2, top], [cx + tw / 2, top], [cx + bw / 2, bot], [cx - bw / 2, bot]], fill=SKY, fillStyle='solid', seed=5, strokeWidth=5))
    sh.append(S('ellipse', cx, top, tw, 70, fill=PLATE, fillStyle='solid', seed=9))  # rim / inside
    for i, (x, y) in enumerate([(cx - 120, top - 2), (cx - 40, top - 10), (cx + 50, top - 4), (cx + 130, top + 2), (cx, top + 8)]):
        sh += coin_h(x, y, 30, 20 + i)                                          # money inside
    for i, (x, y) in enumerate([(cx - 60, 470), (cx + 40, 520)]):
        sh += coin_h(x, y, 26, 40 + i)                                          # income dropping in
    # leaks: a clear hole, coins pouring OUT of it in an arc to the ground
    leaks = [(-1, 700, 'Takeout'), (1, 790, 'Fees')]
    labels = []
    for k, (side, y, name) in enumerate(leaks):
        frac = (y - top) / (bot - top); wall = cx + side * (tw / 2 - (tw - bw) / 2 * frac)
        hx = wall - side * 34
        RS.row([(hx - 26, y - 16, hx + 26, y + 16)], [], ground=False)
        sh.append(S('ellipse', hx, y, 52, 30, fill='#050A22', fillStyle='solid', seed=60 + k, strokeWidth=3.5))
        for j in range(4):
            t = j / 3.4; px = hx + side * (28 + 150 * t); py = y + 6 + (1050 - 22 - y - 6) * t ** 1.6
            sh += coin_h(px, py, 22, 70 + k * 5 + j)
        labels.append((hx - side * 44, y + 18, name, 'end' if side > 0 else 'start'))  # written on the bucket, beside its hole
    for k, x in enumerate([214, 248, 832, 866]):                              # coins lost on the ground
        sh += coin_h(x, 1030, 20, 90 + k)
    body = render(sh)
    for (x, y, t, anc) in labels:
        body += hlbl(x, y, t, 64, NAVY, anc, on=True)
    RS.row([(cx - tw / 2, 440, cx + tw / 2, 1050)], [], ground=False)
    return poster('h1-leaky-bucket', body, [('A raise won\'t fix', False), ('a leaky bucket.', True)], tf=tf)

# H2. $5 coffee: hand-drawn cup + hand-lettered math
def coffee_math(tf=(0, 0, 1.0)):
    cx, top, base = 330, 600, 1010; tw, bw = 300, 220; sh = []
    sh.append(S('line', 140, base + 8, 560, base + 8, seed=4))
    for k in range(3):                                                         # steam
        x = cx - 60 + k * 60
        sh.append(S('curve', [[x, top - 40], [x + 16, top - 80], [x - 12, top - 120], [x + 8, top - 160]], seed=30 + k, strokeWidth=4))
    sh.append(S('polygon', [[cx - tw / 2, top + 40], [cx + tw / 2, top + 40], [cx + bw / 2, base], [cx - bw / 2, base]], fill=WHITE, fillStyle='solid', seed=12, stroke=INK))
    f1, f2 = 0.35, 0.68
    def at(f): return tw / 2 - (tw - bw) / 2 * f
    y1, y2 = top + 40 + (base - top - 40) * f1, top + 40 + (base - top - 40) * f2
    sh.append(S('polygon', [[cx - at(f1), y1], [cx + at(f1), y1], [cx + at(f2), y2], [cx - at(f2), y2]], fill=GOLD, fillStyle='solid', seed=13))
    sh.append(S('rectangle', cx - tw / 2 - 18, top, tw + 36, 46, fill='#C9D1EE', fillStyle='solid', seed=14))
    sh.append(S('rectangle', cx - tw / 2 + 10, top - 18, tw - 20, 22, fill='#C9D1EE', fillStyle='solid', seed=15))
    body = render(sh)
    body += hlbl(cx, (y1 + y2) / 2 + 26, '$5', 92, '#9A6A00', on=True)
    body += hlbl(600, 720, '× 365', 110, INK, 'start')
    body += hlbl(600, 880, '= $1,825', 120, GOLD, 'start')
    body += render([S('curve', [[600, 935], [700, 925], [820, 938], [905, 928]], seed=41, stroke=GOLD, strokeWidth=6)])
    RS.row([(cx - tw / 2, top - 160, cx + tw / 2, base)], [], ground=False)
    RS.row([(596, 918, 910, 945)], [], ground=False)
    return poster('h2-coffee-math', body, [('$5 a day', False), ('is not small.', True)], tf=tf)

if __name__ == '__main__':
    for fn, o in [(leaky_bucket, {}), (coffee_math, {'asymmetric': True})]:
        r = make_image_post(fn, o)
        print(fn.__name__, r['kind'], r['renders'], {k: v['value'] for k, v in r['qa']['checks'].items() if not v['pass']})
