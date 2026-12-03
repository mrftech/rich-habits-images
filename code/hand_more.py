import math
from rh_hand import *
import rh_shapes as RS
from hand_demo import coin_h

def part(x0, y0, x1, y1): RS.row([(x0, y0, x1, y1)], [], ground=False)  # intended small part
def ground(y=1050, x0=150, x1=930, seed=3):
    part(x0 - 4, y - 10, x1 + 4, y + 10); return S('line', x0, y, x1, y, seed=seed, strokeWidth=4)

# 1. Emergency fund: umbrella keeps the savings dry
def umbrella_h(tf=(0, 0, 1.0)):
    cx, hem, R, top = 540, 720, 330, 470; sh = []
    ctop = lambda x: hem - (hem - top) * math.sqrt(max(0, 1 - ((x - cx) / R) ** 2))
    for i, x in enumerate(range(130, 960, 82)):                    # rain, only where it is not sheltered
        for j, y in enumerate(range(400, 1000, 110)):
            xx = x + (37 if j % 2 else 0)
            if cx - R - 30 < xx < cx + R + 30 and y + 40 > ctop(min(max(xx, cx - R), cx + R)) - 25: continue
            if xx > 960: continue
            part(xx - 22, y - 4, xx + 4, y + 44); sh.append(S('line', xx, y, xx - 16, y + 38, seed=100 + i * 10 + j, stroke=SKY, strokeWidth=4))
    n = 4; w = 2 * R / n
    d = f'M {cx - R} {hem} A {R} {hem - top} 0 0 1 {cx + R} {hem}' + ''.join(f' A {w / 2} {w * 0.3} 0 0 0 {cx + R - (k + 1) * w} {hem}' for k in range(n)) + ' Z'
    sh.append(S('line', cx, top - 34, cx, 990, seed=21, strokeWidth=7))   # shaft runs through the canopy
    sh.append(S('path', d, fill=GOLD, fillStyle='solid', seed=22, strokeWidth=5))
    for k in (1, 2, 3):
        hx = cx - R + k * w
        sh.append(S('curve', [[cx, top + 4], [cx + (hx - cx) * 0.45, top + 90], [hx, hem]], seed=30 + k, stroke=GOLD_D, strokeWidth=4))
    sh.append(S('curve', [[cx, 985], [cx, 1032], [cx + 56, 1036], [cx + 60, 994]], seed=24, strokeWidth=7))   # J handle
    for k in range(4):                                                 # dry savings under the umbrella
        sh.append(S('ellipse', 400, 1036 - k * 22, 130, 40, fill=GOLD, fillStyle='solid', seed=50 + k, strokeWidth=3.5))
    sh.append(ground(1052, 170, 910))
    body = render(sh) + hlbl(cx, 650, 'Emergency fund', 60, NAVY, on=True)
    part(330, 960, 470, 1060)
    return poster('h3-umbrella', body, [('Rainy days', False), ("aren't optional.", True)], tf=tf)

# 2. Start early: a snowball that grows as it rolls
def snowball_h(tf=(0, 0, 1.0)):
    x0, y0, x1, y1 = 140, 540, 940, 1040; th = math.atan2(y1 - y0, x1 - x0); nx, ny = math.sin(th), -math.cos(th)
    slope = lambda x: y0 + (x - x0) * (y1 - y0) / (x1 - x0); sh = []
    sh.append(S('polygon', [[x0, y0], [x1, y1], [x0, y1]], fill=PLATE, fillStyle='solid', seed=5, strokeWidth=4.5))
    balls = [(250, 26), (420, 44), (630, 70), (835, 104)]
    for i, (x, r) in enumerate(balls):
        bx, by = x + nx * r, slope(x) + ny * r
        for m in range(2):                                             # motion marks behind each ball
            ox = bx - r - 18 - m * 16; oy = by - 10 + m * 18
            sh.append(S('line', ox, oy, ox - 22 - r * 0.2, oy - 14 - r * 0.12, seed=70 + i * 3 + m, strokeWidth=3.5)); part(ox - 50, oy - 30, ox + 2, oy + 4)
        sh.append(S('circle', bx, by, 2 * r, fill=WHITE, fillStyle='solid', stroke='#C9D1EE', seed=40 + i, strokeWidth=4))
        part(bx - r - 6, by - r - 6, bx + r + 6, by + r + 6)
    body = render(sh)
    body += hlbl(250 + nx * 26 + 30, slope(250) - 110, 'Today', 56, INK)
    body += hlbl(835 + nx * 104 - 10, slope(835) - 230, 'Years later', 56, GOLD)
    return poster('h4-snowball', body, [('Start small.', False), ('Let it roll.', True)], tf=tf)

