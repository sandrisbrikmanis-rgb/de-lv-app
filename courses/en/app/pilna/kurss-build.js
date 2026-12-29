// Sadaļa Kurss angļu darba versijai: 6 lapas, 21 nodarbība, gramatika; GB = pamats, USA = slānis. Izsauc build.js.
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../../../..'), EN = path.join(R, 'courses/en'), L = EN + '/lessons', U = EN + '/variants/us/lessons';
const rd = f => JSON.parse(fs.readFileSync(f, 'utf8')), copy = x => JSON.parse(JSON.stringify(x));
module.exports = (out, uiOf, codes, TX) => {
  const deUi = rd(__dirname + '/kurss-de.json'), study = JSON.parse(fs.readFileSync(__dirname + '/ui-de.json', 'utf8')).study;
  for (const l of codes) {
    let ui, st = study;
    if (l === 'de') ui = { ...deUi };
    else { const u = uiOf(l), k = u.kurss; st = u.study; ui = { title: k.title, back: k.back, tipTitle: k.tipTitle, tipBody: k.tipBody, lessons: k.lessons, lessonsDesc: k.lessonsDesc, tapReveal: k.hints.tapToRevealAnswer, tapContinue: k.hints.tapToContinue, lt: Object.fromEntries(Object.entries(k.lessonItems).map(([n, v]) => [n, v.title])) }; }
    ui.subtitle = TX[l].kurss; ui.variants = [TX[l].gb, TX[l].us];
    const names = [...['articles', 'pronouns', 'pronunciation', 'consonants', 'verbs', 'sentences'].map(p => 'page-' + p), ...Array.from({ length: 21 }, (_, i) => `lesson-${String(i + 1).padStart(2, '0')}`)];
    const us = (n, d) => {
      const f = `${U}/${l}/${n}.json`; d = copy(d); if (!fs.existsSync(f)) return d;
      const x = rd(f), left = new Set(Object.keys(x));
      for (const s of d.sections) for (const g of s.groups) {
        if (g.id && x[g.id]) { Object.assign(g, x[g.id]); left.delete(g.id); }
        g.items = g.items.filter(i => { if (i.id in x) left.delete(i.id); return x[i.id] !== null; }).map(i => ({ ...i, ...x[i.id] }));
      }
      if (left.size) throw Error(`USA slānis ${l} ${n}: ${[...left]}`);
      return d;
    };
    const G = names.map(n => rd(`${L}/${l}/${n}.json`)), A = names.map((n, i) => us(n, G[i]));
    const grd = d => { const a = fs.readdirSync(d).filter(f => /^\d\d-.*\.json$/.test(f)).sort().map(f => rd(d + '/' + f)); if (a.length !== 22) throw Error('gramatika ' + d); return a; };
    const sec = k => { for (const x of G.slice(6)) for (const s of x.sections) if (s.key === k) return s.title; throw Error(l + k); };
    ui.grammar = sec('gramatika'); ui.pronunciation = sec('izruna');
    for (const [k, v] of Object.entries(ui)) if (!v) throw Error(l + ' ' + k);
    const save = (n, v, x, gram) => {
      // dialogi, teksti un 1. nodarbības piemēri tikai angliski (kā vācu un spāņu kursā)
      for (const d of x) for (const s of d.sections) for (const g of s.groups) for (const i of g.items) if (i.en && (/^(dialogi|teksts)$/.test(s.key) || (s.key === 'verbi' && /^p\./.test(i.id)))) delete i.lv;
      fs.writeFileSync(`${out}/data/${n}.js`, 'window.EN_KURSS=' + JSON.stringify({ l, v, ui, pages: Object.fromEntries(x.slice(0, 6).map((d, i) => [names[i].slice(5), d])), lessons: x.slice(6), gram }) + ';\n');
    };
    save(l, 'gb', G, grd(l === 'lv' ? L + '/gramatika-lv' : `${L}/gramatika/${l}`)); save(l + '-us', 'us', A, grd(`${U}/gramatika/${l}`));
  }
};
