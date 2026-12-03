#!/usr/bin/env python3
"""Rich Habits illustration QA gate (gate 1: measured checks).

check(png, text_boxes, brand_box, headline_words, opts) -> report dict
Each check returns pass/fail plus a machine-readable fix hint that the renderer's auto-fix loop applies.

Checks
  margins      illustration ink must stay 64 px inside the canvas edges
  collision    illustration ink must keep 28 px clear of every text box
  fill         art uses >= 70% of the free region in width or height, and <= 60% of the canvas area
  labels       small labels never touch each other
  balance      illustration ink centroid within 7% of the horizontal centre (unless opts['asymmetric'])
  sides        left/right ink ratio between 0.6 and 1.67 for symmetric scenes (rain, patterns)
  legibility   headline readable on a phone: cap height >= 14 px when the post is shown 360 px wide
  contrast     text colour vs background contrast >= 4.5:1
  palette      >= 93% of pixels within brand colours (catches stray colours and artefacts)
  debris       no tiny detached specks (floating bits) except allowed particle colours (rain)
  words        headline <= 8 words
"""
import math
from PIL import Image, ImageFilter
import numpy as np

PALETTE = ['#8A5E00', '#5A6690', '#E2E6F2', '#C9C0A8', '#0A1236', '#1A2560', '#FFC21A', '#E09A00', '#B97E00', '#9C6A00', '#A87200', '#FFD95A', '#FFE08A', '#FFF1B8',
           '#F6F1E4', '#FFFFFF', '#8E9BCB', '#FF6B5B', '#7FA6FF', '#3FC67A', '#050A22',
           # icon kit v2 (approved objects: cash, card, cups)
           '#24A35D', '#C9F3DA', '#167A43', '#E04B3D', '#FF8A7D', '#FFD3CD', '#2B3D8F', '#3D52B8', '#C3CBEA', '#E6EAF7', '#C9D1EE', '#FFE9A8', '#9A6A00']

def hex2rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def lum(c):
    def ch(v):
        v = v / 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c; return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)

def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)

def ink_mask(arr, bg):
    d = np.abs(arr.astype(int) - np.array(bg)).sum(axis=2)
    return d > 40

def components(mask):
    """Tiny connected-component labelling (4-neighbour) on a downscaled mask; returns list of sizes."""
    h, w = mask.shape; seen = np.zeros_like(mask, bool); sizes = []
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not seen[y, x]:
                stack = [(y, x)]; seen[y, x] = True; n = 0
                while stack:
                    cy, cx = stack.pop(); n += 1
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True; stack.append((ny, nx))
                sizes.append(n)
    return sizes

