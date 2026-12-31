// Meksikas slānis: nodarbības (variants/mx/lessons/<l>) un gramatikas lapas (variants/mx/gramatika.json).
const fs = require('fs'), path = require('path');
const V = path.resolve(__dirname, '../variants/mx'), rd = f => JSON.parse(fs.readFileSync(f, 'utf8'));
const VOS = rd(V + '/gramatika-vosotros.json'), M = rd(V + '/gramatika.json'), P35 = rd(V + '/gramatika-35.json'), copy = x => JSON.parse(JSON.stringify(x));
const lesson = (l, name, d) => {
  const f = `${V}/lessons/${l}/${name}.json`; d = copy(d);
  if (!fs.existsSync(f)) return d;
  const x = rd(f);
  for (const s of d.sections) for (const g of s.groups) {
    if (x[g.id]) Object.assign(g, x[g.id]);
    g.items = g.items.filter(i => x[i.id] !== null).map(i => ({ ...i, ...x[i.id] }));
  }
  return d;
};
const used = new Set();
const gram = (nr, d, note, l) => {
  d = copy(d);
  if (VOS.lapas.includes(nr)) {
    let n = 0;
    for (const s of d.sections) for (const b of s.b) if (b.t === 'text') for (const [no, uz] of VOS.valodas[l]) if (b.s.includes(no)) { b.s = b.s.replace(no, uz); n++; }
    if (n !== 1 || d.sections.some(s => s.b.some(b => b.t === 'text' && /\*vosotros\*/.test(b.s)))) throw Error(`vosotros ${l} ${nr}: ${n}`);
  }
  if (nr === '35') {   // „vairākiem draugiem forma ir regulāra” der tikai vosotros formām; Meksikā (vengan, hagan) to izlaiž
    let n = 0; const [no, uz] = P35[l];
    for (const s of d.sections) for (const b of s.b) if (b.t === 'text' && b.s.includes(no)) { b.s = b.s.replace(no, uz); n++; }
    if (n !== 1 && !/Para vários amigos, dizemos/.test(JSON.stringify(d))) throw Error(`35. lapa ${l}: ${n}`);
  }
  const z = M.zvaigznes[nr] || {};
  const dz = (M.dzest_tekstu || {})[nr];
  const st = t => (dz ? t.replace(dz, '') : t).replace(/\*([^*]+)\*/g, (a, s) => { if (s in z) { used.add(nr + s); return `*${z[s]}*`; } return a; }).replace(/, \*os\*/g, '');
  const es = t => { if (!(t in M.rindas)) return t; used.add(t); return M.rindas[t]; };
  for (const k of ['title', 'intro']) d[k] = st(d[k]);
  for (const [a, b] of Object.entries((M.apaksvirsraksti || {})[nr] || {})) d.subtitle = d.subtitle.replace(a, b);
  for (const [no, p] of Object.entries(M.parvietot || {})) if (no.startsWith(nr + '.')) {
    const at = k => { const [, a, b] = k.split('.'); return d.sections[a].b[b]; }, i = at(no).rows.findIndex(r => r[0] === p.rinda);
    if (i < 0) throw Error('parvietot ' + no);
    at(p.uz).rows.push(at(no).rows.splice(i, 1)[0]);
  }
  d.sections.forEach((s, si) => {
    s.title = st(s.title);
    s.b = s.b.flatMap((b, bi) => {
      const id = `${nr}.${si}.${bi}`;
      if (M.iznemt_bloku.includes(id)) return [];
      if (b.t === 'text') { b.s = st(b.s); return M.ustedes_aiz.includes(id) ? [b, { t: 'text', s: note }] : [b]; }
      if (b.t === 'forms') {
        b.rows = b.rows.filter(r => !/vosotros/.test(r[0])).map(r => [r[0] === 'ellos / ellas' ? 'ellos / ellas / ustedes' : r[0] === 'a ellos / a ellas' ? 'a ellos / a ellas / a ustedes' : r[0], ...r.slice(1)]);
        return [b];
      }
      const e = b.t === 'cards' ? 1 : 0, out = M.iznemt[id] || [], pz = M.piezimes[id] || {};
      b.rows = b.rows.filter(r => !out.includes(r[e])).map(r => { const n = pz[r[e]]; r = r.map((c, i) => i === e ? es(c) : st(c)); if (n) r[2] = n; return r; }).filter(r => r[e] !== null);
      return b.rows.length ? [b] : [];
    });
  });
  return d;
};
const unused = () => [...Object.keys(M.rindas).filter(k => !used.has(k)), ...Object.entries(M.zvaigznes).flatMap(([n, z]) => Object.keys(z).filter(s => !used.has(n + s)).map(s => n + ' ' + s))];
module.exports = { lesson, gram, unused, note: l => rd(`${V}/lessons/${l}/lesson-01.json`)['g6.5'].lv };
