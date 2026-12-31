// "Português (Brasil)" (kods br) spāņu darba versijai. Avoti: courses/es/br/. Izsauc build.js pēc pārējo 32 valodu datiem, pirms saspiešanas.
// Ja spāņu saturs mainījies un brazīliešu tulkojums vairs nesakrīt, būve apstājas un nosauc vietu: tulkojums jālabo courses/es/br/.
const fs = require('fs'), path = require('path');
const B = path.resolve(__dirname, '../../br'), rd = f => fs.readFileSync(path.join(B, f), 'utf8'), js = f => JSON.parse(rd(f));
const tsv = f => rd(f).trimEnd().split('\n').slice(1).map(x => x.split('\t')), bad = (...a) => { throw Error('br: ' + a.join(' | ')); };
const LV = ['a1', 'a2', 'b1', 'b2', 'c1c2'];
// raw(n) = data/<n>.js saturs. vecie: {id: [spāņu ieraksts, tulkojums]} darba versijai, kas vecāka par vārdu sarakstu GitHub.
const dati = (raw, vecie = {}) => {
  const V = raw('v-es'), M = raw('v-mx'), W = new Map(tsv('vardi.tsv').map(r => [r[0], r])), S = new Map(tsv('teikumi.tsv').map(r => [r[0], r])), D = js('verbi.json'), DV = new Map([...D.es, ...D.mx]), o = {};
  const verb = r => { const x = DV.get(r[0]); return x && r.every((p, i) => !p === !x[i]) ? x : bad('darbības vārds', r[0]); };
  o['v-br'] = {
    w: V.w.map(r => { const x = W.get(r[0]), v = vecie[r[0]]; return v && v[0] === r[2] ? v[1] : x && x[2] === r[2] && x[3] ? x[3] : bad('vārds', r[0], r[2]); }),
    s: V.s.map(r => { const x = S.get(String(r[0])); return x && x[1] === r[1] && x[2] ? x[2] : bad('teikums', r[0], r[1]); }),
    v: V.v.map(verb), vm: M.v.map(verb),
    wm: Object.fromEntries(fs.readFileSync(path.join(B, '../variants/mx/glosas.tsv'), 'utf8').trim().split('\n').map(x => x.split('\t')).filter(x => x[1] === 'br').map(x => [V.w.findIndex(r => r[0] === x[0]), x[2]]))
  };
  // skaidrojošās kartītes; Meksikas slānim spāņu pusi ņem no pt, tekstu — no `mx`
  const E = raw('k-es'), P = raw('k-pt'), PX = raw('k-pt-mx'), K = new Map(LV.flatMap(l => js(`kartites/${l}.json`)).map(c => [c.ids + '|' + c.es, c]));
  const cards = E.map((e, i) => K.get(e[0] + '|' + e[2]) || bad('kartīte', e[0], e[2]));
  o['k-br'] = cards.map(({ br: t }, i) => t[2].length === E[i][4].length && t[3].length === E[i][5].length && [1, 4, 5].every(k => t[k].length === P[i][k].length) ? t : bad('kartītes uzbūve', E[i][2]));
  const teksts = /^(3|[589]\.\d+|6\.\d+\.1|7\.\d+\.[13])$/, c = {};
  for (const [i, x] of Object.entries(PX.c)) {
    const mx = { ...cards[i].mx }; c[i] = {};
    for (const [p, v] of Object.entries(x)) { if (!teksts.test(p)) c[i][p] = v; else if (mx[p]) { c[i][p] = mx[p]; delete mx[p]; } else bad('Meksikas kartīte', E[i][2], p); }
    for (const p in mx) if (p === '3') c[i][p] = mx[p]; else bad('lieks Meksikas teksts', E[i][2], p);
  }
  cards.forEach((k, i) => { if (k.mx && !PX.c[i]) bad('Meksikas slānī nav', k.es); });
  o['k-br-mx'] = { n: PX.n, c };
  // kurss: visām spāņu rindām un id jāsakrīt ar Portugāles variantu (izruna `ipa` drīkst atšķirties)
  const r = require(B + '/salikt.js')(), ui = js('kurss-ui.json');
  if (r.left.length || r.unused.length) bad('kurss', r.left, r.unused);
  const same = (a, b, p) => {
    if (typeof a !== typeof b || Array.isArray(a) !== Array.isArray(b)) bad('kurss', p);
    if (a && typeof a === 'object') { const k = Object.keys(a); if (k.join() !== Object.keys(b).join()) bad('kurss', p, k, Object.keys(b)); k.forEach(x => same(a[x], b[x], p + '.' + x)); }
    else if (/\.(es|id|key|type|answer|t)$/.test(p) && a !== b) bad('kurss', p, a, b);
  };
  for (const [n, d] of [['', r.es], ['-mx', r.mx]]) { const pt = raw('pt' + n); for (const k of ['pages', 'lessons', 'gram']) same(pt[k], d[k], k + n); o['br' + n] = { l: 'br', v: d.v, ui, pages: d.pages, lessons: d.lessons, gram: d.gram }; }
  return o;
};
const MAIN = { 'v-br': 'ES_G', 'k-br': 'ES_KART', 'k-br-mx': 'ES_KART_MX', br: 'ES_KURSS', 'br-mx': 'ES_KURSS' };
module.exports = out => {
  const raw = n => JSON.parse(fs.readFileSync(`${out}/data/${n}.js`, 'utf8').replace(/^window\.\w+=/, '').replace(/;\n$/, ''));
  for (const [n, d] of Object.entries(dati(raw))) fs.writeFileSync(`${out}/data/${n}.js`, `window.${MAIN[n]}=${JSON.stringify(d)};\n`);
};
Object.assign(module.exports, { dati, MAIN, ui: () => rd('ui.js') });
module.exports.reg = '\n    {\n      code: "br",\n      nativeName: "Português (Brasil)",\n      nativeCode: "BR",\n      active: true,\n      uiAvailable: true,\n      dataStatus: "complete",\n      hasStudyData: true,\n      uiPath: "./languages/br/ui.js",\n      dataManifestPath: "./languages/br/data/manifest.js"\n    },';
