#!/usr/bin/env python3
"""Rich Habits 'Shapes to scale' posters: circles, squares and bars only; flat colour; where numbers are shown the shapes are to scale."""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
W, H, M = 1080, 1350, 96
NAVY, PLATE, GOLD, GOLD_D, CREAM, WHITE, MUTED, CORAL, SKY, GREEN = '#0A1236', '#1A2560', '#FFC21A', '#E09A00', '#F6F1E4', '#FFFFFF', '#8E9BCB', '#FF6B5B', '#7FA6FF', '#3FC67A'
FD = '/usr/share/fonts/opentype/inter/'
os.makedirs('shapes', exist_ok=True)

LABELS = []      # label boxes (device space after transform)
LABEL_META = []  # (text, size, cx, baseline) in layout space
ROWS = []        # [{'shapes': [(x0,y0,x1,y1)], 'labels': [cx,...], 'ground': bool}] in layout space
_WF = {700: 'Inter-Bold.otf', 800: 'Inter-ExtraBold.otf', 900: 'Inter-Black.otf'}
LABEL_ON = set()   # indexes of labels deliberately placed ON an object (exempt from the clearance ring)
def _box(fontpath, size, t, x, y, anchor):
    f = ImageFont.truetype(fontpath, int(size)); a = {'middle': 'ms', 'start': 'ls', 'end': 'rs'}[anchor]
    x0, y0, x1, y1 = f.getbbox(str(t), anchor=a)
    return (int(x + x0 - 3), int(y + y0 - 3), int(x + x1 + 3), int(y + y1 + 3))
def reg_label(box, t, size, y, on=False):
    if on: LABEL_ON.add(len(LABELS))
    LABELS.append(box); LABEL_META.append((str(t), size, (box[0] + box[2]) / 2, y))
def lbl(x, y, t, size=34, fill=MUTED, weight=700, anchor='middle', on=False):
    reg_label(_box(FD + _WF.get(weight, 'Inter-Bold.otf'), size, t, x, y, anchor), t, size, y, on)
    return f'<text x="{x}" y="{y}" font-family="Inter" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{t}</text>'

def distribute(widths, x0=M, x1=W - M, gap=None):
    """Centres for shapes of these widths with EQUAL edge-to-edge gaps; the group is centred between x0 and x1."""
    tot = sum(widths)
    g = gap if gap is not None else (x1 - x0 - tot) / max(1, len(widths) - 1)
    span = tot + g * (len(widths) - 1); x = (x0 + x1) / 2 - span / 2; cs = []
    for w in widths: cs.append(x + w / 2); x += w + g
    return cs

def row(shapes, label_cxs=(), ground=True, grid=False):
    ROWS.append({'shapes': list(shapes), 'labels': list(label_cxs), 'ground': ground, 'grid': grid})

def reset():
    LABELS.clear(); LABEL_META.clear(); ROWS.clear(); LABEL_ON.clear()

HEAD = {'font': 'Inter-Black.otf', 'size': 84, 'underline': False}
# Background theme. 'navy' is the locked default; 'cream' is a light test theme.
THEME = {'name': 'navy'}
LIGHT = {'bg': '#F6F1E4', 'head': '#0A1236', 'hl': '#8A5E00', 'brand_text': '#0A1236'}
def _light_map(body):
    import re
    tmap = {'#FFFFFF': '#0A1236', '#F6F1E4': '#0A1236', '#FFC21A': '#8A5E00', '#8E9BCB': '#5A6690'}
    body = re.sub(r'(<text[^>]*fill=")(#[0-9A-Fa-f]{6})', lambda m: m.group(1) + tmap.get(m.group(2).upper(), m.group(2)), body)
    body = body.replace('stroke="#F6F1E4"', 'stroke="#0A1236"')          # the pen draws in navy on light paper
    body = body.replace('fill="#1A2560"', 'fill="#E2E6F2"')              # dark plates become light plates
    body = body.replace('fill="#050A22"', 'fill="#0A1236"').replace('fill="#0A1236" opacity="0.55"', 'fill="#C9C0A8" opacity="0.7"')
    return body
