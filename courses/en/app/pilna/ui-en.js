
/* ===== Angļu kurss: funkcijas, kas atšķiras no vācu kursa (pārraksta iepriekšējās) ===== */
const EN_TENSES = ["Infinitive", "Present", "Present continuous", "Past simple", "Present perfect", "Future", "Past participle"];
function enTenses() { return EN_TENSES; }

// skaņa
function resolveAudioUrl(src) { return window.EnAudio.url(src) || src; }
function resolveSingularCardAudioSrc(card) { return card ? window.EnAudio.src(card.de, "v:" + card.id) : null; }
function a1SingularAudioFile(entry) { return entry ? entry.de : null; }
function a1PluralAudioFile(entry) { return (entry && entry.de_plural && { text: entry.de_plural, tag: "d:" + entry.id }) || null; }   // tag: axes = asis / cirvji
function a1AudioSrc(x) { return x ? window.EnAudio.src(x.text || x, x.tag) : null; }
function a1AudioForBareWord() { return null; }
function resolveAudioSrc() { return null; }
function comparisonWordAudioSrc(text) { return window.EnAudio.src(text); }
function germanAudioStem(text) { return String(text || "").trim(); }
function splitGermanAlternatives() { return null; }
function formatGermanArticleAlternative(text) { return String(text || "").trim(); }

// darbības vārdi: 7 formas
function verbForms(verb) {
  const f = verb.es, l = verb.lv;
  return { es: f, lv: l, infinitiv: f[0], infinitivLv: l[0], praesens: f[1], praesensLv: l[1], imperfektIndikativ: f[3], imperfektIndikativLv: l[3], imperfektKonjunktiv: f[4], imperfektKonjunktivLv: l[4], partizipVergangenheit: f[6], partizipVergangenheitLv: l[6] };
}
function verbId(verb) { return `verb:${verb.es[0]}`; }
function enVerbLabels() { return enTenses(); }
function enVerbStages(forms) { return enTenses().map((n, i) => ({ label: n, buttonLabel: n, value: forms.es[i], translation: forms.lv[i] })).filter((x) => x.value); }   // hear, know, must …: dažu formu nav
function spellingVerbOptions(verb) {
  const f = verb.es, l = verb.lv;
  const list = state.direction === "de-native"
    ? [0, 3, 6].map((i) => ({ front: f[i], prompt: t("spelling.writeNative"), expected: l[i] }))
    : [[0, "verb.writeInfinitive"], [3, "verb.writeImperfect"], [6, "verb.writePastParticiple"]].map(([i, k]) => ({ front: l[0], prompt: t(k), expected: f[i] }));
  return list.filter((item) => item.front && item.expected);
}
function verbRandomOptions(verb) {
  return [[0, "verb.guessInfinitive"], [3, "verb.guessImperfect"], [6, "verb.guessPastParticiple"]].map(([i, k]) => ({ show: verb.lv[0], prompt: t(k), reveal: verb.es[i] })).filter((item) => item.show && item.reveal);
}
// der jebkurš variants; „he went”: der arī tikai „went”
function enTypedAnswerIsCorrect(answer, expected) {
  const a = normalizeTypedAnswer(answer), he = (x) => x.replace(/^he /, "");
  return typedAnswerIsCorrect(answer, expected) || (Boolean(a) && /^he /.test(normalizeTypedAnswer(expected)) && spellingVariants(expected).map(he).includes(he(a)));
}

// skaidrojošā kartīte; ja vārdam ir vairākas kartītes, rāda visas pēc kārtas
function renderStudyCard(card, autoplayToken = cardAutoplayToken) {
  const ok = renderOneStudyCard(card, autoplayToken), parts = card.study && card.study.parts;
  if (ok && parts && state.revealed && elements.cardStudyExtra) {
    let html = "";
    for (const p of parts) { renderOneStudyCard({ ...card, study: { ...p, translation: card.lv } }, -1); html += `<h3 class="es-part" lang="en">${escapeHtml(p.es)}</h3>` + elements.cardStudyExtra.innerHTML; }
    elements.cardStudyExtra.innerHTML = html;
  }
  return ok;
}

// sadaļa Kurss
function openKurss() { window.EnKurss.open(window.AppLanguageContext.getNativeLanguage(), window.EnVariant.get()); setKurssOpenState(true); }
function closeKurss() { window.EnKurss.close(); setKurssOpenState(false); }

// izvēle Lielbritānija / ASV sākuma ekrānā
function enRenderVariantSwitch() {
  const v = window.EnVariant.get(), foto = document.querySelector("img.mh-eagle"), src = v === "us" ? "./assets/home-bald-eagle.webp" : "./assets/home-lion.webp";
  document.documentElement.dataset.enVariant = v;
  if (foto && foto.getAttribute("src") !== src) foto.setAttribute("src", src);
  const header = document.querySelector(".home-menu-header"); if (!header) return;
  let box = document.getElementById("enVariant");
  if (!box) { box = document.createElement("div"); box.id = "enVariant"; box.className = "es-var es-var-home"; box.setAttribute("role", "group"); header.append(box); box.addEventListener("click", (e) => { const b = e.target.closest("[data-v]"); if (b) window.EnVariant.set(b.dataset.v); }); }
  const names = window.EN_NAMES[window.AppLanguageContext.getNativeLanguage()];
  box.innerHTML = ["gb", "us"].map((v, i) => `<button type="button" data-v="${v}" aria-pressed="${window.EnVariant.get() === v}">${escapeHtml(names[i])}</button>`).join("");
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
