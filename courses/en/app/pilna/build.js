// Pilnā angļu darba versija: tā pati lietotne (index.html, ui.js, style.css), angļu dati un skaņa. Lietotnes failus nemaina.
// node courses/en/app/pilna/build.js <izvades mape>   (APP_LANG=<cita repo mape>: saskarnes tekstus languages/<l>/ui.js ņem no turienes, piem., no spanu-valoda, kur tie ir jaunāki)
globalThis.window = globalThis;
const fs = require('fs'), path = require('path'), cp = require('child_process'), zlib = require('zlib');
const R = path.resolve(__dirname, '../../../..'), out = path.resolve(process.argv[2]), LR = path.resolve(process.env.APP_LANG || R);
const rd = f => fs.readFileSync(path.join(R, f), 'utf8'), me = f => fs.readFileSync(path.join(__dirname, f), 'utf8');
const put = (f, s) => { fs.mkdirSync(path.dirname(path.join(out, f)), { recursive: true }); fs.writeFileSync(path.join(out, f), s); };
const sub = (s, a, b, n = 1) => { const k = typeof a === 'string' ? s.split(a).length - 1 : (s.match(a) || []).length; if (k !== n) throw Error(`aizstāšana (${k}, vajag ${n}): ${a}`); return typeof a === 'string' ? s.split(a).join(b) : s.replace(a, () => b); };
fs.mkdirSync(out + '/data', { recursive: true });

// ui.js
const ART = 'the|an|a';
let ui = require('./rakstit.js')(rd('ui.js'), sub).split('der|die|das').join(ART);
ui = sub(ui, /const stages = \[[\s\S]*?\n  \];/g, 'const stages = enVerbStages(forms);');
ui = sub(ui, /elements\.cardLevel\.innerHTML = \[\s*t\("verb\.infinitive"\)[\s\S]*?\]\.map/g, 'elements.cardLevel.innerHTML = enVerbLabels().map');
ui = sub(ui, 'state.verbStep = (state.verbStep + 1) % 5;', 'state.verbStep = (state.verbStep + 1) % enVerbStages(verbForms(currentVerb())).length;');
ui = sub(ui, 'function renderStudyCard(card, autoplayToken = cardAutoplayToken) {', 'function renderOneStudyCard(card, autoplayToken = cardAutoplayToken) {');
ui = sub(ui, 'const raw = String(value || "");\n    const rules = collectAccentRules(accentRules);', 'const raw = String(value || "");\n    if (/[*_]/.test(raw)) return escapeStudyCardText(raw).replace(/\\*([^*]+)\\*/g, \'<span class="study-accent-blue" lang="en">$1</span>\').replace(/_([^_]+)_/g, \'<span class="study-accent-purple">$1</span>\');\n    const rules = collectAccentRules(accentRules);');
ui = sub(ui, '  unlockCardAudioPlayback().finally(startPlayback);', `  const token = cardAutoplayToken;
  Promise.all([unlockCardAudioPlayback(), window.EnAudio.prepare(src)]).then(() => {
    if (button ? button.dataset.audioSrc !== src : token !== cardAutoplayToken) return;
    if (activeCardAudio && !activeCardAudio.paused) return;
    startPlayback();
  }).catch((error) => console.error("Skaņa:", error));`);
ui = sub(ui, '.replace(/[A-Z]{2,3}-DE\\b/g, pair)', '.replace(/[A-Z]{2,3}-EN\\b/g, pair)');
ui = sub(ui, '  document.title = localizedAppTitle();', '  enRenderVariantSwitch();\n  document.title = localizedAppTitle();');
ui = sub(ui, 'state.spellingCorrect = typedAnswerIsCorrect(', 'state.spellingCorrect = enTypedAnswerIsCorrect(');
put('ui.js', ui + me('ui-en.js'));
for (const f of ['groups.js', 'storage.js', 'confetti.browser.js', 'premium.js', 'splash-anim.js', 'splash-anim.css', 'style.css', 'mobile-home.css', 'languages/i18n.js', 'languages/launch.js', 'languages/launch.css', 'languages/launch-config.js', 'languages/datasets.js']) put(f, rd(f));
put('wordRain.js', rd('wordRain.js').split('der|die|das').join(ART));
put('languages/language-context.js', sub(rd('languages/language-context.js'), 'const TARGET_LANGUAGE = "de";', 'const TARGET_LANGUAGE = "en";'));
for (const f of ['en-dati.js', 'en-ielade.js', 'en.css', 'kurss.js', 'kurss.css']) put(f, me(f));
for (const f of ['assets/icon-only.png', 'assets/splash/base.webp', 'assets/splash/bub_A.webp', 'assets/splash/bub_ahi.webp', 'assets/splash/bub_ain.webp', 'assets/splash/bub_ajp.webp', 'assets/splash/bub_wen.webp', 'assets/splash/globe.webp', 'assets/splash/splash.mp3']) put(f, cp.execFileSync('git', ['show', 'HEAD:' + f], { cwd: R, maxBuffer: 1e8 }));

