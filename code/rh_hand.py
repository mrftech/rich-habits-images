"""Rich Habits hand-drawn style (sketch / marker look, rough.js): for metaphors, scenes and feelings where flat shapes feel stiff.
Rules: one consistent pen (cream #F6F1E4 strokes, width 4-5, roughness ~1.3), SOLID fills for the hero object so it reads at phone size,
hachure only for shadows or liquid, fixed seeds so every render is identical, hand-lettered labels in Caveat, headline stays Inter."""
import json, subprocess, os, math
from rh_shapes import *
from rh_shapes import _box, reg_label
HERE = os.path.dirname(os.path.abspath(__file__))
INK = '#F6F1E4'
PEN = dict(stroke=INK, strokeWidth=4.5, roughness=1.3, bowing=1.2)

def S(t, *a, **o):
    opts = dict(PEN); opts.update(o); opts.setdefault('seed', 7)
    return {'t': t, 'a': list(a), 'o': opts}

def raw(svg): return {'raw': svg}

def render(shapes):
    r = subprocess.run(['node', os.path.join(HERE, 'hand', 'rough_svg.js')], input=json.dumps(shapes), capture_output=True, text=True, check=True)
    return r.stdout

def hlbl(x, y, t, size=44, fill=INK, anchor='middle', rot=0, on=False):
    """Hand-lettered label (Caveat Bold). Registered for QA like any label; on=True when it is printed on an object."""
    reg_label(_box(os.path.expanduser('~/.fonts/Caveat-Bold.ttf'), size, t, x, y, anchor), t, size, y, on)
    return f'<text x="{x}" y="{y}" font-family="Caveat" font-weight="700" font-size="{size}" fill="{fill}" text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>'
