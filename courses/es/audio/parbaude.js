// Parbauda, vai ir visi faili no sarakstiem, un iepako tos divos arhivos.
const fs = require('fs'), path = require('path'), cp = require('child_process');
const root = path.join(__dirname, '..', '..', '..'), out = path.join(root, 'public', 'audio-es'), rep = [];
for (const v of ['es', 'mx']) {
  const L = fs.readFileSync(path.join(root, 'courses/es/audio', v + '.tsv'), 'utf8').split('\n').filter(Boolean).map(x => x.split('\t'));
  const want = new Set(L.map(x => x[0])), have = fs.readdirSync(path.join(out, v));
  let bytes = 0; const small = [], bad = [];
  for (const f of have) { const b = fs.readFileSync(path.join(out, v, f)); bytes += b.length; if (b.length <= 500) small.push(f); else if (!(b[0] === 0xff && (b[1] & 0xe0) === 0xe0) && b.toString('latin1', 0, 3) !== 'ID3') bad.push(f); }
  const miss = [...want].filter(f => !have.includes(f)), extra = have.filter(f => !want.has(f));
  const s = `${v}: saraksta ${want.size}, mape ${have.length}, trukst ${miss.length}, lieki ${extra.length}, tuksi ${small.length}, bojati ${bad.length}, ${(bytes / 1e6).toFixed(1)} MB, balss ${fs.readFileSync(path.join(out, v + '.balss'), 'utf8')}`;
  console.log(s); rep.push(s, ...miss.slice(0, 50), ...extra.slice(0, 50), ...small.slice(0, 50), ...bad.slice(0, 50));
  const t = cp.spawnSync('tar', ['-cf', `audio-${v}.tar`, '-C', 'public/audio-es', v], { cwd: root, encoding: 'utf8' });
  const p = t.status === 0 ? `  iepakots audio-${v}.tar` : `  iepakot neizdevas: ${t.error || t.stderr}`; console.log(p); rep.push(p);
}
fs.writeFileSync(path.join(root, 'parbaude.txt'), rep.join('\n') + '\n'); console.log('PARBAUDE GATAVA.');