LAST = {}
def poster(name, body, lines, bg=NAVY, tf=(0, 0, 1.0)):
    light = THEME['name'] == 'cream'
    # guard: any non-default theme or headline renders into shapes/test/, never over an approved reference image
    if light or HEAD != {'font': 'Inter-Black.otf', 'size': 84, 'underline': False}:
        os.makedirs('shapes/test', exist_ok=True); name = 'test/' + name
    if light: body = _light_map(body); bg = LIGHT['bg']
    dx, dy, sc = tf; px, py = W / 2, 800
    LABELS_T = [(int(px + dx + (a - px) * sc), int(py + dy + (b - py) * sc), int(px + dx + (c - px) * sc), int(py + dy + (d_ - py) * sc)) for a, b, c, d_ in LABELS]
    LABELS[:] = LABELS_T
    g = f'<g transform="translate({px + dx},{py + dy}) scale({sc}) translate({-px},{-py})">{body}</g>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{g}</svg>'
    open(f'shapes/{name}.svg', 'w').write(svg)
    subprocess.run(['rsvg-convert', f'shapes/{name}.svg', '-o', f'shapes/{name}.png'], check=True)
    im = Image.open(f'shapes/{name}.png').convert('RGB'); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(HEAD['font'] if HEAD['font'].startswith('/') else FD + HEAD['font'], HEAD['size']); y = 140; boxes = []
    for t, hl in lines:
        d.text((M, y), t, font=f, fill=(LIGHT['hl'] if hl else LIGHT['head']) if light else (GOLD if hl else WHITE)); bb = d.textbbox((M, y), t, font=f); boxes.append(tuple(int(v) for v in bb))
        if hl and HEAD['underline']:  # hand-drawn marker underline under the gold line: bridges the clean type and the sketchy art
            import random; rnd = random.Random(5); x0, x1 = bb[0] + 4, bb[2] - 6; uy = bb[3] + 14
            pts = [(x0 + (x1 - x0) * k / 12, uy - 4 * (k / 12) + rnd.uniform(-2.5, 2.5)) for k in range(13)]
            d.line(pts, fill=GOLD, width=7, joint='curve'); boxes[-1] = (bb[0], bb[1], bb[2], int(uy + 6))
        y += int(HEAD['size'] * 1.17)
    _T = lambda a, b_: (px + dx + (a - px) * sc, py + dy + (b_ - py) * sc)
    shp = [(*_T(a, b_), *_T(c_, d_)) for r in ROWS for (a, b_, c_, d_) in r['shapes']]
    LAST.update(shape_boxes=[tuple(int(v) for v in q) for q in shp], name=name, lines=lines, bg=bg, tf=tf, layout={'labels': list(LABEL_META), 'rows': [dict(r) for r in ROWS], 'scale': sc}, label_boxes=list(LABELS), label_on=sorted(LABEL_ON), text_boxes=boxes, brand_box=(M, H - M - 56, M + 260, H - M), words=sum(len(t.split()) for t, _ in lines))
    s = 56; bx, by = M, H - M - s
    d.rounded_rectangle((bx, by, bx + s, by + s), radius=11, fill=GOLD)
    fb = ImageFont.truetype(FD + 'Inter-Black.otf', 32); bb = fb.getbbox('RH')
    d.text((bx + (s - fb.getlength('RH')) / 2, by + (s - (bb[3] - bb[1])) / 2 - bb[1]), 'RH', font=fb, fill=NAVY)
    d.text((bx + s + 16, by + 12), 'Rich Habits', font=ImageFont.truetype(FD + 'Inter-Bold.otf', 30), fill=LIGHT['brand_text'] if light else WHITE)
    im.save(f'shapes/{name}.png'); return f'shapes/{name}.png'

# 1. Compounding: $1,000 at 7% a year; circle AREA is to scale.
def compounding(tf=(0, 0, 1.0)):
    """Simplest strong version: today vs 40 years, circle AREA to scale, 2 labels each."""
    v0, v1 = 1000.0, 1000 * 1.07 ** 40
    R1 = 250; R0 = R1 * math.sqrt(v0 / v1); base = 930
    cs = distribute([2 * R0, 2 * R1], gap=150); b = []
    b.append(f'<circle cx="{cs[0]:.1f}" cy="{base - R0:.1f}" r="{R0:.1f}" fill="{MUTED}"/>')
    b.append(f'<circle cx="{cs[1]:.1f}" cy="{base - R1:.1f}" r="{R1:.1f}" fill="{GOLD}"/>')
    for i, (cx, top, val) in enumerate([(cs[0], 'Today', v0), (cs[1], 'In 40 years', v1)]):
        b.append(lbl(cx, base + 66, top, 36, WHITE if i else MUTED))
        b.append(lbl(cx, base + 124, f'${val:,.0f}', 48, GOLD if i else WHITE, 900))
    row([(cs[0] - R0, base - 2 * R0, cs[0] + R0, base), (cs[1] - R1, base - 2 * R1, cs[1] + R1, base)], [cs[0], cs[1]])
    row([], [cs[0], cs[1]])
    return poster('s1-compounding', ''.join(b), [('Same $1,000.', False), ('Just more time.', True)], tf=tf), (v0, v1)

