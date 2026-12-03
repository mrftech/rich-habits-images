"""Visual puns and single-panel cartoons, locked hand-drawn style (navy, cream pen, Caveat labels, Inter headline)."""
import math
from rh_hand import *
import rh_shapes as RS
from hand_demo import coin_h
from hand_more import part, ground

def rr(x, y, w, h, r):
    return (f'M {x + r} {y} L {x + w - r} {y} Q {x + w} {y} {x + w} {y + r} L {x + w} {y + h - r} Q {x + w} {y + h} {x + w - r} {y + h} '
            f'L {x + r} {y + h} Q {x} {y + h} {x} {y + h - r} L {x} {y + r} Q {x} {y} {x + r} {y} Z')
def txt(x, y, t, size, fill, anchor='middle', weight=700, font='Caveat'):
    return raw(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{t}</text>')

# P1 MERGE: credit card + prison bars
def card_bars(tf=(0, 0, 1.0)):
    sh = []; x, y, w, h = 220, 560, 640, 400
    sh.append(S('path', rr(x, y, w, h, 40), fill='#2B3D8F', fillStyle='solid', seed=1, strokeWidth=5))
    sh.append(S('path', rr(x + 70, y + 110, 110, 84, 14), fill=GOLD, fillStyle='solid', seed=2, strokeWidth=3.5))
    for g in range(4):
        sh.append(S('line', x + 70 + g * 130, y + 300, x + 160 + g * 130, y + 300, seed=10 + g, stroke='#8E9BCB', strokeWidth=8))
    sh += coin_h(x + w / 2 + 40, y + h / 2 - 20, 74, 3)
    for k in range(7):                                                    # the bars, in front of everything
        bx = x - 10 + k * (w + 20) / 6
        sh.append(S('line', bx, y - 40, bx, y + h + 40, seed=20 + k, strokeWidth=11))
    sh.append(S('line', x - 30, y - 40, x + w + 30, y - 40, seed=30, strokeWidth=11))
    sh.append(S('line', x - 30, y + h + 40, x + w + 30, y + h + 40, seed=31, strokeWidth=11))
    part(x - 40, y - 52, x + w + 40, y + h + 52)
    return poster('p1-card-bars', render(sh), [('Minimum payments.', False), ('Maximum sentence.', True)], tf=tf)

# P2 TWIST: the house wears the ball and chain
def house_chain(tf=(0, 0, 1.0)):
    sh = []
    sh.append(S('polygon', [[250, 650], [430, 490], [610, 650]], fill=CORAL, fillStyle='solid', seed=1, strokeWidth=5))
    sh.append(S('rectangle', 275, 650, 310, 380, fill='#C9D1EE', fillStyle='solid', seed=2, strokeWidth=5))
    sh.append(S('rectangle', 395, 860, 80, 170, fill=GOLD_D, fillStyle='solid', seed=3, strokeWidth=4))
    sh.append(S('rectangle', 310, 700, 80, 80, fill='#7FA6FF', fillStyle='solid', seed=4, strokeWidth=4))
    sh.append(S('rectangle', 480, 700, 80, 80, fill='#7FA6FF', fillStyle='solid', seed=5, strokeWidth=4))
    for k in range(6):                                                    # chain links from the house to the ball
        cx = 600 + k * 34; cy = 1000 + k * 2
        sh.append(S('ellipse', cx, cy, 44 if k % 2 == 0 else 30, 24 if k % 2 == 0 else 30, seed=40 + k, stroke='#C3CBEA', strokeWidth=6))
    sh.append(S('circle', 830, 950, 170, fill='#3D52B8', fillStyle='solid', seed=50, strokeWidth=5))
    sh.append(S('curve', [[778, 912], [790, 890], [812, 880]], seed=51, stroke='#C3CBEA', strokeWidth=6))   # shine
    sh.append(ground(1036, 170, 930))
    part(560, 860, 930, 1046)
    body = render(sh) + hlbl(830, 975, 'DEBT', 50, INK, on=True)
    return poster('p2-house-chain', body, [('Own your home.', False), ("Don't let it own you.", True)], tf=tf)

# P3 CAUSE AND EFFECT: subscriptions shred the paycheck
def shredder(tf=(0, 0, 1.0)):
    sh = []; sx0, sx1, sy0, sy1 = 270, 810, 700, 900
    sh.append(S('rectangle', 380, 470, 320, 250, fill=WHITE, fillStyle='solid', seed=1, strokeWidth=4.5))        # paycheck going in
    sh.append(txt(540, 530, 'PAYCHECK', 46, NAVY, weight=700, font='Inter'))
    sh.append(S('line', 410, 580, 600, 580, seed=2, stroke=MUTED, strokeWidth=5)); sh.append(S('line', 410, 620, 560, 620, seed=3, stroke=MUTED, strokeWidth=5))
    sh.append(txt(660, 640, '$', 70, '#167A43'))
    for k in range(8):                                                    # strips coming out the bottom
        x = 392 + k * 38; L = 90 + (k * 37) % 60
        sh.append(S('rectangle', x, sy1, 26, L, fill=WHITE, fillStyle='solid', seed=10 + k, strokeWidth=3))
    sh.append(S('rectangle', sx0, sy0, sx1 - sx0, sy1 - sy0, fill='#8E9BCB', fillStyle='solid', seed=4, strokeWidth=5))
    sh.append(S('line', 370, sy0 + 2, 710, sy0 + 2, seed=5, stroke=NAVY, strokeWidth=10))
    sh.append(S('circle', 760, 750, 26, fill=CORAL, fillStyle='solid', seed=6, strokeWidth=3))
    part(sx0 - 10, 460, sx1 + 10, 1010)
    body = render(sh) + hlbl(540, 830, 'Subscriptions', 72, NAVY, on=True)
    return poster('p3-shredder', body, [('Old subscriptions', False), ('shred your paycheck.', True)], tf=tf)

# P4 SWAP: the hamster is a piggy bank
def piggy_wheel(tf=(0, 0, 1.0)):
    sh = []; cx, cy, R = 540, 730, 280
    sh.append(S('line', cx, cy, 400, 1045, seed=1, strokeWidth=7)); sh.append(S('line', cx, cy, 680, 1045, seed=2, strokeWidth=7))
    sh.append(S('circle', cx, cy, 2 * R, seed=3, strokeWidth=10, stroke='#C3CBEA'))
    sh.append(S('circle', cx, cy, 2 * R - 40, seed=4, strokeWidth=4, stroke='#C3CBEA'))
    for k in range(6):
        a = k * math.pi / 3 + 0.3; sh.append(S('line', cx + 14 * math.cos(a), cy + 14 * math.sin(a), cx + (R - 22) * math.cos(a), cy + (R - 22) * math.sin(a), seed=10 + k, stroke='#8E9BCB', strokeWidth=3))
    sh.append(S('circle', cx, cy, 30, fill='#C3CBEA', fillStyle='solid', seed=5, strokeWidth=3))
    # the piggy, running on the inside of the rim (scaled up so it reads at phone size)
    g = 1.45; px, py = cx, cy + R - 26 - 40 - 75 * g
    def P(dx, dy): return px + dx * g, py + dy * g
    for k, (lx, ang) in enumerate([(-55, -30), (-25, 25), (25, -25), (55, 30)]):     # running legs, drawn first, clearly below the body
        x0, y0 = P(lx, 50); sh.append(S('line', x0, y0, x0 + 40 * g * math.sin(math.radians(ang)), y0 + 56 * g, seed=20 + k, stroke='#E04B3D', strokeWidth=16))
    sh.append(S('ellipse', *P(0, 0), 220 * g, 150 * g, fill='#FF8A7D', fillStyle='solid', seed=6, strokeWidth=5))
    sh.append(S('polygon', [list(P(30, -66)), list(P(58, -108)), list(P(74, -58))], fill='#FF8A7D', fillStyle='solid', seed=7, strokeWidth=4))
    sh.append(S('ellipse', *P(112, 2), 44 * g, 52 * g, fill='#FFD3CD', fillStyle='solid', seed=8, strokeWidth=4))
    sh.append(S('circle', *P(106, -6), 10, fill=NAVY, fillStyle='solid', seed=9, strokeWidth=1)); sh.append(S('circle', *P(118, 10), 10, fill=NAVY, fillStyle='solid', seed=10, strokeWidth=1))
    sh.append(S('circle', *P(58, -28), 15, fill=NAVY, fillStyle='solid', seed=11, strokeWidth=1))
    sh.append(S('line', *P(-40, -70), *P(10, -72), seed=12, stroke=NAVY, strokeWidth=11))
    sh.append(S('curve', [list(P(-108, -10)), list(P(-132, -30)), list(P(-120, -46)), list(P(-138, -50))], seed=13, stroke='#E04B3D', strokeWidth=6))
    for k in range(3):                                                    # sweat / motion
        sh.append(S('line', px - 190 - k * 6, py - 40 + k * 36, px - 236 - k * 6, py - 40 + k * 36, seed=30 + k, strokeWidth=5))
    sh.append(ground(1048, 300, 780))
    part(cx - R - 60, cy - R - 10, cx + R + 10, 1058)
    return poster('p4-piggy-wheel', render(sh), [('Bigger paycheck.', False), ('Same wheel.', True)], tf=tf)

# P5 MERGE: the shopping app is a slot machine
def phone_slot(tf=(0, 0, 1.0)):
    sh = []; x, y, w, h = 320, 470, 420, 590
    sh.append(S('line', x + w, y + 190, x + w + 80, y + 100, seed=1, strokeWidth=10, stroke='#C3CBEA'))     # lever
    sh.append(S('circle', x + w + 86, y + 92, 50, fill=CORAL, fillStyle='solid', seed=2, strokeWidth=4))
    sh.append(S('path', rr(x, y, w, h, 54), fill='#2B3D8F', fillStyle='solid', seed=3, strokeWidth=5))
    sh.append(S('path', rr(x + 26, y + 60, w - 52, h - 120, 18), fill='#E6EAF7', fillStyle='solid', seed=4, strokeWidth=3))
    sh.append(S('line', x + w / 2 - 40, y + 32, x + w / 2 + 40, y + 32, seed=5, stroke='#8E9BCB', strokeWidth=8))
    rw, gap = 104, 14; rx0 = x + (w - 3 * rw - 2 * gap) / 2; ry0 = y + 150; rh = 150
    for k in range(3):
        rx = rx0 + k * (rw + gap)
        sh.append(S('rectangle', rx, ry0, rw, rh, fill=WHITE, fillStyle='solid', seed=10 + k, stroke=NAVY, strokeWidth=3.5))
        mx, my = rx + rw / 2, ry0 + rh / 2
        if k == 0:   # cart
            sh.append(S('polygon', [[mx - 34, my - 22], [mx + 34, my - 22], [mx + 24, my + 14], [mx - 26, my + 14]], fill=GOLD, fillStyle='solid', seed=20, stroke=NAVY, strokeWidth=3))
            sh.append(S('circle', mx - 16, my + 30, 14, fill=NAVY, fillStyle='solid', seed=21, strokeWidth=1)); sh.append(S('circle', mx + 16, my + 30, 14, fill=NAVY, fillStyle='solid', seed=22, strokeWidth=1))
        elif k == 1:  # bag
            sh.append(S('rectangle', mx - 30, my - 18, 60, 56, fill=CORAL, fillStyle='solid', seed=23, stroke=NAVY, strokeWidth=3))
            sh.append(S('arc', mx, my - 18, 36, 44, math.pi, 2 * math.pi, False, seed=24, stroke=NAVY, strokeWidth=3))
        else:         # box
            sh.append(S('rectangle', mx - 32, my - 26, 64, 56, fill=GOLD_D, fillStyle='solid', seed=25, stroke=NAVY, strokeWidth=3))
            sh.append(S('line', mx, my - 26, mx, my + 30, seed=26, stroke=NAVY, strokeWidth=3))
    by = ry0 + rh + 70
    sh.append(S('path', rr(x + 70, by, w - 140, 84, 40), fill=CORAL, fillStyle='solid', seed=30, strokeWidth=3.5, stroke=NAVY))
    part(x - 10, y - 10, x + w + 120, y + h + 10)
    body = render(sh) + hlbl(x + w / 2, by + 60, 'BUY NOW', 54, WHITE, on=True)
    return poster('p5-phone-slot', body, [('Your shopping app', False), ('is a slot machine.', True)], tf=tf)

# P6 MERGE: the price tag is a clock
def tag_clock(tf=(0, 0, 1.0)):
    sh = []; cx, cy = 600, 770
    sh.append(S('curve', [[330, 770], [250, 690], [230, 600], [180, 520]], seed=1, strokeWidth=4))               # string
    sh.append(S('polygon', [[290, 770], [400, 600], [900, 600], [900, 940], [400, 940]], fill=GOLD, fillStyle='solid', seed=2, strokeWidth=5))
    sh.append(S('circle', 360, 770, 44, fill=NAVY, fillStyle='solid', seed=3, strokeWidth=4))
    sh.append(S('circle', cx + 40, cy, 300, fill=CREAM, fillStyle='solid', seed=4, stroke=NAVY, strokeWidth=5))
    for k in range(12):
        a = k * math.pi / 6; r0, r1 = (118, 140) if k % 3 else (104, 140)
        sh.append(S('line', cx + 40 + r0 * math.sin(a), cy - r0 * math.cos(a), cx + 40 + r1 * math.sin(a), cy - r1 * math.cos(a), seed=10 + k, stroke=NAVY, strokeWidth=5 if k % 3 else 8))
    sh.append(S('line', cx + 40, cy, cx + 40, cy - 106, seed=30, stroke=NAVY, strokeWidth=8))
    sh.append(S('line', cx + 40, cy, cx + 40 + 72, cy + 30, seed=31, stroke=CORAL, strokeWidth=9))
    sh.append(S('circle', cx + 40, cy, 22, fill=NAVY, fillStyle='solid', seed=32, strokeWidth=2))
    part(170, 510, 910, 950)
    return poster('p6-tag-clock', render(sh), [('Every price tag', False), ('is a clock.', True)], tf=tf)

# ---------- single-panel cartoons: a hand-drawn block-head (brand link) ----------
def person(x, foot, mood='worry', arms='shrug', seed=200, shirt='#7FA6FF', pockets=False):
    """Block-head character, ~520 px tall. x = centre, foot = ground y."""
    sh = []; hs = 150; bw, bh = 150, 210; ly = foot - 150; by = ly - bh; hy = by - hs - 6
    sh.append(S('line', x - 30, ly, x - 34, foot - 8, seed=seed, strokeWidth=10)); sh.append(S('line', x + 30, ly, x + 34, foot - 8, seed=seed + 1, strokeWidth=10))
    sh.append(S('ellipse', x - 44, foot - 6, 56, 20, fill=NAVY, fillStyle='solid', seed=seed + 2, strokeWidth=4)); sh.append(S('ellipse', x + 44, foot - 6, 56, 20, fill=NAVY, fillStyle='solid', seed=seed + 3, strokeWidth=4))
    if arms == 'shrug':
        sh.append(S('curve', [[x - bw / 2, by + 30], [x - bw / 2 - 60, by + 40], [x - bw / 2 - 90, by - 30]], seed=seed + 4, strokeWidth=10))
        sh.append(S('curve', [[x + bw / 2, by + 30], [x + bw / 2 + 60, by + 40], [x + bw / 2 + 90, by - 30]], seed=seed + 5, strokeWidth=10))
        hands = [(x - bw / 2 - 92, by - 40), (x + bw / 2 + 92, by - 40)]
    elif arms == 'pockets':  # pulling both trouser pockets inside out: arms down and out, white pocket linings in the hands
        hands = [(x - bw / 2 - 70, ly + 10), (x + bw / 2 + 70, ly + 10)]
        for sx, (hx, hy_) in zip((-1, 1), hands):
            sh.append(S('polygon', [[x + sx * (bw / 2 - 20), ly - 30], [x + sx * (bw / 2 - 20), ly + 10], [hx + sx * 10, hy_ + 34], [hx + sx * 20, hy_ - 14]], fill=WHITE, fillStyle='solid', seed=seed + 20 + (sx > 0), strokeWidth=4))
        sh.append(S('curve', [[x - bw / 2, by + 30], [x - bw / 2 - 50, by + 120], hands[0]], seed=seed + 4, strokeWidth=10))
        sh.append(S('curve', [[x + bw / 2, by + 30], [x + bw / 2 + 50, by + 120], hands[1]], seed=seed + 5, strokeWidth=10))
    else:  # push: both arms forward to the right
        sh.append(S('line', x + bw / 2 - 10, by + 40, x + bw / 2 + 120, by + 90, seed=seed + 4, strokeWidth=10))
        sh.append(S('line', x + bw / 2 - 30, by + 60, x + bw / 2 + 110, by + 110, seed=seed + 5, strokeWidth=10))
        hands = [(x + bw / 2 + 124, by + 92), (x + bw / 2 + 114, by + 112)]
    for k, (hx, hy_) in enumerate(hands): sh.append(S('circle', hx, hy_, 30, fill=CREAM, fillStyle='solid', seed=seed + 6 + k, strokeWidth=3))
    sh.insert(0, S('rectangle', x - bw / 2, by, bw, bh, fill=shirt, fillStyle='solid', seed=seed + 8, strokeWidth=5))
    if pockets and arms != 'pockets':
        for sx in (-1, 1):
            px0 = x + sx * (bw / 2 - 6)
            sh.append(S('polygon', [[px0 - 22, ly - 6], [px0 + 22, ly - 6], [px0 + sx * 30 + 14, ly + 50], [px0 + sx * 30 - 18, ly + 46]], fill=WHITE, fillStyle='solid', seed=seed + 9 + (sx > 0), strokeWidth=3.5))
    sh.append(S('rectangle', x - hs / 2, hy, hs, hs, fill=CREAM, fillStyle='solid', seed=seed + 11, strokeWidth=5))
    ey = hy + hs * 0.45
    sh.append(S('circle', x - 32, ey, 16, fill=NAVY, fillStyle='solid', seed=seed + 12, strokeWidth=1)); sh.append(S('circle', x + 32, ey, 16, fill=NAVY, fillStyle='solid', seed=seed + 13, strokeWidth=1))
    if mood == 'worry':
        sh.append(S('line', x - 50, ey - 24, x - 18, ey - 38, seed=seed + 14, stroke=NAVY, strokeWidth=5)); sh.append(S('line', x + 50, ey - 24, x + 18, ey - 38, seed=seed + 15, stroke=NAVY, strokeWidth=5))
        sh.append(S('curve', [[x - 26, ey + 48], [x - 8, ey + 36], [x + 8, ey + 46], [x + 26, ey + 36]], seed=seed + 16, stroke=NAVY, strokeWidth=5))
    else:  # happy
        sh.append(S('arc', x, ey + 30, 60, 40, 0, math.pi, False, seed=seed + 16, stroke=NAVY, strokeWidth=5))
    part(x - 200, hy - 10, x + 240, foot + 12)
    return sh

# C1 Paid Friday, broke Tuesday
def broke_tuesday(tf=(0, 0, 1.0)):
    sh = person(370, 1050, 'worry', 'pockets')
    cx0, cy0, w, h = 640, 520, 270, 300
    sh.append(S('rectangle', cx0, cy0, w, h, fill=WHITE, fillStyle='solid', seed=60, strokeWidth=5))
    sh.append(S('rectangle', cx0, cy0, w, 70, fill=CORAL, fillStyle='solid', seed=61, strokeWidth=5))
    for k in (0, 1): sh.append(S('line', cx0 + 80 + k * 110, cy0 - 20, cx0 + 80 + k * 110, cy0 + 20, seed=62 + k, strokeWidth=8))
    sh.append(ground(1056, 160, 930))
    part(cx0 - 10, cy0 - 30, cx0 + w + 10, cy0 + h + 10)
    body = render(sh) + hlbl(cx0 + w / 2, cy0 + 210, 'TUE', 110, NAVY, on=True)
    return poster('c1-broke-tuesday', body, [('Paid on Friday.', False), ('Broke by Tuesday.', True)], tf=tf)

# C2 The sale trap
def sale_trap(tf=(0, 0, 1.0)):
    sh = person(300, 1050, 'happy', 'push', shirt='#3FC67A')
    # cart full of stuff
    cx0 = 560
    for k, (bx, bw_, bh_, col) in enumerate([(590, 90, 120, CORAL), (680, 110, 150, GOLD), (790, 80, 100, '#7FA6FF'), (640, 70, 70, GOLD_D)]):
        sh.append(S('rectangle', bx, 820 - bh_, bw_, bh_ + 20, fill=col, fillStyle='solid', seed=70 + k, strokeWidth=4))
    sh.append(S('polygon', [[cx0, 820], [900, 820], [860, 960], [600, 960]], fill='#C3CBEA', fillStyle='solid', seed=80, strokeWidth=5))
    for k in range(5): sh.append(S('line', 620 + k * 56, 830, 630 + k * 48, 950, seed=81 + k, stroke='#8E9BCB', strokeWidth=3))
    sh.append(S('line', cx0, 820, 520, 780, seed=86, strokeWidth=8))                               # handle
    sh.append(S('circle', 640, 1010, 60, fill=NAVY, fillStyle='solid', seed=87, strokeWidth=5)); sh.append(S('circle', 830, 1010, 60, fill=NAVY, fillStyle='solid', seed=88, strokeWidth=5))
    # sale sign hanging above
    sh.append(S('line', 640, 400, 680, 470, seed=90, strokeWidth=4)); sh.append(S('line', 880, 400, 840, 470, seed=91, strokeWidth=4))
    sh.append(S('rectangle', 600, 470, 320, 130, fill=CORAL, fillStyle='solid', seed=92, strokeWidth=5))
    sh.append(ground(1046, 150, 930))
    part(500, 390, 930, 1050)
    body = render(sh) + hlbl(760, 568, 'SALE', 96, NAVY, on=True)
    return poster('c2-sale-trap', body, [("Didn't save $50.", False), ('Spent $50.', True)], tf=tf)

ALL = [(card_bars, {}), (house_chain, {'asymmetric': True}), (shredder, {}), (piggy_wheel, {}), (phone_slot, {}), (tag_clock, {'asymmetric': True}),
       (broke_tuesday, {'asymmetric': True}), (sale_trap, {'asymmetric': True})]
if __name__ == '__main__':
    import sys
    pick = sys.argv[1:] or [f.__name__ for f, _ in ALL]
    for fn, o in ALL:
        if fn.__name__ not in pick: continue
        r = make_image_post(fn, o)
        print(f"{fn.__name__:14s} {r['kind']:20s} r={r['renders']}", {k: v['value'] for k, v in r['qa']['checks'].items() if not v['pass']})
