"""Object charts (Isotype style): the to-scale chart is built from the topic's own object.
Each object = a fixed amount, so counts and heights stay true. Flat, rounded, two-tone, house palette."""
import math, json
from rh_shapes import *
from rh_shapes import coin_pile
import rh_icons2 as K

def cup(cx, base, s, body, sleeve, lid):
    """Takeaway coffee cup: tapered body, sleeve band, lid."""
    tw, bw, h = s * 0.78, s * 0.58, s
    top = base - h
    return (f'<path d="M {cx - tw / 2:.1f} {top + s * 0.14:.1f} L {cx + tw / 2:.1f} {top + s * 0.14:.1f} L {cx + bw / 2:.1f} {base} L {cx - bw / 2:.1f} {base} Z" fill="{body}"/>'
            f'<path d="M {cx - tw * 0.47:.1f} {top + s * 0.42:.1f} L {cx + tw * 0.47:.1f} {top + s * 0.42:.1f} L {cx + tw * 0.42:.1f} {top + s * 0.7:.1f} L {cx - tw * 0.42:.1f} {top + s * 0.7:.1f} Z" fill="{sleeve}"/>'
            f'<rect x="{cx - s * 0.46:.1f}" y="{top:.1f}" width="{s * 0.92:.1f}" height="{s * 0.17:.1f}" rx="{s * 0.06:.1f}" fill="{lid}"/>')

# A. $5 a day: one cup vs one year of cups. Cup AREA to scale (365x), so the year cup is ~19x taller.
def coffee_year(tf=(0, 0, 1.0)):
    s1 = 500; s0 = s1 / math.sqrt(365); base = 970; b = []
    cs = distribute([s0 * 0.92, s1 * 0.92], gap=220)
    b.append(cup(cs[0], base, s0, '#C9D1EE', MUTED, WHITE))
    b.append(cup(cs[1], base, s1, GOLD, GOLD_D, '#FFE08A'))
    b.append(K.T(cs[1], base - s1 * 0.56, s1 * 0.2, '#9A6A00', '$'))
    for i, (top_, val) in enumerate([('One day', '$5'), ('One year', '$1,825')]):
        b.append(lbl(cs[i], base + 64, top_, 36, WHITE if i else MUTED))
        b.append(lbl(cs[i], base + 122, val, 48, GOLD if i else WHITE, 900))
    row([(cs[0] - s0 * 0.46, base - s0, cs[0] + s0 * 0.46, base), (cs[1] - s1 * 0.46, base - s1, cs[1] + s1 * 0.46, base)], cs)
    return poster('o1-coffee-year', ''.join(b), [('$5 a day', False), ('is not small.', True)], tf=tf)

def cash_slab(cx, base, w, n, interest_from=None, t=26):
    """A brick of bills seen from the front; each slab = $500. Slabs from interest_from up are coral (money lost to interest)."""
    out = []; full = int(n); part = n - full
    k = 0
    while k < n:
        th = t * (part if k == full else 1)
        if th <= 0.5: break
        y = base - k * t - th
        coral = interest_from is not None and k >= interest_from
        face, edge = ('#FF6B5B', '#E04B3D') if coral else (K.CASH, K.CASH_D)
        out.append(f'<rect x="{cx - w / 2}" y="{y:.1f}" width="{w}" height="{th:.1f}" fill="{face}"/>'
                   f'<rect x="{cx - w / 2}" y="{y + th - 5:.1f}" width="{w}" height="5" fill="{edge}"/>')
        k += 1
    top = base - n * t
    # top bill seen from above (flattened), with seal
    face, ink, edge = ('#FF8A7D', '#B8342A', '#E04B3D') if interest_from is not None and n > interest_from else (K.CASH, K.CASH_INK, K.CASH_D)
    out.append(f'<rect x="{cx - w / 2}" y="{top - 30:.1f}" width="{w}" height="34" rx="6" fill="{face}"/>'
               f'<rect x="{cx - w / 2 + 10}" y="{top - 24:.1f}" width="{w - 20}" height="22" rx="4" fill="none" stroke="{edge}" stroke-width="3"/>'
               f'<ellipse cx="{cx}" cy="{top - 13:.1f}" rx="26" ry="10" fill="{K.CASH_L if face == K.CASH else "#FFD3CD"}"/>')
    # paper band round the middle of the brick
    return ''.join(out)

# B. Credit card: $5,000 borrowed vs $7,798 paid back ($150/month, 22% APR). One slab = $500.
def card_cash(tf=(0, 0, 1.0)):
    bal = 5000; r = 0.22 / 12; paid = 0
    while bal > 0: bal *= 1 + r; p = min(150, bal); bal -= p; paid += p
    w = 250; base = 1010; t = 30; b = []
    cs = distribute([w, w], gap=170)
    n0, n1 = 5000 / 500, paid / 500
    b.append(cash_slab(cs[0], base, w, n0, t=t))
    b.append(cash_slab(cs[1], base, w, n1, interest_from=10, t=t))
    # the card that started it, leaning on the left brick
    b.append(f'<g transform="translate({cs[0] + 6},{base - n0 * t - 30 - 58}) rotate(-6) scale(0.62) translate(-185,-258)">' + K.card() + '</g>')
    for i, (top_, val) in enumerate([('Borrowed', 5000), ('Paid back', paid)]):
        b.append(lbl(cs[i], base + 62, top_, 36, WHITE if i else MUTED))
        b.append(lbl(cs[i], base + 120, f'${val:,.0f}', 48, CORAL if i else WHITE, 900))
    row([(cs[0] - w / 2, base - n0 * t, cs[0] + w / 2, base), (cs[1] - w / 2, base - n1 * t, cs[1] + w / 2, base)], cs)
    return poster('o2-card-cash', ''.join(b), [('Borrow $5,000.', False), ('Pay back $7,798.', True)], tf=tf)