def compounding5(tf=(0, 0, 1.0)):
    """Detailed version: 5 decades, equal edge gaps, shared ground line, year under every circle, value only at the ends."""
    yrs = [0, 10, 20, 30, 40]; vals = [1000 * 1.07 ** y for y in yrs]
    rmax = 124; rs = [rmax * math.sqrt(v / vals[-1]) for v in vals]; base = 900
    cs = distribute([2 * r for r in rs], x0=M + 40, x1=W - M - 40); b = []
    for i, (r, cx, yv) in enumerate(zip(rs, cs, yrs)):
        last = i == len(rs) - 1
        b.append(f'<circle cx="{cx:.1f}" cy="{base - r:.1f}" r="{r:.1f}" fill="{GOLD if last else GOLD_D if i else MUTED}"/>')
    # labels only at the ends: start and payoff; the growing circles carry the middle
    for i, (cx, top, val) in enumerate([(cs[0], 'Now', vals[0]), (cs[-1], '40 years', vals[-1])]):
        b.append(lbl(cx, base + 62, top, 34, WHITE if i else MUTED))
        b.append(lbl(cx, base + 116, f'${val:,.0f}', 44, GOLD if i else WHITE, 900))
    row([(cx - r, base - 2 * r, cx + r, base) for cx, r in zip(cs, rs)], [cs[0], cs[-1]])
    return poster('s1b-compounding5', ''.join(b), [('Same $1,000.', False), ('Just more time.', True)], tf=tf), vals

# 2. Pay yourself first: 10 of every 100.
def ten_percent(tf=(0, 0, 1.0)):
    b = []; n = 10; cell = 62; gap = 10; size = n * cell + (n - 1) * gap; x0 = (W - size) / 2; y0 = 430
    for r in range(n):
        for c in range(n):
            gold = r == 0
            b.append(f'<rect x="{x0 + c * (cell + gap)}" y="{y0 + r * (cell + gap)}" width="{cell}" height="{cell}" rx="10" fill="{GOLD if gold else PLATE}"/>')
    return poster('s2-ten-percent', ''.join(b), [('Pay yourself first:', False), ('10 of every 100.', True)], tf=tf)

# 3. Lifestyle creep: income and spending rise together; the gap stays tiny.
def raise_gap(tf=(0, 0, 1.0)):
    b = []; base = 1060; bw = 110; inc = [300, 380, 470, 560]
    cs = distribute([bw] * 4, x0=M + 20, x1=W - M - 20)
    for i, (h, cx) in enumerate(zip(inc, cs)):
        x = cx - bw / 2
        b.append(f'<rect x="{x}" y="{base - h}" width="{bw}" height="{h}" rx="12" fill="{PLATE}"/>')
        b.append(f'<rect x="{x}" y="{base - h + 26}" width="{bw}" height="{h - 26}" rx="12" fill="{CORAL}"/>')
        b.append(f'<rect x="{x}" y="{base - h}" width="{bw}" height="26" rx="8" fill="{GOLD}"/>')
        b.append(lbl(cx, base + 54, ['Job 1', 'Raise', 'Raise', 'Raise'][i], 34))
    row([(cx - bw / 2, base - h, cx + bw / 2, base) for cx, h in zip(cs, inc)], cs)
    LABELS.append((M + 26, 426, M + 60, 460)); LABELS.append((M + 256, 426, M + 290, 460))
    b.append(f'<rect x="{M + 30}" y="430" width="30" height="30" rx="6" fill="{GOLD}"/>' + lbl(M + 76, 458, 'Saved', 34, WHITE, 700, 'start'))
    b.append(f'<rect x="{M + 260}" y="430" width="30" height="30" rx="6" fill="{CORAL}"/>' + lbl(M + 306, 458, 'Spent', 34, WHITE, 700, 'start'))
    return poster('s3-raise-gap', ''.join(b), [('Bigger raise.', False), ('Same tiny gap.', True)], tf=tf)

