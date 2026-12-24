// Pilnā spāņu darba versija: tā pati lietotne (index.html, ui.js, style.css), spāņu dati un skaņa. Lietotnes failus nemaina.
// node courses/es/app/pilna/build.js <izvades mape>
globalThis.window = globalThis;
const fs = require('fs'), path = require('path'), cp = require('child_process');
const R = path.resolve(__dirname, '../../../..'), A = path.join(R, 'courses/es/app'), out = path.resolve(process.argv[2]);
const rd = f => fs.readFileSync(path.join(R, f), 'utf8'), me = f => fs.readFileSync(path.join(__dirname, f), 'utf8');
const put = (f, s) => { fs.mkdirSync(path.dirname(path.join(out, f)), { recursive: true }); fs.writeFileSync(path.join(out, f), s); };
const sub = (s, a, b, n = 1) => { const k = typeof a === 'string' ? s.split(a).length - 1 : (s.match(a) || []).length; if (k !== n) throw Error(`aizstāšana (${k}, vajag ${n}): ${a}`); return typeof a === 'string' ? s.split(a).join(b) : s.replace(a, () => b); };

cp.execFileSync('node', [path.join(A, 'build.js'), out], { stdio: 'inherit' });   // sadaļa Kurss
const kurssHtml = fs.readFileSync(path.join(out, 'index.html'), 'utf8');

