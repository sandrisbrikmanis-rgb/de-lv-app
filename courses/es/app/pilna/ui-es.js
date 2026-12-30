
/* ===== Spāņu kurss: funkcijas, kas atšķiras no vācu kursa (pārraksta iepriekšējās) ===== */
const ES_TENSES = { es: ["Infinitivo", "Presente", "Indefinido", "Imperfecto", "Futuro", "Subjuntivo", "Participio"], mx: ["Infinitivo", "Presente", "Pretérito", "Copretérito", "Futuro", "Subjuntivo", "Participio"] };
function esTenses() { return ES_TENSES[window.EsVariant.get()]; }
function esPrompt(key) { return t(key).replace("Indefinido", esTenses()[2]); }

// skaņa
function resolveAudioUrl(src) { return window.EsAudio.url(src) || src; }
function resolveSingularCardAudioSrc(card) { return card ? window.EsAudio.src(card.de) : null; }
function a1SingularAudioFile(entry) { return entry ? entry.de : null; }
function a1PluralAudioFile(entry) { return (entry && entry.de_plural) || null; }
function a1AudioSrc(text) { return text ? window.EsAudio.src(text) : null; }
function a1AudioForBareWord() { return null; }
function resolveAudioSrc() { return null; }
function comparisonWordAudioSrc(text) { return window.EsAudio.src(text); }
function germanAudioStem(text) { return String(text || "").trim(); }
function splitGermanAlternatives() { return null; }
function formatGermanArticleAlternative(text) { return String(text || "").trim(); }

// darbības vārdi: 7 formas
function verbForms(verb) {
  const f = verb.es, l = verb.lv;
  return { es: f, lv: l, infinitiv: f[0], infinitivLv: l[0], praesens: f[1], praesensLv: l[1], imperfektIndikativ: f[2], imperfektIndikativLv: l[2], imperfektKonjunktiv: f[5], imperfektKonjunktivLv: l[5], partizipVergangenheit: f[6], partizipVergangenheitLv: l[6] };
}
function verbId(verb) { return `verb:${verb.es[0]}`; }
function esVerbLabels() { return esTenses(); }
function esVerbStages(forms) { return esTenses().map((n, i) => ({ label: n, buttonLabel: n, value: forms.es[i], translation: forms.lv[i] })); }
function spellingVerbOptions(verb) {
  const f = verb.es, l = verb.lv;
  const list = state.direction === "de-native"
    ? [0, 2, 6].map((i) => ({ front: f[i], prompt: t("spelling.writeNative"), expected: l[i] }))
    : [[0, "verb.writeInfinitive"], [2, "verb.writeImperfect"], [6, "verb.writePastParticiple"]].map(([i, k]) => ({ front: l[0], prompt: esPrompt(k), expected: f[i] }));
  return list.filter((item) => item.front && item.expected);
}
function verbRandomOptions(verb) {
  return [[0, "verb.guessInfinitive"], [2, "verb.guessImperfect"], [6, "verb.guessPastParticiple"]].map(([i, k]) => ({ show: verb.lv[0], prompt: esPrompt(k), reveal: verb.es[i] })).filter((item) => item.show && item.reveal);
}
// ja ierakstā ir vairāki varianti (a • b), der arī viens no tiem
function typedAnswerIsCorrect(answer, expected) {
  const a = normalizeTypedAnswer(answer), e = normalizeTypedAnswer(expected);
  return Boolean(a) && (a === e || e.split("•").map((x) => x.trim()).includes(a));
}

// skaidrojošā kartīte; ja vārdam ir vairākas kartītes, rāda visas pēc kārtas
function renderStudyCard(card, autoplayToken = cardAutoplayToken) {
  const ok = renderOneStudyCard(card, autoplayToken), parts = card.study && card.study.parts;
  if (ok && parts && state.revealed && elements.cardStudyExtra) {
    let html = "";
    for (const p of parts) { renderOneStudyCard({ ...card, study: { ...p, translation: card.lv } }, -1); html += `<h3 class="es-part" lang="es">${escapeHtml(p.es)}</h3>` + elements.cardStudyExtra.innerHTML; }
    elements.cardStudyExtra.innerHTML = html;
  }
  return ok;
}

// sadaļa Kurss
function openKurss() { window.EsKurss.open(window.AppLanguageContext.getNativeLanguage(), window.EsVariant.get()); setKurssOpenState(true); }
function closeKurss() { window.EsKurss.close(); setKurssOpenState(false); }

// izvēle Spānija / Meksika sākuma ekrānā
function esRenderVariantSwitch() {
  const v = window.EsVariant.get(), foto = document.querySelector("img.mh-eagle"), src = v === "mx" ? "./assets/home-eagle.webp" : "./assets/home-toro.webp";
  document.documentElement.dataset.esVariant = v;
  if (foto && foto.getAttribute("src") !== src) foto.setAttribute("src", src);
  const header = document.querySelector(".home-menu-header"); if (!header) return;
  let box = document.getElementById("esVariant");
  if (!box) { box = document.createElement("div"); box.id = "esVariant"; box.className = "es-var es-var-home"; box.setAttribute("role", "group"); header.append(box); box.addEventListener("click", (e) => { const b = e.target.closest("[data-v]"); if (b) window.EsVariant.set(b.dataset.v); }); }
  const names = window.ES_NAMES[window.AppLanguageContext.getNativeLanguage()];
  box.innerHTML = ["es", "mx"].map((v, i) => `<button type="button" data-v="${v}" aria-pressed="${window.EsVariant.get() === v}">${escapeHtml(names[i])}</button>`).join("");
}
/* dzīvnieka foto turpinās virs pogām: katrai pogai ieraksta, kur fonā atrodas attēls */
function fonsUzPogam() {
  const f = document.querySelector("img.mh-eagle"); if (!f) return;
  const r = f.getBoundingClientRect(); if (!r.width || !r.height) return;
  document.querySelectorAll("#homeMenuScreen .menu-button-container button").forEach((b) => {
    const k = b.getBoundingClientRect(), s = b.style;
    s.setProperty("--fx", (r.left - k.left - b.clientLeft) + "px"); s.setProperty("--fy", (r.top - k.top - b.clientTop) + "px");
    s.setProperty("--fw", r.width + "px"); s.setProperty("--fh", r.height + "px");
  });
  document.documentElement.dataset.fons = "1";
}
(function () {
  let gaida = 0; const velak = () => { if (!gaida) gaida = requestAnimationFrame(() => { gaida = 0; fonsUzPogam(); }); };
  const sakt = () => {
    const f = document.querySelector("img.mh-eagle"), m = document.getElementById("mainMenuButtons"); if (!f || !m) return;
    f.addEventListener("load", velak); window.addEventListener("resize", velak); window.addEventListener("scroll", velak, { passive: true, capture: true });
    if (window.ResizeObserver) { const o = new ResizeObserver(velak); o.observe(f); o.observe(m); }
    new MutationObserver(velak).observe(m, { childList: true }); velak();
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", sakt); else sakt();
})();
