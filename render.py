"""Rich Habits image renderer (runs in GitHub Actions on every push, or locally).

Each post is a small JSON recipe in specs/<id>.json, one of two kinds:
  illustrated: {"id": "2026-12-05-h1", "module": "hand_demo", "fn": "leaky_bucket", "opts": {}}
               module/fn name a drawing function in code/ (new drawings are added as code/posts/<file>.py).
  text-only:   {"id": "2026-12-05-t1", "template": "statement", "text": "Rich is a *habit*."}
               any rh_lean template (statement, number, contrast, note, question, hook) with its fields.
For every recipe this renders out/<id>.png and writes out/<id>.qa.json with the gate-1 report.
A recipe is re-rendered when it or any drawing code changes. If an illustration fails gate 1,
the same headline is rendered as a text-only image (the slot stays an image post) and kind says so.
"""
import glob, hashlib, importlib, json, os, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(ROOT, 'code')
OUT = os.path.join(ROOT, 'out')
sys.path.insert(0, CODE); sys.path.insert(0, os.path.join(CODE, 'posts'))
os.chdir(CODE); os.makedirs(OUT, exist_ok=True)
import rh_shapes as RS


def code_hash():
    h = hashlib.sha1()
    for p in sorted(glob.glob(os.path.join(CODE, '**', '*.py'), recursive=True) + [os.path.join(CODE, 'hand', 'rough_svg.js')]):
        h.update(open(p, 'rb').read())
    return h.hexdigest()


def main():
    ch = code_hash(); done = 0; force = os.environ.get('FORCE') == '1'
    for p in sorted(glob.glob(os.path.join(ROOT, 'specs', '*.json'))):
        raw = open(p, 'rb').read(); spec = json.loads(raw); sid = spec['id']
        stamp = hashlib.sha1(raw + ch.encode()).hexdigest()
        meta_p = os.path.join(OUT, sid + '.qa.json')
        if not force and os.path.exists(meta_p) and json.load(open(meta_p)).get('stamp') == stamp:
            continue
        if 'template' in spec:  # text-only image: approved lean templates, no illustration gate needed
            import rh_lean
            os.makedirs('shapes/text', exist_ok=True); png = rh_lean.render(spec, 'shapes/text')
            shutil.copy(png, os.path.join(OUT, sid + '.png'))
            meta = {'id': sid, 'stamp': stamp, 'kind': 'text_image', 'renders': 1, 'pass': True, 'failed': [], 'checks': {}}
        else:
            fn = getattr(importlib.import_module(spec['module']), spec['fn'])
            RS.reset(); RS.THEME['name'] = 'navy'
            r = RS.make_image_post(fn, spec.get('opts', {}))
            shutil.copy(r['png'], os.path.join(OUT, sid + '.png'))
            meta = {'id': sid, 'stamp': stamp, 'kind': r['kind'], 'renders': r['renders'], 'pass': r['qa']['pass'],
                    'failed': [k for k, v in r['qa']['checks'].items() if not v['pass']],
                    'checks': {k: v['value'] for k, v in r['qa']['checks'].items()}}
        json.dump(meta, open(meta_p, 'w'), indent=1, default=str)
        print(f"{sid}: {meta['kind']} renders={meta['renders']} failed={meta['failed']}"); done += 1
    print(f'rendered {done} recipe(s)')


if __name__ == '__main__':
    main()
