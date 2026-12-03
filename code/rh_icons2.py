#!/usr/bin/env python3
"""Rich Habits icon kit v2: original house style.
Signature: every icon sits on a soft round plate; gold is the hero colour; coins are drawn as real 3/4-view cylinders;
cash is shown front-on as fanned bills so it reads as money instantly. Flat two-tone, rounded, no outlines."""
import math, os, subprocess
NAVY, PLATE_N, PLATE_L = '#0A1236', '#16215A', '#EEF1FA'
GOLD, GOLD_D, GOLD_DD, GOLD_L = '#FFC21A', '#E09A00', '#B97E00', '#FFE08A'
CASH, CASH_D, CASH_L, CASH_INK = '#3FC67A', '#24A35D', '#C9F3DA', '#167A43'
CREAM, WHITE, SKY, SKY_D, CORAL, CORAL_D, NAVY_M, NAVY_L = '#F6F1E4', '#FFFFFF', '#E6EAF7', '#C3CBEA', '#FF6B5B', '#E04B3D', '#2B3D8F', '#3D52B8'

def T(x, y, s, fill, txt='$', weight=900, rot=0, sy=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale(1,{sy})"><text x="0" y="{s * 0.36:.1f}" font-family="Inter" font-weight="{weight}" '
            f'font-size="{s}" fill="{fill}" text-anchor="middle">{txt}</text></g>')

def coin3d(cx, top, rx, h):
    ry = rx * 0.38
    ridges = ''.join(f'<rect x="{cx - rx + 8 + i * (2 * rx - 16) / 10:.1f}" y="{top}" width="4" height="{h}" fill="{GOLD_DD}" opacity="0.35"/>' for i in range(11))
    return (f'<ellipse cx="{cx}" cy="{top + h}" rx="{rx}" ry="{ry}" fill="{GOLD_D}"/>'
            f'<rect x="{cx - rx}" y="{top}" width="{2 * rx}" height="{h}" fill="{GOLD_D}"/>{ridges}'
            f'<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="{GOLD}"/>'
            f'<ellipse cx="{cx}" cy="{top}" rx="{rx * 0.74}" ry="{ry * 0.74}" fill="{GOLD_L}"/>'
            + T(cx, top, rx * 0.9, GOLD_D, sy=0.42))

def coin_stack(cx, base, rx, n, h=26):
    return ''.join(coin3d(cx, base - (i + 1) * h, rx, h) for i in range(n))

def bill(cx, cy, rot, detail=True, w=300, h=156):
    out = (f'<g transform="translate({cx},{cy}) rotate({rot})">'
           f'<rect x="{-w / 2}" y="{-h / 2 + 8}" width="{w}" height="{h}" rx="16" fill="{CASH_D}"/>'
           f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="{CASH}"/>'
           f'<rect x="{-w / 2 + 16}" y="{-h / 2 + 16}" width="{w - 32}" height="{h - 32}" rx="10" fill="none" stroke="{CASH_D}" stroke-width="6"/>')
    if detail:
        out += (f'<circle cx="0" cy="0" r="44" fill="{CASH_L}"/>' + T(0, 0, 62, CASH_INK)
                + T(-w / 2 + 48, -h / 2 + 42, 30, CASH_INK, '100', 800) + T(w / 2 - 48, h / 2 - 42, 30, CASH_INK, '100', 800))
    return out + '</g>'

ICONS = {}
def icon(f): ICONS[f.__name__] = f; return f

@icon
def cash():
    return bill(185, 220, -24, False) + bill(200, 212, -10, False) + bill(212, 206, 6)

@icon
def coins():
    return coin_stack(128, 345, 66, 3) + coin_stack(272, 345, 66, 6)

@icon
def money_bag():
    body = 'M140 190 C 66 232 58 350 160 356 L 240 356 C 342 350 334 232 260 190 Z'
    return (f'<path d="{body}" fill="{GOLD}"/>'
            f'<path d="M260 190 C 334 232 342 350 240 356 L 218 356 C 300 334 306 250 236 190 Z" fill="{GOLD_D}"/>'
            f'<path d="M150 188 Q 122 150 146 116 Q 172 136 200 112 Q 228 136 254 116 Q 278 150 250 188 Z" fill="{GOLD}"/>'
            f'<path d="M228 188 Q 262 150 254 116 Q 278 150 250 188 Z" fill="{GOLD_D}"/>'
            f'<rect x="136" y="176" width="128" height="26" rx="13" fill="{NAVY_M}"/>'
            + T(200, 282, 112, NAVY_M))

