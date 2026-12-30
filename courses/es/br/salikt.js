// Saliek brazīliešu kursu (6 lapas, 21 nodarbība, 41 gramatikas lapa) Spānijai un Meksikai no `pt` uzbūves un `kurss/*.json`.
// const {es, mx} = require('./salikt.js')(); pārbaude: node courses/es/br/salikt.js
const fs = require('fs'), path = require('path');
const E = path.resolve(__dirname, '..'), L = E + '/lessons', V = E + '/variants/mx/lessons/pt';
const rd = f => JSON.parse(fs.readFileSync(f, 'utf8')), nn = n => String(n).padStart(2, '0');
const PAGES = ['articles', 'pronouns', 'pronunciation', 'consonants', 'verbs', 'sentences'];
// variants.js pazīst tikai pt frāzi „formas *nosotros* e *vosotros*”; brazīliski ir „formas de …”
const uzPt = d => JSON.parse(JSON.stringify(d).replace(/([Ff]ormas) de (\*nosotros\* e \*vosotros\*)/g, '$1 $2')), noPt = d => JSON.parse(JSON.stringify(d).replace(/([Ff]orma) (\*nosotros\*)/g, '$1 de $2'));
module.exports = () => {
  const T = {}; for (const f of fs.readdirSync(__dirname + '/kurss')) Object.assign(T, rd(__dirname + '/kurss/' + f));
  const used = new Set(), left = [];
  const t = (at, old) => { if (at in T) { used.add(at); return T[at]; } if (old) left.push(at + ' | ' + old); return old; };
  const slepts = (name, s, i) => /^(dialogi|teksts)$/.test(s.key) || (name.startsWith('lesson') && s.key === 'verbi' && /^p\./.test(i.id));
  const base = name => { const d = rd(`${L}/pt/${name}.json`);
    for (const k of ['title', 'subtitle', 'intro']) if (d[k]) d[k] = t(`${name}#${k}`, d[k]);
    d.sections.forEach((s, si) => { for (const k of ['title', 'intro']) if (s[k]) s[k] = t(`${name}#s${si}.${k}`, s[k]);
      s.groups.forEach((g, gi) => { for (const k of ['title', 'intro']) if (g[k]) g[k] = t(`${name}#s${si}.g${gi}.${k}`, g[k]);
        g.items.forEach((i, ii) => { if (slepts(name, s, i)) { if (!i.es) throw Error(name + i.id); delete i.lv; } else if (i.lv) i.lv = t(`${name}#s${si}.g${gi}.i${ii}`, i.lv); }); }); });
    return d; };
  const layer = (name, d) => { d = JSON.parse(JSON.stringify(d)); const f = `${V}/${name}.json`; if (!fs.existsSync(f)) return d; const x = rd(f);
    for (const id in x) if (x[id]) for (const k of ['title', 'intro', 'lv']) if (x[id][k]) { const at = `mx/${name}#${id}.${k}`; if (at in T) { used.add(at); x[id][k] = T[at]; } else { const hid = d.sections.some(s => s.groups.some(g => g.items.some(i => i.id === id && slepts(name, s, i)))); if (!hid) left.push(at); delete x[id][k]; } }
    for (const s of d.sections) for (const g of s.groups) { if (x[g.id]) Object.assign(g, x[g.id]); g.items = g.items.filter(i => x[i.id] !== null).map(i => ({ ...i, ...x[i.id] })); }
    return d; };
  const gram = f => { const d = rd(`${L}/gramatika/pt/${f}`), n = 'gram-' + f.slice(0, 2);
    for (const k of ['pec', 'title', 'subtitle', 'intro']) if (d[k]) d[k] = t(`${n}#${k}`, d[k]);
    const lv = rd(`${L}/gramatika-lv/${f}`), en = rd(`${L}/gramatika/en/${f}`);
    d.sections.forEach((s, si) => { s.title = t(`${n}#s${si}.title`, s.title); s.b.forEach((b, bi) => { const at = `${n}#s${si}.b${bi}`, l = lv.sections[si].b[bi], e = en.sections[si].b[bi];
      if (b.t === 'text') { b.s = t(at, b.s); return; }
      const row = (r, a, r2, r3) => r.map((c, ci) => !c || (c === r2[ci] && c === r3[ci]) ? c : t(`${a}.${ci}`, c));
      if (b.head) b.head = row(b.head, at + '.h', l.head, e.head); b.rows = b.rows.map((r, ri) => row(r, `${at}.${ri}`, l.rows[ri], e.rows[ri])); }); });
    return d; };
  const lessons = Array.from({ length: 21 }, (_, i) => 'lesson-' + nn(i + 1)), pg = PAGES.map(p => 'page-' + p);
  const B = Object.fromEntries([...lessons, ...pg].map(n => [n, base(n)])), X = Object.fromEntries(Object.keys(B).map(n => [n, layer(n, B[n])]));
  const G = fs.readdirSync(L + '/gramatika/pt').filter(f => /^\d\d-.*\.json$/.test(f)).sort().map(gram);
  const vars = require('../app/variants.js');
  const note = T['mx/lesson-01#g6.5.lv'];
  const GX = G.map((d, i) => noPt(vars.gram(nn(i + 1), uzPt(d), note, 'pt')));
  const mk = (v, D, g) => ({ l: 'br', v, pages: Object.fromEntries(PAGES.map(p => [p, D['page-' + p]])), lessons: lessons.map(n => D[n]), gram: g });
  return { es: mk('es', B, G), mx: mk('mx', X, GX), left, unused: Object.keys(T).filter(k => !used.has(k)) };
};
if (require.main === module) { const r = module.exports(); console.log('vietas bez brazīliešu teksta:', r.left.length, r.left.slice(0, 5), 'neizmantoti:', r.unused.length, r.unused.slice(0, 5)); }
