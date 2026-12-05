"""2026-12-06 07:30 visual pun (TWIST): the cheese on the mousetrap is a FREE TRIAL. Built from approved parts (rh_hand S/hlbl/raw, part, ground)."""
from rh_hand import *
import rh_shapes as RS
from hand_more import part, ground

def free_trial_trap(tf=(0, 0, 1.0)):
    sh = []
    WOOD, WOOD_D, WIRE = '#B97E00', '#8A5E00', '#C3CBEA'
    # board: top face in light perspective + front edge
    sh.append(S('polygon', [[210, 820], [870, 820], [930, 930], [150, 930]], fill=WOOD, fillStyle='solid', seed=1, strokeWidth=5))
    sh.append(S('rectangle', 150, 930, 780, 70, fill=WOOD_D, fillStyle='solid', seed=2, strokeWidth=5))
    # the cocked kill bar: a U of wire lying back on the left half, springs at the hinge, arm reaching to the trigger
    sh.append(S('path', 'M 520 835 L 250 835 Q 225 835 222 860 L 214 900 Q 210 918 232 918 L 520 918', seed=3, stroke=WIRE, strokeWidth=11))
    for k, y in enumerate((848, 904)):
        sh.append(S('circle', 528, y, 40, fill=WIRE, fillStyle='solid', seed=4 + k, stroke=INK, strokeWidth=3.5))
    sh.append(S('line', 260, 876, 610, 876, seed=6, stroke=WIRE, strokeWidth=7))
    # trigger plate and the bait: a big cheese wedge with holes
    sh.append(S('rectangle', 600, 858, 230, 30, fill=WIRE, fillStyle='solid', seed=7, strokeWidth=4))
    sh.append(S('polygon', [[610, 862], [840, 862], [840, 690]], fill=GOLD, fillStyle='solid', seed=8, strokeWidth=5))
    for k, (hx, hy, r) in enumerate([(790, 800, 34), (735, 838, 22), (812, 735, 18)]):
        sh.append(S('ellipse', hx, hy, r * 1.4, r, fill=GOLD_D, fillStyle='solid', seed=20 + k, strokeWidth=2.5))
    # a cocktail-pick flag stuck in the cheese
    sh.append(S('line', 800, 760, 760, 500, seed=9, strokeWidth=6))
    sh.append(S('polygon', [[762, 510], [430, 470], [420, 600], [745, 615]], fill=WHITE, fillStyle='solid', seed=10, strokeWidth=4.5))
    sh.append(ground(1012, 140, 940))
    part(140, 460, 940, 1012)
    body = render(sh) + hlbl(588, 562, 'FREE TRIAL', 64, NAVY, rot=3, on=True)
    return poster('2026-12-06-free-trial-trap', body, [('The cheese is free.', False), ("The trap isn't.", True)], tf=tf)