@icon
def sprout():
    leaf = lambda x, y, l, w, a, c: f'<g transform="translate({x},{y}) rotate({a})"><path d="M0 0 Q {l / 2} {-w} {l} 0 Q {l / 2} {w} 0 0 Z" fill="{c}"/></g>'
    return (coin_stack(200, 360, 96, 3, 30)
            + f'<rect x="194" y="150" width="12" height="125" rx="6" fill="{CASH_D}"/>'
            + leaf(200, 200, 110, 44, -150, CASH) + leaf(200, 175, 110, 44, -32, CASH_D))

@icon
def coin_chart():
    return coin_stack(110, 350, 58, 2, 24) + coin_stack(200, 350, 58, 4, 24) + coin_stack(290, 350, 58, 7, 24)

@icon
def card():
    return (f'<g transform="rotate(-12 230 200)"><rect x="110" y="110" width="250" height="160" rx="22" fill="{CORAL}"/>'
            f'<rect x="110" y="140" width="250" height="34" fill="{CORAL_D}"/></g>'
            f'<rect x="45" y="170" width="280" height="176" rx="22" fill="{NAVY_M}"/>'
            f'<path d="M45 192 A22 22 0 0 1 67 170 L325 170 L325 236 Z" fill="{NAVY_L}"/>'
            f'<rect x="76" y="210" width="58" height="44" rx="9" fill="{GOLD}"/>'
            f'<path d="M84 232 H126 M105 214 V250" stroke="{GOLD_D}" stroke-width="5"/>'
            + ''.join(f'<path d="M{160 + k * 14} 214 a {14 + k * 10} {14 + k * 10} 0 0 1 0 36" fill="none" stroke="{SKY_D}" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
            + f'<rect x="76" y="290" width="160" height="14" rx="7" fill="{SKY_D}" opacity="0.8"/>')

@icon
def house():
    return (f'<rect x="250" y="95" width="40" height="80" rx="6" fill="{NAVY_M}"/>'
            f'<polygon points="62,206 200,92 338,206" fill="{GOLD}"/><polygon points="200,92 338,206 312,206 200,118" fill="{GOLD_D}"/>'
            f'<rect x="96" y="200" width="208" height="156" rx="12" fill="{SKY}"/><rect x="200" y="200" width="104" height="156" fill="{SKY_D}"/>'
            f'<rect x="168" y="264" width="64" height="92" rx="10" fill="{NAVY_M}"/><circle cx="200" cy="300" r="9" fill="{GOLD}"/><rect x="196" y="300" width="8" height="20" fill="{GOLD}"/>'
            f'<rect x="114" y="226" width="42" height="40" rx="7" fill="{NAVY_L}"/><rect x="244" y="226" width="42" height="40" rx="7" fill="{NAVY_L}"/>')

@icon
def wallet():
    return (bill(200, 150, -6, False, 230, 120)
            + f'<rect x="52" y="168" width="296" height="186" rx="30" fill="{NAVY_M}"/>'
            f'<rect x="52" y="168" width="296" height="54" rx="27" fill="{NAVY_L}"/>'
            f'<rect x="232" y="232" width="134" height="72" rx="20" fill="{GOLD}"/><circle cx="270" cy="268" r="13" fill="{GOLD_DD}"/>')

def plated(k, dark):
    plate = PLATE_N if dark else PLATE_L
    return f'<circle cx="200" cy="215" r="178" fill="{plate}"/>{ICONS[k]()}'

def sheet(dark, name):
    keys = list(ICONS); cols = 4; cell = 300; pad = 20
    w = cols * cell + (cols + 1) * pad; rows = math.ceil(len(keys) / cols); h = rows * cell + (rows + 1) * pad
    bg = NAVY if dark else CREAM; tile = NAVY if dark else WHITE
    parts = [f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    for i, k in enumerate(keys):
        x = pad + (i % cols) * (cell + pad); y = pad + (i // cols) * (cell + pad)
        parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="24" fill="{tile}"/>')
        parts.append(f'<g transform="translate({x + 16},{y + 12}) scale({(cell - 32) / 400})">{plated(k, dark)}</g>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(parts)}</svg>'
    os.makedirs('icons2', exist_ok=True); open(f'icons2/{name}.svg', 'w').write(svg)
    subprocess.run(['rsvg-convert', f'icons2/{name}.svg', '-o', f'icons2/{name}.png'], check=True)
    return f'icons2/{name}.png'

if __name__ == '__main__':
    print(sheet(True, 'kit_navy'), sheet(False, 'kit_light'))