# 3. Scams: a $100 bill on a fishing hook
def bait_h(tf=(0, 0, 1.0)):
    sh = []; wy = 500
    waves = 'M 110 %d ' % wy + ''.join(f'Q {110 + 55 * (2 * k + 1)} {wy - 16 if k % 2 else wy + 16} {110 + 110 * (k + 1)} {wy} ' for k in range(8))
    sh.append(S('path', waves + f'L 990 1090 L 110 1090 Z', fill=PLATE, fillStyle='solid', seed=8, stroke='none', strokeWidth=0.01))
    sh.append(S('path', waves, seed=7, strokeWidth=4.5))
    sh.append(S('line', 560, 400, 560, 668, seed=9, strokeWidth=3))   # line from above the water
    for k, (bx, by, r) in enumerate([(300, 700, 10), (330, 640, 7), (790, 880, 12), (820, 820, 8), (300, 960, 8)]):
        sh.append(S('circle', bx, by, 2 * r, seed=80 + k, stroke=SKY, strokeWidth=3)); part(bx - r - 6, by - r - 6, bx + r + 6, by + r + 6)
    # the bait: a bill hanging on the hook (drawn first, the hook passes over it)
    bw, bh = 280, 140; bcx, bcy = 560, 880
    sh.append(raw(f'<g transform="rotate(-8 {bcx} {bcy})">'))
    sh.append(S('rectangle', bcx - bw / 2, bcy - bh / 2, bw, bh, fill='#3FC67A', fillStyle='solid', seed=60, strokeWidth=4))
    sh.append(S('rectangle', bcx - bw / 2 + 16, bcy - bh / 2 + 16, bw - 32, bh - 32, stroke='#167A43', seed=61, strokeWidth=3))
    sh.append(S('circle', bcx, bcy, 76, fill='#C9F3DA', fillStyle='solid', stroke='#167A43', seed=62, strokeWidth=3))
    sh.append(raw(f'<text x="{bcx}" y="{bcy + 20}" font-family="Caveat" font-weight="700" font-size="62" fill="#167A43" text-anchor="middle">$</text></g>'))
    sh.append(S('circle', 560, 680, 26, seed=63, strokeWidth=5))                 # hook eye
    sh.append(S('curve', [[560, 693], [560, 800], [560, 900], [560, 960], [610, 1000], [655, 960], [655, 900]], seed=64, stroke='#C3CBEA', strokeWidth=9))
    sh.append(S('line', 655, 900, 632, 926, seed=65, stroke='#C3CBEA', strokeWidth=8))  # barb
    body = render(sh)
    return poster('h5-bait', body, [('Too good to be true?', False), ("It's bait.", True)], tf=tf)

# 4. Price tags are time tags: hourglass with gold sand
def hourglass_h(tf=(0, 0, 1.0)):
    cx = 340; t, b = 470, 1030; sh = []
    sh.append(S('line', cx - 150, t + 20, cx - 150, b - 20, seed=11, strokeWidth=7)); sh.append(S('line', cx + 150, t + 20, cx + 150, b - 20, seed=12, strokeWidth=7))
    sh.append(S('polygon', [[cx - 125, t + 30], [cx + 125, t + 30], [cx + 18, (t + b) / 2], [cx + 125, b - 30], [cx - 125, b - 30], [cx - 18, (t + b) / 2]], fill='#C9D1EE', fillStyle='solid', seed=13, strokeWidth=4.5))
    m = (t + b) / 2
    sh.append(S('polygon', [[cx - 70, t + 130], [cx + 70, t + 130], [cx + 14, m - 8], [cx - 14, m - 8]], fill=GOLD, fillStyle='solid', seed=14, strokeWidth=3.5))
    sh.append(S('line', cx, m - 6, cx, b - 120, seed=15, stroke=GOLD, strokeWidth=6))
    sh.append(S('polygon', [[cx - 118, b - 32], [cx - 30, b - 115], [cx + 30, b - 115], [cx + 118, b - 32]], fill=GOLD, fillStyle='solid', seed=16, strokeWidth=3.5))
    sh.append(S('rectangle', cx - 175, t - 6, 350, 40, fill=GOLD_D, fillStyle='solid', seed=17, strokeWidth=4.5))
    sh.append(S('rectangle', cx - 175, b - 34, 350, 40, fill=GOLD_D, fillStyle='solid', seed=18, strokeWidth=4.5))
    body = render(sh)
    body += hlbl(590, 700, '$80 shoes', 84, INK, 'start')
    body += hlbl(590, 820, '= 4 hours', 96, GOLD, 'start')
    body += hlbl(590, 900, 'at $20/hour', 52, MUTED, 'start')
    return poster('h6-hourglass', body, [('Price tags', False), ('are time tags.', True)], tf=tf)

