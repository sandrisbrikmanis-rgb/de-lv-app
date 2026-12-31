// Vācu kursa darba versija: tā pati lietotne ar šī zara datiem un skaņu, sagatavota vienai tīmekļa lapai. Lietotnes failus nemaina.
// APP_LANG=<repo mape ar jaunākajiem languages/*/ui.js, tagad spanu-valoda> APP_BASE=<repo mape ar main> node courses/de/app/pilna/build.js <izvades mape>
// Saskarnes teksti: ja atslēga mainīta tikai vienā zarā (pret main), ņem mainīto; ja abos, ņem APP_LANG. Sarakstu izdrukā.
const fs = require('fs'), path = require('path'), zlib = require('zlib'), vm = require('vm'), cp = require('child_process');
const R = path.resolve(__dirname, '../../../..'), out = path.resolve(process.argv[2]), MAX = 1000000;
const rd = f => fs.readFileSync(path.join(R, f), 'utf8'), me = f => fs.readFileSync(path.join(__dirname, f), 'utf8');
const put = (f, s) => { fs.mkdirSync(path.dirname(path.join(out, f)), { recursive: true }); fs.writeFileSync(path.join(out, f), s); };
const sub = (s, a, b, n = 1) => { const k = typeof a === 'string' ? s.split(a).length - 1 : (s.match(a) || []).length; if (k !== n) throw Error(`aizstāšana (${k}, vajag ${n}): ${a}`); return typeof a === 'string' ? s.split(a).join(b) : s.replace(a, () => b); };
const run = f => { const w = {}; w.window = w; vm.runInNewContext(fs.readFileSync(f, 'utf8'), w); delete w.window; return w; };

