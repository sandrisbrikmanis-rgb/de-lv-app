// Spāņu kursa dati un skaņa lietotnes dzinējam (aizstāj languages/data-loader.js).
(function () {
  const VK = "es-kurss-v";
  let variant = "es"; try { if (localStorage.getItem(VK) === "mx") variant = "mx"; } catch (e) {}
  const js = (src) => new Promise((ok, no) => { const s = document.createElement("script"); s.src = src; s.onload = () => { s.remove(); ok(); }; s.onerror = () => no(new Error("Nav: " + src)); document.head.append(s); });
  const V = {}, G = {}, K = {}, KX = {}; let KE = null;
  const levels = ["A1", "A2", "B1", "B2", "C1", "C2"];

  // skaidrojošās kartītes: tas pats salikums kā kurss.js
  function studies(l) {
    const x = variant === "mx" ? KX[l] : null, by = {};
    KE.forEach((e, i) => {
      if (x && x.n.includes(i)) return;
      const t = K[l][i];
      const c = [e[0], e[1], e[2], t[0], e[3], t[1].slice(), e[4].map((a, j) => [a, t[2][j]]), e[5].map((a, j) => [a[0], t[3][j][0], a[1], t[3][j][1]]), t[4].slice(), t[5].slice(), e[2]];
      for (const [p, v] of Object.entries((x && x.c[i]) || {})) { const q = p.split("."); let o = c; while (q.length > 1) o = o[q.shift()]; o[q[0]] = v; }
      (by[c[0]] = by[c[0]] || []).push({ layout: "standardStudy", es: c[10], translation: c[3], explanation: c[5], examples: c[6].map((a) => ({ de: a[0], lv: a[1] })), comparison: c[7].map((a) => ({ word: a[0], meaning: a[1], example: a[2] + " – " + a[3] })), tip: c[8], important: c[9] });
    });
    return by;
  }

  async function loadNativeLanguageData(l) {
    const v = variant, need = [];
    if (!V[v]) need.push(js(`data/v-${v}.js`).then(() => { V[v] = window.ES_V; }));
    await Promise.all(need);
    if (!G[l]) { await js(`data/v-${l}.js`); G[l] = window.ES_G; }
    if (!KE) { await js("data/k-es.js"); KE = window.ES_KART_ES; }
    if (!K[l]) { await js(`data/k-${l}.js`); K[l] = window.ES_KART; }
    if (v === "mx" && !KX[l]) { await js(`data/k-${l}-mx.js`); KX[l] = window.ES_KART_MX; }
    await window.EsAudio.index(v);
    const st = studies(l), g = G[l];
    for (const q of levels) window[q + "_WORDS"] = [];
    V[v].w.forEach((r, i) => {
      const card = { id: r[0], de: r[2], lv: g.w[i], level: r[1] }, s = st[r[0]];
      if (r[3]) card.de_plural = r[3];
      if (s) card.study = s.length === 1 && s[0].es === r[2] ? s[0] : { ...s[0], translation: g.w[i], parts: s };
      window[r[1] + "_WORDS"].push(card);
    });
    window.SENTENCE_ENTRIES = V[v].s.map((r, i) => ({ id: "s" + r[0], de: r[1], lv: g.s[i], level: "Sätze" }));
    window.VERB_ENTRIES = V[v].v.map((r, i) => ({ es: r, lv: g[v === "mx" ? "vm" : "v"][i], infinitiv: { de: r[0] } }));
    return { nativeLanguage: l, errors: [], warnings: [] };
  }

  const key = (b, l) => `${b}:${l}:es`;
  window.AppDataLoader = { getTargetLanguage: () => "es", getSupportedDatasets: () => [], getLastLoadReport: () => null, init: async (l) => ({ nativeLanguage: l }), loadNativeLanguageData, getManifest: () => null, getProgressNamespace: (l) => l + ":es", getProgressStorageKey: key };

  window.EsVariant = {
    get: () => variant,
    async set(v) {
      if (v === variant) return;
      variant = v; try { localStorage.setItem(VK, v); } catch (e) {}
      await loadNativeLanguageData(window.AppLanguageContext.getNativeLanguage());
      window.rebuildFlashcardCollections();
      window.refreshAppLanguageUi();
    }
  };

  // Skaņa: teksts -> gabals no kopīga MP3 faila
  const IX = {}, files = {}, urls = {};
  // tā pati pārveide kā tools/audio_saraksts.py runa()
  const say = (s) => { const m = s.match(/^(el|un|los)\/(la|una|las) (.+)$/); return m ? `${m[1]} ${m[3]}, ${m[2]} ${m[3]}` : s.replace(/\s*\([^)]*\)/g, "").replace(/…/g, "").trim(); };
  const parts = (t) => String(t || "").split("•").map((x) => say(x.trim())).filter(Boolean);
  const file = (v, n) => { const f = `audio/${v}-${String(n).padStart(3, "0")}.mp3`; return files[f] || (files[f] = fetch(f).then((r) => { if (!r.ok) throw new Error(f + " " + r.status); return r.arrayBuffer(); }).catch((e) => { delete files[f]; throw e; })); };
  window.EsAudio = {
    async index(v) { if (!IX[v]) { await js(`audio/${v}.js`); IX[v] = new Map(Object.entries(window.ES_AUDIO)); } },
    src(text) { const p = parts(text), ix = IX[variant]; return p.length && ix && p.every((x) => ix.has(x)) ? `es-audio:${variant}:${p.join("•")}` : null; },
    async prepare(src) {
      if (urls[src]) return urls[src];
      const [, v, t] = src.match(/^es-audio:(\w+):(.*)$/s), out = [];
      for (const x of t.split("•")) { const [n, o, len] = IX[v].get(x); out.push((await file(v, n)).slice(o, o + len)); }
      return (urls[src] = URL.createObjectURL(new Blob(out, { type: "audio/mpeg" })));
    },
    url: (src) => urls[src] || "",
    warm(text) { const s = this.src(text); if (s) this.prepare(s).catch(() => {}); }
  };
})();
