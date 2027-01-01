// Angļu kursa dati un skaņa lietotnes dzinējam (aizstāj languages/data-loader.js).
(function () {
  const VK = "en-kurss-v";
  let variant = "gb"; try { if (localStorage.getItem(VK) === "us") variant = "us"; } catch (e) {}
  const V = {}, G = {}, KE = {}, K = {};
  const levels = ["A1", "A2", "B1", "B2", "C1", "C2"];
  const bare = (s) => String(s).replace(/^(an?|the) /, "");

  // skaidrojošās kartītes: vārda id -> kartītes (viena kartīte var piederēt vairākiem vārdiem)
  function studies(v, l) {
    const by = {};
    KE[v].forEach((e, i) => {
      const t = K[v + l][i];
      const s = { layout: "standardStudy", es: e[2], translation: t[0], explanation: t[1], examples: e[3].map((a, j) => ({ de: a, lv: t[2][j] })), comparison: e[4].map((a, j) => ({ word: a[0], meaning: t[3][j][0], example: a[1] + " – " + t[3][j][1] })), tip: t[4], important: t[5] };
      e[0].forEach((id) => (by[id] = by[id] || []).push(s));
    });
    return by;
  }

  async function loadNativeLanguageData(l) {
    const v = variant;
    if (!V[v]) { await window.enLoad("v-" + v); V[v] = window.EN_V; }
    if (!G[l]) { await window.enLoad("v-" + l); G[l] = window.EN_G; }
    if (!KE[v]) { await window.enLoad("k-" + v); KE[v] = window.EN_KE; }
    if (!K[v + l]) { await window.enLoad("k-" + l + (v === "us" ? "-us" : "")); K[v + l] = window.EN_K; }
    await window.EnAudio.index(v);
    const st = studies(v, l), g = G[l];
    for (const q of levels) window[q + "_WORDS"] = [];
    V[v].w.forEach((r, i) => {
      const card = { id: r[0], de: r[2], lv: g.w[i], level: r[1] }, s = st[r[0]];
      if (r[3]) card.de_plural = r[3];
      if (s) card.study = s.length === 1 && bare(s[0].es) === bare(r[2]) ? s[0] : { ...s[0], translation: g.w[i], parts: s };
      window[r[1] + "_WORDS"].push(card);
    });
    window.SENTENCE_ENTRIES = V[v].s.map((r, i) => ({ id: "s" + r[0], de: r[1], lv: g.s[i], level: "Sätze" }));
    window.VERB_ENTRIES = V[v].v.map((r, i) => ({ es: r, lv: g.v[i], infinitiv: { de: r[0] } }));
    return { nativeLanguage: l, errors: [], warnings: [] };
  }

  const key = (b, l) => `${b}:${l}:en`;
  window.AppDataLoader = { getTargetLanguage: () => "en", getSupportedDatasets: () => [], getLastLoadReport: () => null, init: async (l) => ({ nativeLanguage: l }), loadNativeLanguageData, getManifest: () => null, getProgressNamespace: (l) => l + ":en", getProgressStorageKey: key };

  window.EnVariant = {
    get: () => variant,
    async set(v) {
      if (v === variant) return;
      variant = v; try { localStorage.setItem(VK, v); } catch (e) {}
      await loadNativeLanguageData(window.AppLanguageContext.getNativeLanguage());
      window.rebuildFlashcardCollections();
      window.refreshAppLanguageUi();
    }
  };

  // Skaņa: teksts -> gabals no kopīga MP3 faila. tag = „v:<id>” (vārds) vai „d:<id>” (daudzskaitlis): vārdam ar divām izrunām pasaka, kuru ņemt („lead#2” = svins)
  const IX = {}, files = {}, urls = {};
  const say = (s) => s.replace(/\s*\([^)]*\)/g, "").replace(/…/g, "").replace(/\s+/g, " ").trim();   // tā pati pārveide kā tools/audio_saraksts.py runa()
  const parts = (t, tag, ix) => String(t || "").split("•").map((x) => say(x.trim())).filter(Boolean).map((x) => ix.o[tag] === x + "#2" ? x + "#2" : x);
  const file = (v, n) => { const f = `audio/${v}-${String(n).padStart(3, "0")}.mp3`; return files[f] || (files[f] = fetch(f).then((r) => { if (!r.ok) throw new Error(f + " " + r.status); return r.arrayBuffer(); }).catch((e) => { delete files[f]; throw e; })); };
  window.EnAudio = {
    async index(v) { if (!IX[v]) { await window.enLoad("ix-" + v); const A = window.EN_AUDIO; IX[v] = { m: new Map(A.t.map((x, i) => [x, A.g[i].split(" ").map(Number)])), o: A.o }; } },
    src(text, tag) { const ix = IX[variant]; if (!ix) return null; const p = parts(text, tag, ix); return p.length && p.every((x) => ix.m.has(x)) ? `en-audio:${variant}:${p.join("•")}` : null; },
    async prepare(src) {
      if (urls[src]) return urls[src];
      const [, v, t] = src.match(/^en-audio:(\w+):(.*)$/s), out = [];
      for (const x of t.split("•")) { const [n, o, len] = IX[v].m.get(x); out.push((await file(v, n)).slice(o, o + len)); }
      return (urls[src] = URL.createObjectURL(new Blob(out, { type: "audio/mpeg" })));
    },
    url: (src) => urls[src] || "",
    warm(text) { const s = this.src(text); if (s) this.prepare(s).catch(() => {}); }
  };
})();
