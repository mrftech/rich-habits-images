"""2026-12-06 15:15 object chart (coins to scale, one coin = $100): $100 a month vs $1,200 by December. Approved parts: coin_pile, lbl, distribute, row."""
from rh_shapes import *
from rh_shapes import coin_pile

def holiday_fund_coins(tf=(0, 0, 1.0)):
    rx = 112; hh = 34; base = 1000; b = []
    cs = distribute([2 * rx, 2 * rx], gap=240)
    b.append(coin_pile(cs[0], base, rx, [0], hh=hh))
    b.append(coin_pile(cs[1], base, rx, [0, -3, 2, -2, 3, 0, -2, 3, 0, -3, 2, 0], hh=hh))
    for i, (top_, val) in enumerate([('Each month', '$100'), ('By December', '$1,200')]):
        b.append(lbl(cs[i], base + 92, top_, 36, WHITE if i else MUTED))
        b.append(lbl(cs[i], base + 150, val, 48, GOLD if i else WHITE, 900))
    row([(cs[0] - rx, base - 1 * hh, cs[0] + rx, base), (cs[1] - rx, base - 12 * hh, cs[1] + rx, base)], cs)
    return poster('2026-12-06-holiday-fund-coins', ''.join(b), [('$1,200 in December?', False), ('Or $100 a month.', True)], tf=tf)