// valodas: visas izejas valodas + vācu, bez angļu
let reg = rd('languages/registry.js');
reg = sub(reg, /\{\s*code: "en",[\s\S]*?\},/g, '{\n      code: "de",\n      nativeName: "Deutsch",\n      nativeCode: "DE",\n      active: true,\n      uiAvailable: true,\n      uiPath: "./languages/de/ui.js"\n    },');
const BR = require('./br.js');   // Português (Brasil): savi avoti courses/en/br/
put('languages/registry.js', sub(reg, /code: "pt",[\s\S]*?\},/g, reg.match(/code: "pt",[\s\S]*?\},/)[0] + BR.reg));
put('languages/br/ui.js', BR.ui());
put('languages/i18n.js', sub(rd('languages/i18n.js'), 'document.documentElement.lang = code;', 'document.documentElement.lang = code === "br" ? "pt-BR" : code;'));
const codes = [...reg.matchAll(/code: "(\w\w)"/g)].map(m => m[1]), TX = JSON.parse(me('ui-teksti.json'));
if (codes.length !== 32 || codes.some(l => !TX[l])) throw Error('valodas ' + codes.length);
const map = (x, f) => x && typeof x === 'object' ? (Array.isArray(x) ? x.map(y => map(y, f)) : Object.fromEntries(Object.entries(x).map(([k, v]) => [k, map(v, f)]))) : typeof x === 'string' ? f(x) : x;
const paths = (x, p = '') => Object.entries(x).flatMap(([k, v]) => v && typeof v === 'object' ? paths(v, p + k + '.') : [p + k]);
const at = (x, p) => p.split('.').reduce((o, k) => o[k], x);
const uiOf = l => { const f = path.join(LR, 'languages', l, 'ui.js'); delete require.cache[require.resolve(f)]; require(f); return JSON.parse(JSON.stringify(globalThis.LANGUAGE_UI_STRINGS)); };
const EN = uiOf('en'), VACU = /\bDE\b|Präteritum|Partizip|Präsens|Konjunktiv|Deutsch|German(?!y)|[Vv]ācu|vācisk|[Нн]емск|[Нн]імецьк|[Нн]імець|[Нн]емецк|[Гг]ерманск|[Nn]jema[čc]k|[Nn]ema[čc]k|[Nn]ěm|(?<!\p{L})[Nn]em[eč]|\b[Tt]ysk|[Aa]lem[áaã]|[Ss]aksa|[Aa]llemand|[Γγ]ερμαν|[Nn]émet|[Þþ]ýsk|[Tt]edesc|[Dd]äitsch|[Vv]oki[eš]|[Dd]uits|niemieck|[Gg]erman[ăao]|[Gg]jerman|[Aa]lman/u;
for (const l of codes) {
  const x = TX[l]; let d;
  if (l === 'de') {
    d = { __langCode: 'de', ...JSON.parse(me('ui-de.json')), kurss: EN.kurss, premium: EN.premium, sources: EN.sources };
    const miss = paths(EN).filter(p => !/^(kurss|premium|sources)\./.test(p) && !paths(d).includes(p)); if (miss.length) throw Error('de: ' + miss);
  } else {
    const { kurss, premium, sources, __langCode, ...rest } = uiOf(l); if (__langCode !== l) throw Error(l);
    d = { __langCode: l, ...map(rest, s => s.replace(/<strong>DE→/g, '<strong>EN→').replace(/→DE<\/strong>/g, '→EN</strong>').replace(/Präteritum/g, 'Past simple').replace(/Partizip-II/g, 'Past-participle').replace(/Partizip II/g, 'Past participle').replace(/Präsens/g, 'Present').replace(/Konjunktiv II/g, 'Present perfect').replace(/^Infinitiv$/, 'Infinitive')), kurss, premium, sources };
  }
  d.splash.title = x.title; d.splash.subtitle = d.languageSelect.footer = x.learn; d.app.title = `${x.title} • ${l.toUpperCase()}-EN`; d.app.subtitle = x.subtitle; d.app.shellLabel = x.shell;
  d.direction.deToNative = '🔄 EN ➔ {code}'; d.direction.nativeToDe = '🔄 {code} ➔ EN'; d.spelling.writeGerman = x.write; d.study.hints.tapToRevealGerman = x.tap; d.study.table.german = 'EN';
  if (l === 'hu') d.info.directionBody = d.info.directionBody.replace('váltáshoz a <strong>EN', 'váltáshoz az <strong>EN');
  if (l === 'mk') d.info.directionBody = d.info.directionBody.replace('за да префрлите', 'за да се префрлите');
  const bad = paths(d).filter(p => !/^(kurss|premium|sources)\./.test(p) && !/comparisonBadge|^study\.table\.native$/.test(p) && typeof at(d, p) === 'string' && (l === 'de' ? /[Ss]panisch|\bES\b|Indefinido|Participio|Subjuntivo/ : VACU).test(at(d, p)));
  if (bad.length) throw Error(l + ' vācu kursa teksts: ' + bad.map(p => p + '=' + at(d, p)).join(' | '));
  put(`languages/${l}/ui.js`, 'window.LANGUAGE_UI_STRINGS=' + JSON.stringify(d) + ';\n');
}
require('./kurss-build.js')(out, uiOf, codes, TX);

