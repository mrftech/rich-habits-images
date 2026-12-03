// stdin: JSON list of {t: 'path'|'ellipse'|'circle'|'rectangle'|'line'|'polygon'|'arc'|'curve', a: [...args], o: {...rough options}}
// stdout: SVG markup (paths only). Deterministic: every shape needs o.seed.
const rough = require('roughjs/bundled/rough.cjs.js');
const gen = rough.generator();
let inp = ''; process.stdin.on('data', d => inp += d).on('end', () => {
  const out = [];
  for (const s of JSON.parse(inp)) {
    if (s.raw) { out.push(s.raw); continue; }
    const dr = gen[s.t](...s.a, s.o || {});
    for (const p of gen.toPaths(dr)) {
      out.push(`<path d="${p.d}" stroke="${p.stroke}" stroke-width="${p.strokeWidth}" fill="${p.fill || 'none'}" stroke-linecap="round" stroke-linejoin="round"/>`);
    }
  }
  process.stdout.write(out.join(''));
});