let ui = require('./rakstit.js')(rd('ui.js'), sub);
// 9. nodarbības vingrinājums (kartītes ar `forms`) rādījās tikai latviski: citās valodās sadaļu pazina pēc latviskā virsraksta
ui = sub(ui, /function isCourseExerciseCardShape\(card\) \{[\s\S]*?return Boolean\(\n/g, 'function isCourseExerciseCardShape(card) {\n  if (!card || typeof card !== "object") return false;\n  return Boolean(\n    Array.isArray(card.forms) ||\n');
ui = sub(ui, '  unlockCardAudioPlayback().finally(startPlayback);', `  const token = cardAutoplayToken;
  Promise.all([unlockCardAudioPlayback(), window.DeAudio.prepare(src)]).then(() => {
    if (button ? button.dataset.audioSrc !== src : token !== cardAutoplayToken) return;
    if (activeCardAudio && !activeCardAudio.paused) return;
    startPlayback();
  }).catch((error) => console.error("Skaņa:", error));`);
ui = sub(ui, '  audio.src = resolveAudioUrl(src);', '  audio.src = window.DeAudio.url(src);');
ui = sub(ui, 'async function pathExistsForCardSearch(url) {\n', 'async function pathExistsForCardSearch(url) {\n  return window.DeDati.has(url);\n');
ui = sub(ui, 'async function fetchDatasetEntriesForCardSearch(path, globalName) {\n', 'async function fetchDatasetEntriesForCardSearch(path, globalName) {\n  return path && globalName ? window.DeDati.entries(path, globalName).catch(() => []) : [];\n');
put('ui.js', ui);
let dl = rd('languages/data-loader.js');
dl = sub(dl, '  async function pathExists(url) {\n', '  async function pathExists(url) {\n    return url ? window.DeDati.has(url) : false;\n');
dl = sub(dl, '  function loadScript(src) {\n', '  function loadScript(src) {\n    if (src.includes("/data/") && !src.includes("/languages/")) return window.DeDati.load(src);\n');
dl = sub(dl, 'nativeLanguage === "pt" ||', 'nativeLanguage === "pt" || nativeLanguage === "br" ||');
put('languages/data-loader.js', dl);
const BR = require('./br.js'), PTR = 'dataManifestPath: "./languages/pt/data/manifest.js"\n    },';   // Português (Brasil): courses/de/br/
put('languages/registry.js', sub(rd('languages/registry.js'), PTR, PTR + BR.reg));
put('languages/i18n.js', sub(rd('languages/i18n.js'), 'document.documentElement.lang = code;', 'document.documentElement.lang = code === "br" ? "pt-BR" : code;'));
put('languages/br/ui.js', BR.ui());
put('languages/br/data/manifest.js', rd('languages/pt/data/manifest.js').replace(/data\/pt\//g, 'data/br/').replace(/(ativeLanguage|code): "pt"/g, '$1: "br"'));
for (const f of ['groups.js', 'storage.js', 'confetti.browser.js', 'premium.js', 'splash-anim.js', 'splash-anim.css', 'style.css', 'mobile-home.css', 'wordRain.js', 'languages/language-context.js', 'languages/launch.js', 'languages/launch.css', 'languages/launch-config.js', 'languages/datasets.js']) put(f, rd(f));
for (const f of ['assets/home-eagle.webp', 'assets/icon-only.png', ...['base.webp', 'bub_A.webp', 'bub_ahi.webp', 'bub_ain.webp', 'bub_ajp.webp', 'bub_wen.webp', 'globe.webp', 'splash.mp3'].map(x => 'assets/splash/' + x)]) put(f, fs.readFileSync(path.join(R, f)));
put('vacu-dati.js', me('vacu-dati.js'));

const codes = [...rd('languages/registry.js').matchAll(/code: "(\w\w)"/g)].map(m => m[1]);
if (codes.length !== 32) throw Error('valodas ' + codes.length);
const flat = (x, p = '', o = {}) => { for (const [k, v] of Object.entries(x)) v && typeof v === 'object' ? flat(v, p + k + '.', o) : o[p + k] = v; return o; };
const L = d => l => run(path.join(d, 'languages', l, 'ui.js')).LANGUAGE_UI_STRINGS, own = L(R), nw = L(process.env.APP_LANG || R), old = L(process.env.APP_BASE || R);
const SETS = ['a1', 'a2', 'b1', 'b2', 'c1', 'c2', 'sentences', 'verbs', 'courseLessons', 'dialogueIdMap', 'nounArticles', 'courseTrainingCards'];
let both = 0, ref;
for (const l of codes) {
  const u = own(l), a = flat(u), b = flat(nw(l)), c = flat(old(l));
  for (const k in a) if (k in b && a[k] !== b[k] && a[k] !== undefined) {
    if (typeof b[k] !== typeof a[k]) throw Error(l + ' ' + k);
    if (b[k] === c[k]) continue;                        // mainīts tikai šajā zarā
    if (a[k] !== c[k]) { both++; console.log('abos zaros mainīts', l, k, '|', a[k], '|', b[k]); }
    const p = k.split('.'), z = p.pop(); p.reduce((o, q) => o[q], u)[z] = b[k];
  }
  if (Object.values(flat(u)).some(x => typeof x === 'function')) throw Error('funkcija ' + l);
  put(`languages/${l}/ui.js`, 'window.LANGUAGE_UI_STRINGS=' + JSON.stringify(u) + ';\n');
  put(`languages/${l}/data/manifest.js`, rd(`languages/${l}/data/manifest.js`));
  const P = {};
  for (const s of SETS) {
    const f = l === 'lv' ? `data/${s}.js` : `data/${l}/${s}.js`;
    if (!fs.existsSync(path.join(R, f))) { if (/^[abc][12]$|sentences|verbs|courseLessons/.test(s)) throw Error('nav ' + f); console.log('nav (tāpat kā lietotnē, tad ņem latviešu failu)', f); continue; }
    const w = run(path.join(R, f)); if (!Object.keys(w).length) throw Error('tukšs ' + f);
    const j = JSON.stringify(w); (function chk(x, p) { if (typeof x === 'function' || x === undefined) throw Error(f + ' ' + p); if (x && typeof x === 'object') for (const k in x) chk(x[k], p + '.' + k); })(w, '');
    P[f] = JSON.parse(j);
  }
  // vācu pusei jābūt vienādai visās valodās
  const de = ['a1', 'a2', 'b1', 'b2', 'c1', 'c2'].flatMap(s => Object.values(P[l === 'lv' ? `data/${s}.js` : `data/${l}/${s}.js`])[0].map(x => [x.de_article, x.de, x.de_plural].join('|')));
  if (!ref) ref = de; else if (de.length !== ref.length || de.some((x, i) => x !== ref[i])) { const i = de.findIndex((x, i) => x !== ref[i]); console.log('VĀCU PUSE atšķiras', l, de.length, ref.length, de.filter((x, i) => x !== ref[i]).length, de[i], '<>', ref[i]); }
  const save = (l, P) => put(`data/${l}.js`, `window.DE_Z=${JSON.stringify(zlib.gzipSync(JSON.stringify(P), { level: 9 }).toString('base64'))};\n`);
  save(l, P); if (l === 'pt') save('br', BR.dati(P));
}
console.log('valodas', codes.length, 'vārdi', ref.length, 'abos zaros mainītas saskarnes atslēgas', both);

// skaņa: ap 1 MB gabali
const AU = path.join(R, 'public/audio'), names = fs.readdirSync(AU).filter(f => f.endsWith('.mp3')).sort(), all = run(path.join(R, 'audio-index.js'));
if (all.AUDIO_ALL_FILES.size !== names.length || names.some(n => !all.AUDIO_ALL_FILES.has(n)) || Object.keys(all.AUDIO_CASE_MAP).length) throw Error('audio-index.js nesakrīt ar failiem');
let buf = [], len = 0, c = 1, tot = 0; const g = [], flush = () => put(`audio/de-${String(c).padStart(3, '0')}.mp3`, Buffer.concat(buf));
for (const n of names) { const b = fs.readFileSync(path.join(AU, n)); if (len + b.length > MAX) { flush(); buf = []; len = 0; c++; } buf.push(b); len += b.length; tot += b.length; g.push(b.length); }
flush(); put('audio-index.js', `window.DE_AUDIO=${JSON.stringify({ max: MAX, f: names, g })};\n`); console.log('skaņa', names.length, 'faili', c, 'gabali', (tot / 1e6).toFixed(1), 'MB');

let h = rd('index.html').replace(/(\.(?:js|css))\?v=\d+/g, '$1');
h = sub(h, '<title>X Orbiglot</title>', '<title>Vācu kurss: darba versija</title>\n  <meta name="claude:search" content="Vācu valodas kursa darba versija: A1–C2 vārdu kartītes, teikumi, darbības vārdi un nodarbības 33 valodās, ar izrunas skaņu. Lietotnes izskats ar sākuma izvēlni un kartītēm.">');
h = sub(h, /\s*<link rel="manifest"[^>]*>/g, ''); h = h.replace(/\s*<meta http-equiv="(?:Cache-Control|Pragma|Expires)"[^>]*>/g, '');
h = sub(h, /\s*<script src="\.\/audio-index\.js"><\/script>/g, '');
h = sub(h, '<script src="./storage.js"></script>', '<script src="./audio-index.js"></script>\n  <script src="./vacu-dati.js"></script>\n  <script src="./storage.js"></script>');
put('index.html', h);
cp.execFileSync('python3', ['-c', `from PIL import Image; p='${out}/assets/icon-only.png'; Image.open(p).convert('RGBA').resize((480,480), Image.LANCZOS).save(p, optimize=True)`]);
console.log('gatavs', out);
