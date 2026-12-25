// Spāņu darba versija: sadaļa Kurss (6 lapas, 21 lekcija, Gramatika). Lietotnes failus nemaina.
// node courses/es/app/build.js <izvades mape>
globalThis.window = globalThis;
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../../..'), L = path.join(R, 'courses/es/lessons'), out = path.resolve(process.argv[2]);
const rd = f => JSON.parse(fs.readFileSync(f, 'utf8'));
const langs = fs.readdirSync(L).filter(d => /^[a-z]{2}$/.test(d)).sort((a, b) => (b === 'lv') - (a === 'lv') || a.localeCompare(b));
const reg = fs.readFileSync(path.join(R, 'languages/registry.js'), 'utf8');
const names = { de: 'Deutsch' };
for (const m of reg.matchAll(/code: "(\w+)",\s*nativeName: "([^"]+)"/g)) names[m[1]] = m[2];
const mx = require('./variants.js');
const kart = rd(__dirname + '/kartites-ui.json');
const sub = rd(__dirname + '/subtitle.json'), deUi = rd(__dirname + '/de-ui.json');
fs.mkdirSync(out + '/data', { recursive: true });
for (const l of langs) {
  let ui;
  if (l === 'de') ui = { ...deUi };
  else {
    require(path.join(R, 'languages', l, 'ui.js'));
    if (globalThis.LANGUAGE_UI_STRINGS.__langCode && globalThis.LANGUAGE_UI_STRINGS.__langCode !== l) throw Error('ui ' + l);
    const k = globalThis.LANGUAGE_UI_STRINGS.kurss;
    ui = { title: k.title, back: k.back, tipTitle: k.tipTitle, tipBody: k.tipBody, lessons: k.lessons, lessonsDesc: k.lessonsDesc, tapReveal: k.hints.tapToRevealAnswer, tapContinue: k.hints.tapToContinue, lt: Object.fromEntries(Object.entries(k.lessonItems).map(([n, v]) => [n, v.title])) };
  }
  ui.kart = kart[l];
  const st = l === 'de' ? kart._de : globalThis.LANGUAGE_UI_STRINGS.study;
  ui.study = Object.fromEntries(['mainIdea', 'explanation', 'examples', 'comparison', 'tip', 'important'].map(k => [k, st.sections[k]])); ui.study.th = ['word', 'meaning', 'example'].map(k => st.table[k]);
  if (JSON.stringify(ui.study).includes('null') || Object.keys(ui.study).length !== 7) throw Error(l + ' study');
  for (const [k, v] of Object.entries(ui)) if (!v) throw Error(l + ' ' + k);
  ui.subtitle = sub[l];
  const rn = new Intl.DisplayNames([{ gr: 'el', sr: 'sr-Latn' }[l] || l], { type: 'region' }); ui.variants = [rn.of('ES'), rn.of('MX')];
  const pages = {}, lessons = [];
  for (const p of ['articles', 'pronouns', 'pronunciation', 'consonants', 'verbs', 'sentences']) pages[p] = rd(`${L}/${l}/page-${p}.json`);
  for (let i = 1; i <= 21; i++) lessons.push(rd(`${L}/${l}/lesson-${String(i).padStart(2, '0')}.json`));
  const g = l === 'lv' ? L + '/gramatika-lv' : L + '/gramatika/' + l;
  const gram = fs.readdirSync(g).filter(f => /^\d\d-.*\.json$/.test(f)).sort().map(f => rd(g + '/' + f));
  if (gram.length !== 41)
    throw Error('gramatika ' + l);
  const sec = k => { for (const x of lessons) for (const s of x.sections) if (s.key === k) return s.title; throw Error(l + k); };
  ui.grammar = sec('gramatika'); ui.pronunciation = sec('izruna');
  const save = (n, d) => fs.writeFileSync(`${out}/data/${n}.js`, 'window.ES_KURSS=' + JSON.stringify(d) + ';\n');
  // kā vācu kursā: dialogi, lasāmie teksti un 1. nodarbības piemēri tikai spāniski (tulkojums paliek avota failos pārbaudei)
  const tikaiEs = d => { for (const s of d.sections) for (const g of s.groups) for (const i of g.items) if (/^(dialogi|teksts)$/.test(s.key) || (s.key === 'verbi' && /^p\./.test(i.id))) { if (!i.es) throw Error(l + ' ' + i.id); delete i.lv; } return d; };
  save(l, { l, v: 'es', ui, pages, lessons: lessons.map(d => tikaiEs(JSON.parse(JSON.stringify(d)))), gram });
  const note = mx.note(l);
  save(l + '-mx', { l, v: 'mx', ui, pages: Object.fromEntries(Object.entries(pages).map(([k, d]) => [k, mx.lesson(l, 'page-' + k, d)])), lessons: lessons.map((d, i) => tikaiEs(mx.lesson(l, `lesson-${String(i + 1).padStart(2, '0')}`, d))), gram: gram.map((d, i) => mx.gram(String(i + 1).padStart(2, '0'), d, note, l)) });
  if (l === langs[langs.length - 1] && mx.unused().length) throw Error('Meksikas slānī neizmantots: ' + mx.unused().join(' | '));
}
for (const f of ['style.css', 'mobile-home.css']) fs.copyFileSync(path.join(R, f), `${out}/${f}`);
fs.copyFileSync(__dirname + '/kurss.js', out + '/kurss.js');
fs.copyFileSync(__dirname + '/kurss.css', out + '/kurss.css');
fs.writeFileSync(out + '/index.html', fs.readFileSync(__dirname + '/index.html', 'utf8').replace('/*LANGS*/', JSON.stringify(langs.map(l => [l, names[l] || l]))));
require('child_process').execFileSync('python3', [path.join(__dirname, '../tools/kartites_app.py'), out], { stdio: 'inherit' });
console.log(langs.length, 'valodas');
