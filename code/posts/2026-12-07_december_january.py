"""2026-12-07 22:30 single-panel cartoon (CAUSE AND EFFECT): a worried block-head shrugs beside holiday shopping bags while a JAN calendar waits. Approved parts only: hand_puns person/rr, bag shape from hand_more bnpl_h, wall calendar from hand_puns broke_tuesday, ground, part."""
from rh_hand import *
import rh_shapes as RS
from hand_more import part, ground
from hand_puns import person

def _bag(x0, bottom, w, h, col, seed):
    top = bottom - h; sh = []
    sh.append(S('curve', [[x0 + w * 0.2, top + 4], [x0 + w * 0.2, top - 60], [x0 + w * 0.45, top - 60], [x0 + w * 0.45, top + 4]], seed=seed, strokeWidth=6))
    sh.append(S('curve', [[x0 + w * 0.55, top + 4], [x0 + w * 0.55, top - 50], [x0 + w * 0.8, top - 50], [x0 + w * 0.8, top + 4]], seed=seed + 1, strokeWidth=6))
    sh.append(S('polygon', [[x0, top], [x0 + w, top], [x0 + w - 14, bottom], [x0 + 14, bottom]], fill=col, fillStyle='solid', seed=seed + 2, strokeWidth=5))
    part(x0 - 4, top - 64, x0 + w + 4, bottom + 4)
    return sh

def december_january(tf=(0, 0, 1.0)):
    foot = 1050
    sh = person(290, foot, 'worry', 'shrug', seed=300)
    bags = [(520, 170, 210, CORAL, 401), (705, 150, 170, GOLD, 411)]
    for x0, w, h, col, sd in bags: sh += _bag(x0, foot - 4, w, h, col, sd)
    cx0, cy0, w, h = 690, 430, 250, 280
    sh.append(S('rectangle', cx0, cy0, w, h, fill=WHITE, fillStyle='solid', seed=460, strokeWidth=5))
    sh.append(S('rectangle', cx0, cy0, w, 66, fill=CORAL, fillStyle='solid', seed=461, strokeWidth=5))
    for k in (0, 1): sh.append(S('line', cx0 + 70 + k * 110, cy0 - 20, cx0 + 70 + k * 110, cy0 + 20, seed=462 + k, strokeWidth=8))
    part(cx0 - 10, cy0 - 30, cx0 + w + 10, cy0 + h + 10)
    sh.append(ground(1056, 150, 930))
    body = render(sh) + hlbl(cx0 + w / 2, cy0 + 200, 'JAN', 100, NAVY, on=True)
    body += hlbl(520 + 85, foot - 4 - 80, '$', 72, NAVY, on=True) + hlbl(705 + 75, foot - 4 - 62, '$', 64, NAVY, on=True)
    return poster('2026-12-07-2230-december-january', body, [('December shops.', False), ('January pays.', True)], tf=tf)
