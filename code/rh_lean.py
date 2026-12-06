#!/usr/bin/env python3
"""Rich Habits lean post templates v2 (Pillow only). One idea, one focal point, brand once.

Usage: python3 rh_lean.py spec.json OUTDIR
Templates (wrap *word* in asterisks for the single gold accent):
  statement  text (<= ~12 words)                 navy, huge line
  number     number, label (<= 8 words)          navy, one big figure
  contrast   title, a_label, a_value, b_label, b_value   two values side by side
  note       text (<= ~25 words)                 plain white personal note
  question   question (<= ~12 words), a, b       two short options
  hook       text (<= ~10 words)                 story hook; story lives in the caption
  list       title, items (4-7 short lines), takeaway   list card (pending owner approval of the design)
Optional: theme navy|cream (statement, number, hook); list: cream (default)|white|navy.
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1080, 1350, 96
FD = '/usr/share/fonts/opentype/inter/'
def F(w, s): return ImageFont.truetype(FD + {'black': 'Inter-Black.otf', 'xb': 'Inter-ExtraBold.otf', 'b': 'Inter-Bold.otf', 'sb': 'Inter-SemiBold.otf', 'm': 'Inter-Medium.otf', 'r': 'Inter-Regular.otf'}[w], s)
NAVY, GOLD, HI, CREAM, INK, MUTED = '#0A1236', '#F7B614', '#FFE08A', '#F6F1E4', '#0A1236', '#8E9BCB'

def toks(t):
    out = []
    for part in re.split(r'(\*[^*]+\*)', t or ''):
        if not part: continue
        hl = part.startswith('*') and part.endswith('*')
        out += [(w, hl) for w in (part[1:-1] if hl else part).split() if w]
    return out

def wrap(t, f, width):
    lines, cur = [], []
    for w, hl in toks(t):
        if cur and f.getlength(' '.join(x for x, _ in cur + [(w, hl)])) > width: lines.append(cur); cur = []
        cur.append((w, hl))
    if cur: lines.append(cur)
    return lines

def fit(t, weight, width, hi, lo, maxl):
    s = hi
    while s > lo:
        f = F(weight, s); ls = wrap(t, f, width)
        orphan = len(toks(t)) >= 4 and any(len(l) == 1 for l in ls)  # no one-word lines (e.g. a lone 'time.')
        if len(ls) <= maxl and not orphan and all(f.getlength(' '.join(w for w, _ in l)) <= width for l in ls): return f, ls
        s -= 4
    f = F(weight, lo); return f, wrap(t, f, width)

def block_h(f, ls, lh): return int(f.size * lh) * len(ls)

def draw_lines(d, f, ls, x, y, col, hcol, lh, align='left', width=W - 2 * M):
    step = int(f.size * lh)
    for l in ls:
        lw = f.getlength(' '.join(w for w, _ in l)); cx = x + ((width - lw) / 2 if align == 'center' else 0)
        for i, (w, hl) in enumerate(l):
            piece = w + (' ' if i < len(l) - 1 else ''); d.text((cx, y), piece, font=f, fill=hcol if hl else col); cx += f.getlength(piece)
        y += step
    return y

def badge(d, x, y, s, bg, fg):
    d.rounded_rectangle((x, y, x + s, y + s), radius=int(s * .2), fill=bg)
    f = F('black', int(s * .58)); bb = f.getbbox('RH'); tw = f.getlength('RH')
    d.text((x + (s - tw) / 2 - 1, y + (s - (bb[3] - bb[1])) / 2 - bb[1]), 'RH', font=f, fill=fg)

def brand_mark(d, theme):
    # one small mark, bottom-left: badge + name
    bg, fg, name = (GOLD, NAVY, '#FFFFFF') if theme == 'navy' else (NAVY, GOLD, INK)
    badge(d, M, H - M - 56, 56, bg, fg)
    d.text((M + 72, H - M - 44), 'Rich Habits', font=F('b', 30), fill=name)

def canvas(theme):
    bg = {'navy': NAVY, 'cream': CREAM, 'white': '#FFFFFF'}[theme]
    im = Image.new('RGB', (W, H), bg); return im, ImageDraw.Draw(im)

def T_statement(s):
    th = s.get('theme', 'navy'); im, d = canvas(th)
    col = '#FFFFFF' if th == 'navy' else INK; hcol = GOLD if th == 'navy' else '#B07800'
    f, ls = fit(s['text'], 'black', W - 2 * M, 120, 72, 5)
    y = (H - 140 - block_h(f, ls, 1.08)) // 2
    draw_lines(d, f, ls, M, y, col, hcol, 1.08); brand_mark(d, th); return im

def T_number(s):
    th = s.get('theme', 'navy'); im, d = canvas(th)
    col = '#FFFFFF' if th == 'navy' else INK; hcol = GOLD if th == 'navy' else '#B07800'
    fn, ln = fit(s['number'], 'black', W - 2 * M, 250, 120, 1)
    fl, ll = fit(s['label'], 'b', W - 2 * M, 60, 40, 3)
    total = block_h(fn, ln, 1.0) + 40 + block_h(fl, ll, 1.2); y = (H - 140 - total) // 2
    y = draw_lines(d, fn, ln, M - 6, y, hcol, hcol, 1.0) + 40
    draw_lines(d, fl, ll, M, y, col, hcol, 1.2); brand_mark(d, th); return im

def T_contrast(s):
    im, d = canvas('navy')
    ft, lt = fit(s['title'], 'black', W - 2 * M, 80, 52, 1)
    y = 200; y = draw_lines(d, ft, lt, M, y, '#FFFFFF', GOLD, 1.06) + 70
    cw = (W - 2 * M - 24) // 2; ch = 600
    for i, (lab, val) in enumerate([(s['a_label'], s['a_value']), (s['b_label'], s['b_value'])]):
        x = M + i * (cw + 24); bg = '#16205A' if i == 0 else GOLD; fg = '#FFFFFF' if i == 0 else NAVY
        d.rounded_rectangle((x, y, x + cw, y + ch), radius=28, fill=bg)
        d.text((x + 40, y + 44), lab, font=F('b', 44), fill=MUTED if i == 0 else NAVY)
        fv, lv = fit(val, 'black', cw - 80, 140, 70, 1)
        draw_lines(d, fv, lv, x + 40, y + ch - 60 - fv.size, fg, fg, 1.0, width=cw - 80)
    brand_mark(d, 'navy'); return im

def T_note(s):
    im, d = canvas('white')
    badge(d, M, 250, 96, NAVY, GOLD)
    d.text((M + 120, 262), 'Rich Habits', font=F('b', 40), fill='#111111')
    d.text((M + 120, 312), 'Money. Mindset. Momentum.', font=F('m', 30), fill='#6B7280')
    paras = [p for p in s['text'].split('\n') if p.strip()]
    size = 72
    while size > 44:
        f = F('sb', size); blocks = [wrap(p, f, W - 2 * M) for p in paras]
        hgt = sum(block_h(f, b, 1.3) for b in blocks) + (len(blocks) - 1) * int(size * .6)
        if hgt <= H - 560 and all(f.getlength(' '.join(w for w, _ in l)) <= W - 2 * M for b in blocks for l in b): break
        size -= 4
    y = 430
    for b in blocks: y = draw_lines(d, f, b, M, y, '#111111', '#111111', 1.3) + int(size * .6)
    return im

def T_question(s):
    im, d = canvas('navy')
    fq, lq = fit(s['question'], 'black', W - 2 * M, 100, 64, 3)
    y = 230; y = draw_lines(d, fq, lq, M, y, '#FFFFFF', GOLD, 1.06) + 80
    for i, (l, t) in enumerate([('A', s['a']), ('B', s['b'])]):
        bg = '#16205A' if i == 0 else GOLD; fg = '#FFFFFF' if i == 0 else NAVY
        d.rounded_rectangle((M, y, W - M, y + 190), radius=28, fill=bg)
        d.text((M + 44, y + 42), l, font=F('black', 96), fill=GOLD if i == 0 else NAVY)
        ft, lt = fit(t, 'xb', W - 2 * M - 200, 56, 38, 2)
        draw_lines(d, ft, lt, M + 170, y + 95 - block_h(ft, lt, 1.1) // 2, fg, fg, 1.1, width=W - 2 * M - 200)
        y += 220
    brand_mark(d, 'navy'); return im

def T_hook(s):
    th = s.get('theme', 'navy'); im, d = canvas(th)
    col = '#FFFFFF' if th == 'navy' else INK; hcol = GOLD if th == 'navy' else '#B07800'
    f, ls = fit(s['text'], 'black', W - 2 * M, 130, 80, 4)
    y = (H - 140 - block_h(f, ls, 1.04)) // 2 - 40
    y = draw_lines(d, f, ls, M, y, col, hcol, 1.04) + 40
    d.rectangle((M, y, M + 120, y + 10), fill=hcol)
    brand_mark(d, th); return im

def T_list(s):
    """List card (owner-requested 2026-12-06, PENDING DESIGN APPROVAL): title + 4-7 short items + one bold takeaway.
    theme cream (default) | white | navy. Items are centred one-liners; *word* in the takeaway gets the accent."""
    th = s.get('theme', 'cream'); im, d = canvas(th)
    col = '#FFFFFF' if th == 'navy' else INK; hcol = GOLD if th == 'navy' else '#A86F00'
    soft = '#C9D1EE' if th == 'navy' else '#2E3A66'
    if th == 'white':
        d.rounded_rectangle((40, 40, W - 40, H - 40), radius=36, outline='#E3E1DA', width=4)
    items = s['items'][:7]; tw = W - 2 * M
    ft, lt = fit(s['title'].upper(), 'black', tw, 74, 50, 2)
    fk, lk = fit(s['takeaway'], 'xb', tw, 50, 38, 3)
    size = 52
    while size > 36:
        fi = F('m', size); li = [wrap(t, fi, tw) for t in items]
        hgt = block_h(ft, lt, 1.12) + int(ft.size * 0.35) + 52 + sum(block_h(fi, b, 1.25) for b in li) + 60 + block_h(fk, lk, 1.2)
        if hgt <= H - 2 * M - 150 and all(len(b) <= 2 for b in li): break
        size -= 2
    y = (H - 110 - hgt) // 2
    y = draw_lines(d, ft, lt, M, y, col, col, 1.12, align='center', width=tw)
    y += int(ft.size * 0.35); d.rounded_rectangle((W // 2 - 50, y, W // 2 + 50, y + 8), radius=4, fill=hcol); y += 44
    for b in li: y = draw_lines(d, fi, b, M, y, soft, soft, 1.25, align='center', width=tw)
    y += 60
    draw_lines(d, fk, lk, M, y, col, hcol, 1.2, align='center', width=tw)
    brand_mark(d, th); return im

T = dict(list=T_list, statement=T_statement, number=T_number, contrast=T_contrast, note=T_note, question=T_question, hook=T_hook)

def render(spec, outdir):
    im = T[spec['template']](spec); p = os.path.join(outdir, spec['id'] + '.png')
    im.quantize(colors=20, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(p, 'PNG', optimize=True); return p

if __name__ == '__main__':
    specs = json.load(open(sys.argv[1])); os.makedirs(sys.argv[2], exist_ok=True)
    for s in specs: p = render(s, sys.argv[2]); print(s['id'], os.path.getsize(p))
