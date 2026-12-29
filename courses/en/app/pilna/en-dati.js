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

  // Skaņas vēl nav (lietotājs 2026-12-29: vispirms viss pārējais). Kad būs, šeit liek to pašu kā courses/es/app/pilna/es-dati.js.
  window.EnAudio = { async index() {}, src: () => null, async prepare() { throw new Error("nav skaņas"); }, url: () => "", warm() {} };
})();
