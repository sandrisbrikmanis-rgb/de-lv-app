// Vācu darba versija: saspiestie dati un skaņa. Datu fails data/<valoda>.js: window.DE_Z = gzip+base64 no {ceļš: {globālais mainīgais: vērtība}}.
(function () {
  const packs = {}, files = {}, urls = {}, IX = new Map();
  const langOf = (p) => (String(p).match(/data\/([a-z]{2})\/[^/]+\.js/) || [])[1] || "lv";
  const clean = (p) => String(p).replace(/^\.\//, "").replace(/\?.*$/, "");
  let queue = Promise.resolve();   // pa vienam: visi faili raksta to pašu window.DE_Z
  const get = (l) => new Promise((ok, no) => {
    const s = document.createElement("script"); s.src = "data/" + l + ".js"; s.onerror = () => { s.remove(); no(new Error("Nav: " + l)); };
    s.onload = () => { s.remove(); const b = window.DE_Z; window.DE_Z = null; new Response(new Blob([Uint8Array.from(atob(b), (c) => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream("gzip"))).json().then(ok, no); };
    document.head.append(s);
  });
  const pack = (l) => packs[l] || (packs[l] = (queue = queue.catch(() => {}).then(() => get(l))).catch((e) => { delete packs[l]; throw e; }));
  window.DeDati = {
    async has(p) { try { return clean(p) in (await pack(langOf(p))); } catch (e) { return false; } },
    async load(p) { const d = (await pack(langOf(p)))[clean(p)]; if (!d) throw new Error("Nav: " + p); Object.assign(window, d); },
    async entries(p, name) { const l = langOf(p), fresh = !packs[l], d = (await pack(l))[clean(p)]; const x = d && d[name]; if (fresh) setTimeout(() => { if (l !== window.AppLanguageContext?.getNativeLanguage()) delete packs[l]; }, 60000); return Array.isArray(x) ? x : []; }
  };
  let c = 1, o = 0;
  window.DE_AUDIO.f.forEach((n, i) => { const len = window.DE_AUDIO.g[i]; if (o + len > window.DE_AUDIO.max) { c++; o = 0; } IX.set(n, [c, o, len]); o += len; });
  window.AUDIO_CASE_MAP = {}; window.AUDIO_ALL_FILES = new Set(window.DE_AUDIO.f);
  const name = (src) => String(src).split("public/audio/").pop();
  const file = (n) => { const f = `audio/de-${String(n).padStart(3, "0")}.mp3`; return files[f] || (files[f] = fetch(f).then((r) => { if (!r.ok) throw new Error(f + " " + r.status); return r.arrayBuffer(); }).catch((e) => { delete files[f]; throw e; })); };
  window.DeAudio = {
    async prepare(src) { const n = name(src); if (!urls[n]) { const [k, s, len] = IX.get(n); urls[n] = URL.createObjectURL(new Blob([(await file(k)).slice(s, s + len)], { type: "audio/mpeg" })); } return urls[n]; },
    url: (src) => urls[name(src)] || "",
    warm(src) { if (src) this.prepare(src).catch(() => {}); }
  };
})();