# 4. Two savers, $200/month at 7% until 65; bar HEIGHT to scale.
def two_savers(tf=(0, 0, 1.0)):
    r = 0.07 / 12; fv = lambda m: 200 * (((1 + r) ** m - 1) / r)
    a, c = fv(40 * 12), fv(30 * 12); hmax = 560; base = 1060; bw = 260; b = []
    cs = distribute([bw, bw], gap=140); boxes = []
    for i, (v, lab) in enumerate([(c, 'Starts at 35'), (a, 'Starts at 25')]):
        h = hmax * v / a; x = cs[i] - bw / 2; boxes.append((x, base - h, x + bw, base))
        b.append(f'<rect x="{x}" y="{base - h:.1f}" width="{bw}" height="{h:.1f}" rx="18" fill="{GOLD if i else PLATE}"/>')
        b.append(lbl(cs[i], base - h - 26, f'${v:,.0f}', 44, GOLD if i else WHITE, 900))
        b.append(lbl(cs[i], base + 54, lab, 34, WHITE))
    row(boxes, cs)
    return poster('s4-two-savers', ''.join(b), [('$200 a month.', False), ('10 years apart.', True)], tf=tf), (a, c)

# 5. Debt snowball: smallest balance first; circles grow as they roll.
def snowball(tf=(0, 0, 1.0)):
    b = [f'<polygon points="{M},{560} {W - M},{1060} {M},{1060}" fill="{PLATE}"/>']
    pts = [(220, 610, 34), (400, 710, 56), (600, 820, 82), (830, 930, 112)]
    for i, (x, y, rr) in enumerate(pts):
        # place circle tangent to slope
        slope = math.atan2(500, W - 2 * M); nx, ny = math.sin(slope), -math.cos(slope)
        yy = 560 + (x - M) * 500 / (W - 2 * M)
        b.append(f'<circle cx="{x + nx * rr:.1f}" cy="{yy + ny * rr:.1f}" r="{rr}" fill="{GOLD if i == 3 else WHITE}" opacity="{1 if i == 3 else 0.35 + i * 0.2}"/>')
    return poster('s5-snowball', ''.join(b), [('Small wins', False), ('roll bigger.', True)], tf=tf)

# 6. Emergency fund: umbrella from a half circle, a bar and squares of rain.
def umbrella():
    cx, cy, R = 540, 790, 300; b = []
    for i in range(9):
        for j in range(10):
            x = 130 + i * 105 + (52 if j % 2 else 0); y = 380 + j * 72
            if x > W - 110: continue
            if abs(x + 7 - cx) < R + 24:
                top = cy - math.sqrt(max(0, (R + 24) ** 2 - (x + 7 - cx) ** 2))
                if y + 40 > top - 16: continue
            b.append(f'<rect x="{x}" y="{y}" width="14" height="40" rx="7" fill="{SKY}"/>')
    b.append(f'<path d="M {cx - R} {cy} A {R} {R} 0 0 1 {cx + R} {cy} Z" fill="{GOLD}"/>')
    b.append(f'<path d="M {cx} {cy - R} A {R / 3} {R} 0 0 1 {cx} {cy} A {R / 3} {R} 0 0 1 {cx} {cy - R} Z" fill="{GOLD_D}"/>')
    b.append(f'<rect x="{cx - 9}" y="{cy}" width="18" height="250" rx="9" fill="{WHITE}"/>')
    b.append(f'<path d="M {cx - 9} {cy + 240} a 45 45 0 0 0 90 0" fill="none" stroke="{WHITE}" stroke-width="18" stroke-linecap="round"/>')
    return poster('s6-umbrella', ''.join(b), [('Rainy days', False), ('are not optional.', True)])

if __name__ == '__main__':
    print(compounding(), ten_percent(), raise_gap(), two_savers(), snowball(), umbrella())