# 5. Buy now, pay later: a bag with a receipt that runs to the floor and keeps going
def bnpl_h(tf=(0, 0, 1.0)):
    sh = []; bx0, bx1, by0, by1 = 200, 520, 640, 1000
    sh.append(S('curve', [[236, 645], [236, 566], [316, 566], [316, 645]], seed=31, strokeWidth=7))
    sh.append(S('curve', [[300, 645], [300, 586], [372, 586], [372, 645]], seed=32, strokeWidth=7))
    # bag first, then the receipt on top: it comes out of the opening, flops over the rim and runs down to the floor
    sh.append(S('polygon', [[bx0, by0], [bx1, by0], [bx1 - 24, by1], [bx0 + 24, by1]], fill=CORAL, fillStyle='solid', seed=33, strokeWidth=5))
    sh.append(S('polygon', [[bx0 + 14, by0], [bx1 - 14, by0], [bx1 - 30, by0 + 22], [bx0 + 30, by0 + 22]], fill='#E04B3D', fillStyle='solid', seed=35, strokeWidth=0.01, stroke='none'))  # dark opening
    rw = 96; fy = 1050; sx = bx1 - 6; top = by0 - 44
    zig = ''.join(f' L {960 - (k % 2) * 14} {fy - rw + k * rw / 6:.1f}' for k in range(7))
    pts = (f'M 420 {by0 + 12} L 420 {top} L {sx + rw} {top} L {sx + rw} {fy - rw} L 960 {fy - rw}' + zig +
           f' L {sx} {fy} L {sx} {top + 54} L 464 {top + 54} L 464 {by0 + 12} Z')
    sh.append(S('path', pts, fill=WHITE, fillStyle='solid', seed=34, strokeWidth=4))
    for k in range(7):                                                # printed lines down the side
        y = top + 100 + k * 46
        sh.append(S('line', sx + 14, y, sx + 14 + (44 if k % 3 else 28), y, seed=110 + k, stroke=MUTED, strokeWidth=4)); part(sx + 6, y - 8, sx + 66, y + 8)
        sh.append(raw(f'<text x="{sx + rw - 12}" y="{y + 9}" font-family="Caveat" font-weight="700" font-size="28" fill="{CORAL}" text-anchor="end">$</text>'))
    for k in range(6):                                                # and along the floor
        x = sx + rw + 30 + k * 46
        sh.append(S('line', x, fy - rw + 22, x, fy - 30, seed=130 + k, stroke=MUTED, strokeWidth=4)); part(x - 8, fy - rw + 14, x + 8, fy - 22)
    sh.append(ground(1052, 150, 980))
    part(414, 586, 980, 1060)
    body = render(sh) + hlbl((bx0 + bx1) / 2, 860, 'NOW', 80, NAVY, on=True)
    return poster('h7-bnpl', body, [('Buy now.', False), ('Pay for months.', True)], tf=tf)

# 6. Choices: a signpost, two roads for the same dollar
def signpost_h(tf=(0, 0, 1.0)):
    sh = []; px = 540
    sh.append(S('rectangle', px - 22, 520, 44, 530, fill='#8E9BCB', fillStyle='solid', seed=41, strokeWidth=4.5))
    sh.append(S('polygon', [[px + 20, 580], [px - 300, 580], [px - 370, 650], [px - 300, 720], [px + 20, 720]], fill=CORAL, fillStyle='solid', seed=42, strokeWidth=5))
    sh.append(S('polygon', [[px - 20, 770], [px + 300, 770], [px + 370, 840], [px + 300, 910], [px - 20, 910]], fill=GOLD, fillStyle='solid', seed=43, strokeWidth=5))
    for k, x in enumerate([250, 830]):                      # grass tufts
        for m, (dx, h) in enumerate([(-20, 34), (0, 50), (20, 34)]):
            sh.append(S('curve', [[x, 1050], [x + dx * 0.4, 1050 - h * 0.6], [x + dx, 1050 - h]], seed=90 + k * 3 + m, stroke='#3FC67A', strokeWidth=5))
        part(x - 30, 990, x + 30, 1056)
    sh.append(ground(1052, 170, 910))
    body = render(sh) + hlbl(px - 160, 670, 'Spend it', 70, NAVY, on=True) + hlbl(px + 150, 860, 'Grow it', 70, NAVY, on=True)
    return poster('h8-signpost', body, [('Every dollar', False), ('picks a road.', True)], tf=tf)

ALL = [(umbrella_h, {}), (snowball_h, {'asymmetric': True}), (bait_h, {}), (hourglass_h, {'asymmetric': True}), (bnpl_h, {'asymmetric': True}), (signpost_h, {})]
if __name__ == '__main__':
    for fn, o in ALL:
        r = make_image_post(fn, o)
        print(f"{fn.__name__:12s} {r['kind']:20s} r={r['renders']}", {k: v['value'] for k, v in r['qa']['checks'].items() if not v['pass']})
