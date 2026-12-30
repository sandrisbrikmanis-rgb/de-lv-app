// "Português (Brasil)" (kods br) angļu darba versijai. Avoti: courses/en/br/. Izsauc build.js pēc pārējo 32 valodu datiem, pirms saspiešanas.
// Ja angļu saturs mainījies un brazīliešu tulkojums vairs nesakrīt, būve apstājas un nosauc vietu: tulkojums jālabo courses/en/br/.
const fs = require('fs'), path = require('path');
const B = path.resolve(__dirname, '../../br'), rd = f => fs.readFileSync(path.join(B, f), 'utf8'), js = f => JSON.parse(rd(f));
const tsv = f => rd(f).trimEnd().split('\n').slice(1).map(x => x.split('\t'));
module.exports = out => {
  const raw = n => JSON.parse(fs.readFileSync(`${out}/data/${n}.js`, 'utf8').replace(/^window\.\w+=/, '').replace(/;\n$/, ''));
  const put = (n, v, d) => fs.writeFileSync(`${out}/data/${n}.js`, `window.${v}=${JSON.stringify(d)};\n`), bad = (...a) => { throw Error('br: ' + a.join(' | ')); };
  const G = raw('v-gb'), W = new Map(tsv('vardi.tsv').map(r => [r[0], r])), S = new Map(tsv('teikumi.tsv').map(r => [r[0], r])), V = new Map(js('verbi.json'));
  put('v-br', 'EN_G', {
    w: G.w.map(r => { const x = W.get(r[0]); return x && x[2] === r[2] && x[3] ? x[3] : bad('vārds', r[0], r[2]); }),
    s: G.s.map(r => { const x = S.get(String(r[0])); return x && x[1] === r[1] && x[2] ? x[2] : bad('teikums', r[0], r[1]); }),
    v: G.v.map(r => { const x = V.get(r[0]); return x && r.every((p, i) => !p === !x[i]) ? x : bad('darbības vārds', r[0]); })
  });
  for (const v of ['gb', 'us']) {
    const u = v === 'us' ? '-us' : '', E = raw('k-' + v), K = new Map(js(`kartites-${v}.json`).map(([ids, en, t]) => [ids + '|' + en, t]));
    put('k-br' + u, 'EN_K', E.map(e => { const t = K.get(e[0] + '|' + e[2]); return t && t[2].length === e[3].length && t[3].length === e[4].length ? t : bad('kartīte', v, e[2]); }));
    // kurss: visām angļu rindām un id jāsakrīt ar Portugāles variantu
    const c = js(`kurss-${v}.json`), same = (a, b, p) => {
      if (typeof a !== typeof b || Array.isArray(a) !== Array.isArray(b)) bad('kurss', v, p);
      if (a && typeof a === 'object') { const k = Object.keys(a); if (k.join() !== Object.keys(b).join()) bad('kurss', v, p, k, Object.keys(b)); k.forEach(x => same(a[x], b[x], p + '.' + x)); }
      else if (/\.(en|id|key|type|answer|t)$/.test(p) && a !== b) bad('kurss', v, p, a, b);
    };
    const pt = raw('pt' + u); same(pt.pages, c.pages, 'pages'); same(pt.lessons, c.lessons, 'lessons'); same(pt.gram, c.gram, 'gram');
    put('br' + u, 'EN_KURSS', c);
  }
};
module.exports.ui = () => rd('ui.js');
module.exports.reg = '\n    {\n      code: "br",\n      nativeName: "Português (Brasil)",\n      nativeCode: "BR",\n      active: true,\n      uiAvailable: true,\n      dataStatus: "complete",\n      hasStudyData: true,\n      uiPath: "./languages/br/ui.js",\n      dataManifestPath: "./languages/br/data/manifest.js"\n    },';