_cid = [0]
def coin_pile(x0, base, rx, offsets, hh=20):
    """Stacked coins, bottom-up. Each coin edge is one curved shape; highlight and ridges are clipped to it."""
    ry = rx * 0.3; out = [f'<ellipse cx="{x0 + 6}" cy="{base + ry * 0.2:.1f}" rx="{rx * 1.15:.1f}" ry="{ry * 0.75:.1f}" fill="#050A22" opacity="0.55"/>']
    for i, dx in enumerate(offsets):
        _cid[0] += 1; cid = f'ce{_cid[0]}'
        x = x0 + dx; top = base - (i + 1) * hh
        edge = (f'M {x - rx} {top} L {x - rx} {top + hh} A {rx} {ry} 0 0 0 {x + rx} {top + hh} '
                f'L {x + rx} {top} A {rx} {ry} 0 0 1 {x - rx} {top} Z')
        ridges = ''.join(f'<rect x="{x - rx * math.cos(math.pi * (k + 0.5) / 18):.1f}" y="{top}" width="{1.2 + 2.2 * math.sin(math.pi * (k + 0.5) / 18):.2f}" height="{hh + ry}" fill="#B97E00" opacity="0.45"/>' for k in range(18))
        out.append(f'<clipPath id="{cid}"><path d="{edge}"/></clipPath>'
                   f'<path d="{edge}" fill="{GOLD_D}"/>'
                   f'<g clip-path="url(#{cid})">{ridges}<rect x="{x - rx}" y="{top}" width="{rx * 0.42:.1f}" height="{hh + ry + 2}" fill="{GOLD}" opacity="0.5"/></g>'
                   f'<path d="M {x - rx} {top + hh} A {rx} {ry} 0 0 0 {x + rx} {top + hh}" fill="none" stroke="#A87200" stroke-width="2"/>'
                   f'<ellipse cx="{x}" cy="{top}" rx="{rx}" ry="{ry}" fill="{GOLD}"/>'
                   + (lambda a, bb_: f'<path d="M {x + a * math.cos(math.radians(150)):.1f} {top + bb_ * math.sin(math.radians(150)):.1f} A {a:.1f} {bb_:.1f} 0 0 0 {x + a * math.cos(math.radians(205)):.1f} {top + bb_ * math.sin(math.radians(205)):.1f}" fill="none" stroke="#FFF1B8" stroke-width="3" stroke-linecap="round" opacity="0.85"/>')(rx * 0.9, ry * 0.9))
    x = x0 + offsets[-1]; top = base - len(offsets) * hh
    out.append(f'<ellipse cx="{x}" cy="{top}" rx="{rx * 0.78:.1f}" ry="{ry * 0.78:.1f}" fill="#FFD95A"/>'
               f'<ellipse cx="{x}" cy="{top}" rx="{rx * 0.78:.1f}" ry="{ry * 0.78:.1f}" fill="none" stroke="{GOLD_D}" stroke-width="3"/>'
               f'<g transform="translate({x},{top}) scale(1,0.42)"><text x="0" y="17" font-family="Inter" font-weight="900" font-size="50" fill="{GOLD_D}" text-anchor="middle">$</text></g>')
    return ''.join(out)

# 6b. Refined umbrella: scalloped hem, alternating panels, tip, one-stroke handle, money kept dry underneath.
def umbrella2(tf=(0, 0, 1.0)):
    cx, cy, R = 540, 760, 330; b = []
    n = 4; w = 2 * R / n; apex = (cx, cy - R)
    hem = [(cx - R + k * w, cy) for k in range(n + 1)]
    canopy = f'M {cx - R} {cy} A {R} {R} 0 0 1 {cx + R} {cy}' + ''.join(f' A {w / 2} {w * 0.32} 0 0 0 {hem[k][0]} {cy}' for k in range(n - 1, -1, -1)) + ' Z'
    # rain: slanted drops, stopping above the canopy and never under it
    for i in range(10):
        for j in range(9):
            x = cx - 441 + i * 98 + (24 if j % 2 else -24); y = 380 + j * 76
            if x > W - 110 or x < 104 or y + 44 > cy + 40: continue
            if abs(x - cx) < R + 30:
                top = cy - math.sqrt(max(0, (R + 30) ** 2 - (x - cx) ** 2))
                if y + 44 > top - 14: continue
            b.append(f'<rect x="{x}" y="{y}" width="12" height="40" rx="6" fill="{SKY}" transform="rotate(14 {x + 6} {y + 20})"/>')
    # one continuous shaft from the tip to the hook, drawn first so the canopy sits over it
    b.append(f'<path d="M {cx} {cy - R - 34} L {cx} {cy + 250} A 44 44 0 0 1 {cx - 88} {cy + 250}" fill="none" stroke="{WHITE}" stroke-width="18" stroke-linecap="round"/>')
    b.append(f'<clipPath id="cn"><path d="{canopy}"/></clipPath><path d="{canopy}" fill="{GOLD}"/>')
    for k in (0, 3):
        far = lambda p: (apex[0] + (p[0] - apex[0]) * 3, apex[1] + (p[1] - apex[1]) * 3)
        a, c = far(hem[k]), far(hem[k + 1])
        b.append(f'<polygon clip-path="url(#cn)" points="{apex[0]},{apex[1]} {a[0]:.1f},{a[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{GOLD_D}"/>')
    # one-stroke shaft and hook (no seam)
    # money kept dry: a short coin stack under the canopy
    b.append(coin_pile(cx + 150, cy + 262, 64, [0, -3, 2, -2, 3, 0]))
    b.append(coin_pile(cx + 268, cy + 262, 64, [2, -2]))
    return poster('s6b-umbrella', ''.join(b), [('Rainy days', False), ('are not optional.', True)], tf=tf)


