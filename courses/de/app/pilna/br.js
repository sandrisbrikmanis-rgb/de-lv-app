// "Português (Brasil)" (kods br) vācu darba versijai. Avoti: courses/de/br/. Vācu pusi ņem no data/pt; ja tulkojums vairs nesakrīt ar vācu tekstu, būve apstājas un nosauc vietu.
const fs = require('fs'), path = require('path');
const B = path.resolve(__dirname, '../../br'), rd = f => fs.readFileSync(path.join(B, f), 'utf8'), bad = (...a) => { throw Error('br: ' + a.join(' | ')); };
const tsv = f => rd(f).trimEnd().split('\n').slice(1).map(x => x.split('\t')), one = w => Object.values(w)[0];
// pt = {data/pt/<n>.js: {globālais mainīgais: vērtība}} → tas pats ar data/br/
module.exports.dati = pt => {
  const P = JSON.parse(JSON.stringify(pt)), g = n => P[`data/pt/${n}.js`] || bad('nav', n), W = new Map(tsv('vardi.tsv').map(r => [r[0], r])), K = require(B + '/kartites.js').studijas;
  let n = 0, k = 0;
  for (const l of ['a1', 'a2', 'b1', 'b2', 'c1', 'c2']) one(g(l)).forEach((x, i) => {
    const id = `${l}:${i}`, r = W.get(id), de = [x.de_article, x.de].filter(Boolean).join(' ');
    if (!r || r[2] !== de && r[2] !== x.de || !r[3]) bad('vārds', id, de, r); x.lv = r[3]; n++;
    if (x.study) { x.study = K[id] || bad('kartīte', id); k++; }
  });
  if (n !== W.size || k !== Object.keys(K).length) bad('skaits', n, W.size, k);
  const S = tsv('teikumi.tsv'), s = one(g('sentences')); if (S.length !== s.length) bad('teikumi', S.length);
  S.forEach(r => { const x = s[r[0]]; if (x?.de !== r[1] || !r[2]) bad('teikums', r); x.lv = r[2]; });
  const V = new Map(JSON.parse(rd('verbi.json'))), F = ['infinitiv', 'praesens', 'imperfektIndikativ', 'imperfektKonjunktiv', 'partizipVergangenheit'], v = one(g('verbs'));
  if (V.size !== v.length) bad('darbības vārdi', V.size);
  v.forEach(x => { const r = V.get(x.infinitiv.de) || bad('darbības vārds', x.infinitiv.de); F.forEach((f, i) => { if (!x[f] !== !r[i]) bad('forma', x.infinitiv.de, f); if (x[f]) x[f].lv = r[i]; }); });
  const c = require(B + '/kurss.js')();
  P['data/pt/courseLessons.js'] = { COURSE_LESSON_HTML: c.COURSE_LESSON_HTML, COURSE_LESSON_DATA: c.COURSE_LESSON_DATA };
  P['data/pt/courseTrainingCards.js'] = c.cards;
  return Object.fromEntries(Object.entries(P).map(([f, w]) => [f.replace('/pt/', '/br/'), w]));
};
module.exports.ui = () => rd('ui.js');
module.exports.reg = '\n    {\n      code: "br",\n      nativeName: "Português (Brasil)",\n      nativeCode: "BR",\n      active: true,\n      uiAvailable: true,\n      dataStatus: "complete",\n      hasStudyData: true,\n      uiPath: "./languages/br/ui.js",\n      dataManifestPath: "./languages/br/data/manifest.js"\n    },';