// ui.js
const ART = 'el\\/la|los\\/las|un\\/una|unos|unas|una|un|el|la|los|las';
let ui = rd('ui.js');
ui = ui.split('der|die|das').join(ART);
if (/\bder\b.*\bdas\b/.test(ui.replace(/const COMPARISON_ONLY_NOUN_ARTICLES[\s\S]*?const COMPARISON_PHRASE_AUDIO[\s\S]*?\];/, '').split('\n').filter(x => !/^\s*(\/\/|\*|[`"<'])|\["|de: |instruction|answer|prompt|task/.test(x)).join('\n'))) console.warn('pārbaudi: der/die/das');
ui = sub(ui, /const stages = \[[\s\S]*?\n  \];/g, 'const stages = esVerbStages(forms);');
ui = sub(ui, /elements\.cardLevel\.innerHTML = \[\s*t\("verb\.infinitive"\)[\s\S]*?\]\.map/g, 'elements.cardLevel.innerHTML = esVerbLabels().map');
ui = sub(ui, 'state.verbStep = (state.verbStep + 1) % 5;', 'state.verbStep = (state.verbStep + 1) % 7;');
ui = sub(ui, 'function renderStudyCard(card, autoplayToken = cardAutoplayToken) {', 'function renderOneStudyCard(card, autoplayToken = cardAutoplayToken) {');
ui = sub(ui, 'const raw = String(value || "");\n    const rules = collectAccentRules(accentRules);', 'const raw = String(value || "");\n    if (/[*_]/.test(raw)) return escapeStudyCardText(raw).replace(/\\*([^*]+)\\*/g, \'<span class="study-accent-blue" lang="es">$1</span>\').replace(/_([^_]+)_/g, \'<span class="study-accent-purple">$1</span>\');\n    const rules = collectAccentRules(accentRules);');
ui = sub(ui, '  unlockCardAudioPlayback().finally(startPlayback);', `  const token = cardAutoplayToken;
  Promise.all([unlockCardAudioPlayback(), window.EsAudio.prepare(src)]).then(() => {
    if (button ? button.dataset.audioSrc !== src : token !== cardAutoplayToken) return;
    if (activeCardAudio && !activeCardAudio.paused) return;
    startPlayback();
  }).catch((error) => console.error("Skaņa:", error));`);
ui = sub(ui, '.replace(/[A-Z]{2,3}-DE\\b/g, pair)', '.replace(/[A-Z]{2,3}-ES\\b/g, pair)');
ui = sub(ui, '  document.title = localizedAppTitle();', '  esRenderVariantSwitch();\n  document.title = localizedAppTitle();');
put('ui.js', ui + me('ui-es.js'));

for (const f of ['groups.js', 'storage.js', 'confetti.browser.js', 'premium.js', 'splash-anim.js', 'splash-anim.css', 'languages/i18n.js', 'languages/launch.js', 'languages/launch.css', 'languages/launch-config.js']) put(f, rd(f));
put('wordRain.js', rd('wordRain.js').split('der|die|das').join(ART));
put('languages/language-context.js', sub(rd('languages/language-context.js'), 'const TARGET_LANGUAGE = "de";', 'const TARGET_LANGUAGE = "es";'));
put('languages/datasets.js', rd('languages/datasets.js'));
put('es-dati.js', me('es-dati.js'));
for (const f of ['assets/home-eagle.webp', 'assets/icon-only.png', 'assets/splash/base.webp', 'assets/splash/bub_A.webp', 'assets/splash/bub_ahi.webp', 'assets/splash/bub_ain.webp', 'assets/splash/bub_ajp.webp', 'assets/splash/bub_wen.webp', 'assets/splash/globe.webp', 'assets/splash/splash.mp3']) put(f, cp.execFileSync('git', ['show', 'HEAD:' + f], { cwd: R, maxBuffer: 1e8 }));

// valodas: visas izejas valodas + vācu, bez spāņu
let reg = rd('languages/registry.js');
reg = sub(reg, /\{\s*code: "es",[\s\S]*?\},/g, '{\n      code: "de",\n      nativeName: "Deutsch",\n      nativeCode: "DE",\n      active: true,\n      uiAvailable: true,\n      uiPath: "./languages/de/ui.js"\n    },');
put('languages/registry.js', reg);
const W = require('./ui-vardi.js'), codes = [...reg.matchAll(/code: "(\w\w)"/g)].map(m => m[1]);
if (codes.length !== 32) throw Error('valodas ' + codes.length);
const map = (x, f) => x && typeof x === 'object' ? (Array.isArray(x) ? x.map(y => map(y, f)) : Object.fromEntries(Object.entries(x).map(([k, v]) => [k, map(v, f)]))) : typeof x === 'string' ? f(x) : x;
const paths = (x, p = '') => Object.entries(x).flatMap(([k, v]) => v && typeof v === 'object' ? paths(v, p + k + '.') : [p + k]);
const uiOf = l => { const f = path.join(R, 'languages', l, 'ui.js'); delete require.cache[require.resolve(f)]; require(f); return JSON.parse(JSON.stringify(globalThis.LANGUAGE_UI_STRINGS)); };
const EN = uiOf('en');
for (const l of codes) {
  let d;
  if (l === 'de') {
    d = { __langCode: 'de', ...JSON.parse(me('ui-de.json')), kurss: EN.kurss, premium: EN.premium, sources: EN.sources };
    const miss = paths(EN).filter(p => !/^(kurss|premium|sources)\./.test(p) && !paths(d).includes(p)); if (miss.length) throw Error('de: ' + miss);
  } else {
    const { kurss, premium, sources, __langCode, ...rest } = uiOf(l);
    if (__langCode !== l) throw Error(l);
    const f = s => { for (const [a, b] of W[l]) s = s.split(a).join(b); return s.replace(/\bDE\b(?= ?[→➔])|(?<=[→➔] ?)DE\b|(?<=-)DE$/g, 'ES').replace(/Präteritum/g, 'Indefinido').replace(/Partizip[- ]II/g, 'Participio').replace(/Präsens/g, 'Presente').replace(/Konjunktiv II/g, 'Subjuntivo'); };
    d = { __langCode: l, ...map(rest, f), kurss, premium, sources }; d.study.table.german = 'ES';
    const bad = paths(rest).filter(p => !/comparisonBadge/.test(p) && /\bDE\b|Präteritum|Partizip/.test(p.split('.').reduce((o, k) => o[k], d))); if (bad.length) throw Error(l + ' ' + bad);
  }
  put(`languages/${l}/ui.js`, 'window.LANGUAGE_UI_STRINGS=' + JSON.stringify(d) + ';\n');
}

// index.html
let h = rd('index.html').replace(/(\.(?:js|css))\?v=\d+/g, '$1');
h = sub(h, '<title>X Orbiglot</title>', '<title>Spāņu kurss: darba versija</title>\n  <meta name="claude:search" content="Spāņu valodas kursa darba versija: A1–C2 vārdu kartītes, teikumi, darbības vārdi un nodarbības 32 valodās, ar izrunas skaņu Spānijas un Meksikas variantam. Lietotnes izskats ar sākuma izvēlni un kartītēm.">');
h = sub(h, /\s*<link rel="manifest"[^>]*>/g, ''); h = h.replace(/\s*<meta http-equiv="(?:Cache-Control|Pragma|Expires)"[^>]*>/g, '');
h = sub(h, '<link rel="stylesheet" href="./splash-anim.css">', '<link rel="stylesheet" href="./splash-anim.css">\n  <link rel="stylesheet" href="./kurss.css">\n  <link rel="stylesheet" href="./es.css">');
h = sub(h, /\s*<script src="\.\/audio-index\.js"><\/script>/g, '');
h = sub(h, './languages/data-loader.js', './es-dati.js');
const panel = kurssHtml.match(/<section class="kurss-overlay" id="kurssPanel"[\s\S]*?<\/section>/)[0].replace('id="kurssPanel"', 'id="esKurss" hidden');
const names = Object.fromEntries(codes.map(l => { const r = new Intl.DisplayNames([{ gr: 'el', sr: 'sr-Latn' }[l] || l], { type: 'region' }); return [l, [r.of('ES'), r.of('MX')]]; }));
const L = kurssHtml.match(/window\.LANGS=(\[\[.*?\]\]);/)[1];
h = sub(h, '<script src="./storage.js"></script>', panel + `\n  <script>window.LANGS=${L};window.ES_APP=true;window.ES_NAMES=${JSON.stringify(names)};</script>\n  <script src="./kurss.js"></script>\n  <script src="./storage.js"></script>`);
put('index.html', h);
put('es.css', me('es.css'));
cp.execFileSync('python3', [path.join(__dirname, 'dati.py'), out], { stdio: 'inherit' });
console.log('gatavs', out);