def check(png, text_boxes, brand_box, headline_words, opts=None, label_boxes=(), layout=None):
    opts = opts or {}
    im = Image.open(png).convert('RGB'); W, H = im.size; arr = np.asarray(im)
    bg = hex2rgb(opts.get('bg', '#0A1236'))
    ink = ink_mask(arr, bg)
    # illustration = ink minus text and brand zones (padded by 6 px)
    illus = ink.copy()
    for (x0, y0, x1, y1) in list(text_boxes) + [brand_box] + list(label_boxes):
        illus[max(0, y0 - 6):y1 + 6, max(0, x0 - 6):x1 + 6] = False
    # particles (rain etc.) don't count towards balance/fill/debris
    for pc in opts.get('particle_colors', []):
        d = np.abs(arr.astype(int) - np.array(hex2rgb(pc))).sum(axis=2) < 120
        d = np.asarray(Image.fromarray(d.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(7))) > 0
        illus &= ~d
    R = {}
    ys, xs = np.nonzero(illus)
    if len(xs) == 0:
        return {'pass': False, 'checks': {'empty': {'pass': False, 'fix': 'no illustration found'}}}
    bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    m = 64
    R['margins'] = {'pass': bx0 >= m and by0 >= m and bx1 <= W - m and by1 <= H - m,
                    'value': [int(bx0), int(by0), int(W - bx1), int(H - by1)], 'fix': 'scale_down'}
    gap = 28; coll = []
    for i, (x0, y0, x1, y1) in enumerate(text_boxes):
        if illus[max(0, y0 - gap):y1 + gap, max(0, x0 - gap):x1 + gap].any(): coll.append(i)
    R['collision'] = {'pass': not coll, 'value': coll, 'fix': 'move_down_or_scale'}
    # fill: the art must use at least 70% of the free region in one direction, and not crowd the page
    rtop = (max(b for _, _, _, b in text_boxes) + 50) if text_boxes else 120; rbot = brand_box[1] - 40
    rw, rh = W - 160, max(1, rbot - rtop)
    use = max((bx1 - bx0) / rw, (by1 - by0) / rh); area = (bx1 - bx0) * (by1 - by0) / (W * H)
    R['fill'] = {'pass': use >= 0.7 and area <= 0.6, 'value': round(float(use), 2), 'fix': 'scale_up' if use < 0.7 else 'scale_down'}
    # labels must not touch each other
    lb = list(label_boxes); hits = 0
    for i in range(len(lb)):
        for j in range(i + 1, len(lb)):
            a, b_ = lb[i], lb[j]
            if a[0] < b_[2] and b_[0] < a[2] and a[1] < b_[3] and b_[1] < a[3]: hits += 1
    R['labels'] = {'pass': hits == 0, 'value': hits, 'fix': 'respace_labels'}
    # labels keep clear of the drawing: no art ink in a 10 px ring around each label
    art = ink.copy()
    for (x0, y0, x1, y1) in list(text_boxes) + [brand_box] + list(label_boxes):
        art[max(0, y0):y1, max(0, x0):x1] = False
    touching = 0; TOUCH = []
    for i_, (x0, y0, x1, y1) in enumerate(lb):
        if i_ in opts.get('label_on', []): continue
        ring = art[max(0, y0 - 10):y1 + 10, max(0, x0 - 10):x1 + 10]
        if ring.sum() > 6: touching += 1; TOUCH.append(i_)
    R['label_clear'] = {'pass': touching == 0, 'value': TOUCH, 'fix': 'move_label_off_art'}
    out_ = [b_ for b_ in lb if b_[0] < m or b_[2] > W - m or b_[1] < m or b_[3] > H - m]
    R['labels_inside'] = {'pass': not out_, 'value': len(out_), 'fix': 'move_label_inside'}
    cx = xs.mean() / W
    R['balance'] = {'pass': opts.get('asymmetric') or abs(cx - 0.5) <= 0.07, 'value': round(float(cx), 3), 'fix': 'shift_x'}
    # side balance of everything that is ink (incl. particles) for symmetric scenes
    allx = np.nonzero(ink)[1]; left = (allx < W / 2).sum(); right = (allx >= W / 2).sum()
    ratio = left / max(1, right)
    R['sides'] = {'pass': opts.get('asymmetric') or 0.6 <= ratio <= 1.67, 'value': round(float(ratio), 2), 'fix': 'rebalance_pattern'}
    cap = opts.get('headline_px', 84) * 0.72 * 360 / W
    R['legibility'] = {'pass': cap >= 14, 'value': round(cap, 1), 'fix': 'bigger_font'}
    tc = [contrast(hex2rgb(c), bg) for c in opts.get('text_colors', ['#FFFFFF', '#FFC21A'])]
    R['contrast'] = {'pass': min(tc) >= 4.5, 'value': round(min(tc), 2), 'fix': 'change_text_colour'}
    pal = np.array([hex2rgb(p) for p in PALETTE])
    small = np.asarray(im.resize((W // 6, H // 6), Image.NEAREST)).reshape(-1, 3).astype(int)
    dmin = np.min(np.abs(small[:, None, :] - pal[None, :, :]).sum(axis=2), axis=1)
    share = float((dmin < 60).mean())
    R['palette'] = {'pass': share >= 0.93, 'value': round(share, 3), 'fix': 'use_brand_colours'}
    deb = illus.copy()
    for (x0, y0, x1, y1) in opts.get('shape_boxes', []):  # intended shapes (even tiny ones) are not debris
        deb[max(0, y0 - 6):y1 + 6, max(0, x0 - 6):x1 + 6] = False
    sm = np.asarray(Image.fromarray(deb.astype(np.uint8) * 255).resize((W // 6, H // 6), Image.NEAREST)) > 0
    sizes = components(sm); total = sum(sizes)
    specks = [s for s in sizes if s < max(4, total * 0.004)]
    R['debris'] = {'pass': len(specks) == 0, 'value': len(specks), 'fix': 'remove_or_attach_parts'}
    wide = [b_ for b_ in text_boxes if b_[2] > W - 64 or b_[0] < 64]
    R['headline_fit'] = {'pass': not wide, 'value': len(wide), 'fix': 'shorten_headline_line'}
    R['words'] = {'pass': headline_words <= 8, 'value': headline_words, 'fix': 'shorten_headline'}
    if layout: R.update(check_layout(layout))
    return {'pass': all(v['pass'] for v in R.values()), 'checks': R, 'illus_box': [int(bx0), int(by0), int(bx1), int(by1)]}

LABEL_MIN_PX = 34      # at 1080 wide -> ~12 pt on a phone
LABEL_MAX = 6          # labels inside one illustration
NUMBER_LABELS_MAX = 4  # labels that carry a figure
LABEL_WORDS_MAX = 3
LABEL_GAP_MIN = 24     # px between neighbouring labels
ALIGN_TOL = 4          # px, label centre vs its shape centre
GROUND_TOL = 2         # px, shapes in a row share one ground line
GAP_TOL = 0.12         # edge-to-edge gaps within 12% of each other
SHAPE_GAP_MIN = 24     # px, shapes in a row never touch

def check_layout(L):
    """Geometry checks from the layout the renderer recorded (layout space; ratios are scale-free)."""
    R = {}; sc = L.get('scale', 1.0); labs = L.get('labels', []); rows = L.get('rows', [])
    small = [t for t, s, _, _ in labs if s * sc < LABEL_MIN_PX]
    R['label_size'] = {'pass': not small, 'value': small, 'fix': 'bigger_labels_or_fewer'}
    nums = [t for t, *_ in labs if any(ch in t for ch in '$%×')]  # money/percent figures; years are axis labels
    long_ = [t for t, *_ in labs if len(t.split()) > LABEL_WORDS_MAX]
    R['label_count'] = {'pass': len(labs) <= LABEL_MAX and len(nums) <= NUMBER_LABELS_MAX and not long_,
                        'value': {'labels': len(labs), 'numbers': len(nums), 'too_long': long_}, 'fix': 'simplify_labels'}
    # neighbouring labels on the same baseline need a real gap
    tight = []
    by_base = {}
    for t, s, cx, y in labs: by_base.setdefault(round(y), []).append((cx, t, s))
    from PIL import ImageFont
    for y, items in by_base.items():
        items.sort()
        for (c1, t1, s1), (c2, t2, s2) in zip(items, items[1:]):
            w1 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(s1)).getlength(t1)
            w2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(s2)).getlength(t2)
            gap = (c2 - w2 / 2) - (c1 + w1 / 2)
            if gap < LABEL_GAP_MIN: tight.append((t1, t2, round(gap)))
    R['label_gap'] = {'pass': not tight, 'value': tight, 'fix': 'spread_shapes_or_fewer_labels'}
    off, ground, gaps = [], [], []
    for r in rows:
        sh = r['shapes']
        centres = [(a + c) / 2 for a, _, c, _ in sh]
        for lc in r['labels']:
            if centres and min(abs(lc - c) for c in centres) > ALIGN_TOL: off.append(round(lc))
        if sh and r.get('ground', True):
            bots = [d for *_, d in sh]
            if max(bots) - min(bots) > GROUND_TOL: ground.append(round(max(bots) - min(bots), 1))
        if len(sh) >= 3 and not r.get('grid'):
            ss = sorted(sh); g = [b[0] - a[2] for a, b in zip(ss, ss[1:])]
            if min(g) < SHAPE_GAP_MIN or (max(g) - min(g)) / max(g) > GAP_TOL: gaps.append([round(v) for v in g])
    for r in rows:
        sh = sorted(r['shapes'])
        if r.get('grid') and len(sh) >= 3:
            g = [b[0] - a[2] for a, b in zip(sh, sh[1:])]
            if min(g) < 4 or max(g) - min(g) > 2: gaps.append([round(v) for v in g])
    R['align_center'] = {'pass': not off, 'value': off, 'fix': 'centre_label_on_shape'}
    R['ground'] = {'pass': not ground, 'value': ground, 'fix': 'shared_baseline'}
    R['even_gaps'] = {'pass': not gaps, 'value': gaps, 'fix': 'use_distribute()'}
    return R

def summary(rep):
    return ', '.join(f"{k}:{'ok' if v['pass'] else 'FAIL(' + str(v['value']) + ')'}" for k, v in rep['checks'].items())