def big_bill(x, y, w, h, face, dark, light, ink, seal_x=0.5):
    return (f'<rect x="{x}" y="{y + 10}" width="{w}" height="{h}" rx="22" fill="{dark}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{face}"/>'
            f'<rect x="{x + 22}" y="{y + 22}" width="{w - 44}" height="{h - 44}" rx="14" fill="none" stroke="{dark}" stroke-width="8"/>'
            f'<circle cx="{x + w * seal_x}" cy="{y + h / 2}" r="{h * 0.27}" fill="{light}"/>'
            + K.T(x + w * seal_x, y + h / 2, h * 0.4, ink))

# C. 50/30/20: one dollar bill cut into three pieces, WIDTHS to scale.
def bill_split(tf=(0, 0, 1.0)):
    gap = 30; bw = W - 2 * M - 2 * gap - 20; bh = 380; y = 520; b = []
    x0 = (W - (bw + 2 * gap)) / 2; parts = [0.5, 0.3, 0.2]; xs = []; acc = 0
    for i, p in enumerate(parts):
        a, c = x0 + acc * bw + i * gap, x0 + (acc + p) * bw + i * gap; xs.append((a, c)); acc += p
        cid = f'bs{i}'; dx = i * gap
        gold = i == 2
        art = big_bill(x0 + dx, y, bw, bh, GOLD if gold else K.CASH, GOLD_D if gold else K.CASH_D, '#FFE9A8' if gold else K.CASH_L, '#9A6A00' if gold else K.CASH_INK, seal_x=0.25)
        b.append(f'<clipPath id="{cid}"><rect x="{a}" y="{y - 5}" width="{c - a}" height="{bh + 20}" rx="{22 if i in (0, 2) else 4}"/></clipPath><g clip-path="url(#{cid})">{art}</g>')
    cs = [(a + c) / 2 for a, c in xs]; base = y + bh + 10
    for i, (name, pct) in enumerate([('Needs', '50%'), ('Wants', '30%'), ('Save', '20%')]):
        b.append(lbl(cs[i], base + 62, name, 36, WHITE if i == 2 else MUTED))
        b.append(lbl(cs[i], base + 120, pct, 48, GOLD if i == 2 else WHITE, 900))
    row([(a, y, c, base) for a, c in xs], cs)
    return poster('o3-bill-split', ''.join(b), [('Every dollar', False), ('gets a job.', True)], tf=tf)

# D. 401(k) match: coins, one coin = $500. You: 6 coins. With the match: 9.
def match_coins(tf=(0, 0, 1.0)):
    rx = 118; hh = 38; base = 1000; b = []
    cs = distribute([2 * rx, 2 * rx], gap=200)
    b.append(coin_pile(cs[0], base, rx, [0, -3, 2, -2, 3, 0], hh=hh))
    b.append(coin_pile(cs[1], base, rx, [0, -3, 2, -2, 3, 0, -2, 3, 0], hh=hh))
    # bracket marking the 3 free coins
    yt = base - 9 * hh - rx * 0.3; yb = base - 6 * hh - rx * 0.3 + 8; xb = cs[1] + rx + 26
    b.append(f'<path d="M {xb - 10} {yt} H {xb} V {yb} H {xb - 10}" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>')
    b.append(lbl(xb + 18, (yt + yb) / 2 + 14, 'Free', 38, GOLD, 900, 'start'))
    for i, (top_, val) in enumerate([('You put in', 3000), ('With the match', 4500)]):
        b.append(lbl(cs[i], base + 92, top_, 36, WHITE if i else MUTED))
        b.append(lbl(cs[i], base + 150, f'${val:,.0f}', 48, GOLD if i else WHITE, 900))
    row([(cs[0] - rx, base - 6 * hh, cs[0] + rx, base), (cs[1] - rx, base - 9 * hh, cs[1] + rx, base)], cs)
    return poster('o4-match-coins', ''.join(b), [('Skip the match,', False), ('skip free money.', True)], tf=tf)

if __name__ == '__main__':
    for fn, o in [(coffee_year, {'asymmetric': True}), (card_cash, {}), (bill_split, {}), (match_coins, {'asymmetric': True})]:
        r = make_image_post(fn, o)
        print(f"{fn.__name__:12s} {r['kind']:20s} renders={r['renders']} failed={r.get('failed', [])}",
              {k: v['value'] for k, v in r['qa']['checks'].items() if not v['pass']})