def build_with_qa(fn, opts=None, max_tries=5):
    """Render -> gate-1 QA -> fit the illustration into the free region (below the headline, above the brand) -> re-render.
    Returns (png, report, tries). Fails closed: the caller must not publish a failing image."""
    import rh_qa
    opts = opts or {}; tf = [0.0, 0.0, 1.0]; rep = None; px, py = W / 2, 800
    for t in range(1, max_tries + 1):
        reset(); out = fn(tuple(tf)); png = out[0] if isinstance(out, tuple) else out
        rep = rh_qa.check(png, LAST['text_boxes'], LAST['brand_box'], LAST['words'], dict(opts, shape_boxes=LAST['shape_boxes'], label_on=LAST['label_on'], **({'bg': LIGHT['bg'], 'text_colors': [LIGHT['head'], LIGHT['hl']]} if THEME['name'] == 'cream' else {})), LAST['label_boxes'], LAST['layout'])
        if rep['pass']: return png, rep, t
        c = rep['checks']
        if any(not c[k]['pass'] for k in ('margins', 'collision', 'balance', 'fill', 'sides')):
            x0, y0, x1, y1 = rep['illus_box']
            # include labels that belong to the illustration
            for (a, b_, c_, d_) in LAST['label_boxes']:
                x0, y0, x1, y1 = min(x0, a), min(y0, b_), max(x1, c_), max(y1, d_)
            top = max(b for _, _, _, b in LAST['text_boxes']) + 50; bottom = LAST['brand_box'][1] - 40
            rx0, rx1 = 80, W - 80
            bw, bh = max(1, x1 - x0), max(1, y1 - y0)
            k = min((rx1 - rx0) / bw, (bottom - top) / bh)
            use_now = max(bw / (rx1 - rx0), bh / (bottom - top))
            if use_now >= 0.7: k = min(k, 1.0)
            k = min(k, 1.4) * 0.97
            sc = tf[2]
            labs = LAST['layout']['labels']
            if labs and sc * k * min(sz for _, sz, _, _ in labs) < rh_qa.LABEL_MIN_PX:
                return png, rep, t  # fitting would make labels unreadable: needs a simpler layout
            cx0 = px + ((x0 + x1) / 2 - px - tf[0]) / sc; cy0 = py + ((y0 + y1) / 2 - py - tf[1]) / sc
            tgx = W / 2; tgy = (top + bottom) / 2
            tf[2] = sc * k; tf[0] = tgx - px - (cx0 - px) * tf[2]; tf[1] = tgy - py - (cy0 - py) * tf[2]
        if any(k in c and not c[k]['pass'] for k in ('legibility', 'words', 'headline_fit', 'contrast', 'labels', 'labels_inside', 'label_clear', 'label_size', 'label_count', 'label_gap', 'align_center', 'ground', 'even_gaps')):
            return png, rep, t  # text, label and alignment problems need a redesign, not a nudge: fail closed
    return png, rep, max_tries


def text_only_fallback(lines, name):
    """The slot was planned as an IMAGE post: keep it an image post, made from the headline alone (lean statement template)."""
    import rh_lean
    text = ' '.join(f'*{t}*' if hl else t for t, hl in lines)
    os.makedirs('shapes/fallback', exist_ok=True)
    return rh_lean.render({'id': name + '-text', 'template': 'statement', 'text': text, 'theme': 'navy'}, 'shapes/fallback')


def make_image_post(fn, opts=None):
    """Planned image post -> illustrated image if it passes gate 1, otherwise a text-only image of the same headline.
    Never downgrades an image slot to a plain/coloured text post."""
    png, rep, tries = build_with_qa(fn, opts)
    if rep['pass']: return {'png': png, 'kind': 'illustrated', 'qa': rep, 'renders': tries}
    fb = text_only_fallback(LAST['lines'], LAST['name'])
    return {'png': fb, 'kind': 'text_image_fallback', 'qa': rep, 'renders': tries,
            'failed': [k for k, v in rep['checks'].items() if not v['pass']]}