// index.html
const kurssHtml = me('kurss.html');
let h = rd('index.html').replace(/(\.(?:js|css))\?v=\d+/g, '$1');
h = sub(h, '<title>X Orbiglot</title>', '<title>Angļu kurss: darba versija</title>\n  <meta name="claude:search" content="Angļu valodas kursa darba versija: A1–C2 vārdu kartītes, teikumi, darbības vārdi, nodarbības un gramatika 32 valodās, britu un amerikāņu variants, ar skaņu. Lietotnes izskats ar sākuma izvēlni un kartītēm.">');
h = sub(h, /\s*<link rel="manifest"[^>]*>/g, ''); h = h.replace(/\s*<meta http-equiv="(?:Cache-Control|Pragma|Expires)"[^>]*>/g, '');
h = sub(h, '<link rel="stylesheet" href="./splash-anim.css">', '<link rel="stylesheet" href="./splash-anim.css">\n  <link rel="stylesheet" href="./kurss.css">\n  <link rel="stylesheet" href="./en.css">');
h = sub(h, /\s*<script src="\.\/audio-index\.js"><\/script>/g, '');
h = sub(h, './languages/data-loader.js', './en-dati.js');
const panel = kurssHtml.match(/<section class="kurss-overlay" id="kurssPanel"[\s\S]*?<\/section>/)[0].replace('id="kurssPanel"', 'id="enKurss" hidden');
const names = Object.fromEntries(codes.flatMap(l => [[l, [TX[l].gb, TX[l].us]], ...(l === 'pt' ? [['br', [TX.pt.gb, TX.pt.us]]] : [])])), nn = Object.fromEntries([...reg.matchAll(/code: "(\w+)",\s*nativeName: "([^"]+)"/g)].map(m => [m[1], m[2]]));
h = sub(h, '<script src="./storage.js"></script>', panel + `\n  <script>window.LANGS=${JSON.stringify(codes.flatMap(l => l === 'pt' ? [[l, nn[l]], ['br', 'Português (Brasil)']] : [[l, nn[l]]]))};window.EN_APP=true;window.EN_NAMES=${JSON.stringify(names)};</script>\n  <script src="./en-ielade.js"></script>\n  <script src="./kurss.js"></script>\n  <script src="./storage.js"></script>`);
// sākuma ekrāna foto: Lielbritānija — lauva, ASV — baltgalvas ērglis (maina enRenderVariantSwitch)
h = sub(h, 'class="mh-eagle" src="./assets/home-eagle.webp"', 'class="mh-eagle" src="./assets/home-lion.webp"');
for (const f of ['home-lion.webp', 'home-bald-eagle.webp']) put('assets/' + f, fs.readFileSync(path.join(__dirname, f)));
put('index.html', h);
cp.execFileSync('python3', [path.join(__dirname, 'dati.py'), out], { stdio: 'inherit' });
BR(out);

// saspiež datus (sk. en-ielade.js); USA failos skaitlis = tāda pati rinda kā GB failā
const D = path.join(out, 'data'), raw = {};
for (const f of fs.readdirSync(D)) { const [, v, d] = fs.readFileSync(path.join(D, f), 'utf8').match(/^window\.(\w+)=([\s\S]*);\n$/); raw[f.slice(0, -3)] = [v, d]; }
const strings = (x, a = []) => { if (typeof x === 'number') throw Error('skaitlis'); if (typeof x === 'string') a.push(x); else if (x && typeof x === 'object') Object.values(x).forEach(y => strings(y, a)); return a; };
const packs = {}, packOf = n => /^[vk]-(gb|us)$/.test(n) ? 'en' : n.match(/^(?:[vk]-)?(\w\w)/)[1];   // viena pakotne katrai valodai + kopīgā angļu puse
for (const [n, [v, d]] of Object.entries(raw)) {
  let t = d, base = n === 'k-us' ? 'k-gb' : n === 'v-us' ? 'v-gb' : n === 'ix-us' ? '' : /-us$/.test(n) ? n.slice(0, -3) : '';
  const o = JSON.parse(d); strings(o);
  if (base) { const m = new Map(); strings(JSON.parse(raw[base][1])).forEach((x, i) => m.has(x) || m.set(x, i)); t = JSON.stringify(o, (k, x) => typeof x === 'string' && m.has(x) ? m.get(x) : x); }
  (packs[packOf(n)] = packs[packOf(n)] || {})[n] = [v, zlib.gzipSync(t, { level: 9 }).toString('base64'), ...(base ? [base] : [])];
  fs.unlinkSync(path.join(D, n + '.js'));
}
for (const [n, p] of Object.entries(packs)) put(`data/${n}.js`, `window.EN_Z=${JSON.stringify(p)};\n`);
cp.execFileSync('python3', ['-c', `from PIL import Image; p='${out}/assets/icon-only.png'; Image.open(p).convert('RGBA').resize((480,480), Image.LANCZOS).save(p, optimize=True)`]);
console.log('gatavs', out);
