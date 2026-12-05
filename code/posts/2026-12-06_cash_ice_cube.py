"""2026-12-06 20:30 visual pun (SWAP): idle cash is an ice cube melting into a puddle. Built from approved parts (rh_hand S/raw, part, ground)."""
from rh_hand import *
import rh_shapes as RS
from hand_more import part, ground

def cash_ice_cube(tf=(0, 0, 1.0)):
    sh = []
    ICE, ICE_L, WATER = '#C9D1EE', '#E6EAF7', SKY
    # puddle first, the cube sits in it
    sh.append(S('ellipse', 540, 1000, 760, 110, fill=WATER, fillStyle='solid', seed=1, strokeWidth=4))
    sh.append(S('ellipse', 380, 1012, 150, 34, fill='#C3CBEA', fillStyle='solid', seed=2, strokeWidth=2.5))
    # the cube: top face + front face, the bottom edge already slumping into the water
    sh.append(S('polygon', [[330, 560], [690, 560], [790, 490], [430, 490]], fill=ICE_L, fillStyle='solid', seed=3, strokeWidth=5))
    sh.append(S('polygon', [[690, 560], [790, 490], [790, 860], [700, 960]], fill='#8E9BCB', fillStyle='solid', seed=4, strokeWidth=5))
    front = 'M 330 560 L 690 560 L 700 960 Q 640 990 590 960 Q 530 1000 470 965 Q 410 990 340 955 Z'
    sh.append(S('path', front, fill=ICE, fillStyle='solid', seed=5, strokeWidth=5))
    sh.append(S('line', 360, 600, 360, 760, seed=6, stroke=WHITE, strokeWidth=10))      # shine
    sh.append(S('line', 392, 600, 392, 650, seed=7, stroke=WHITE, strokeWidth=10))
    # drips running down and falling
    for k, (x, y) in enumerate([(250, 860), (835, 900), (870, 780)]):
        sh.append(S('path', f'M {x} {y - 40} Q {x + 22} {y} {x} {y + 18} Q {x - 22} {y} {x} {y - 40} Z', fill=WATER, fillStyle='solid', seed=30 + k, strokeWidth=3))
        part(x - 26, y - 44, x + 26, y + 22)
    sh.append(ground(1056, 150, 930))
    part(150, 480, 930, 1056)
    body = render(sh) + raw(f'<text x="515" y="845" font-family="Inter" font-weight="900" font-size="250" fill="#2B3D8F" text-anchor="middle">$</text>')['raw']
    return poster('2026-12-06-cash-ice-cube', body, [('Cash sitting still', False), ('is slowly melting.', True)], tf=tf)
