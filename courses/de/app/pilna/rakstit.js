// Rakstīšanas režīms darba versijai (lietotājs 2026-12-31 14:12): ja vārdam ir vairākas nozīmes, pietiek ierakstīt vienu; pēc jebkuras atbildes parāda visas.
// Tas pats fails vācu, spāņu un angļu kursā. Lietotnes ui.js nemaina: būve aizstāj šīs vietas kopijā.
module.exports = (ui, sub) => {
  ui = sub(ui, 'state.spellingChecked && !state.spellingCorrect && task', 'state.spellingChecked && task', 2);   // kartītē „Atbilde: …” arī pēc pareizas atbildes
  ui = sub(ui, '${escapeHtml(t("spelling.correct"))}</div>`;', '${escapeHtml(t("spelling.correct"))}</div>` + (task ? `<div class="spelling-expected-answer">${escapeHtml(normalizeTypedAnswer(task.expected))}</div>` : "");');
  ui = sub(ui, 'spellingDiffHtml(state.spellingAnswer, task.expected)', 'spellingDiffHtml(state.spellingAnswer, nearestSpellingVariant(state.spellingAnswer, task.expected))');
  ui = sub(ui, '    nextCard();\n  }, 3000);', '    nextCard();\n  }, Math.min(6000, 3000 + 1000 * (spellingParts(task?.expected).length - 1)));');   // vairāk variantu — ilgāk rāda
  ui = sub(ui, /function typedAnswerIsCorrect\(answer, expected\) \{[\s\S]*?\n\}/g, `// varianti: „a • b”, „a / b”, „a; b”; iekavās esošais nav atsevišķs variants
function spellingParts(expected) {
  return normalizeTypedAnswer(expected).split(/\\s*•\\s*|\\s+\\/\\s+|\\s*;\\s+/).reduce((o, x) => {
    const last = o[o.length - 1];
    if (last !== undefined && last.split("(").length > last.split(")").length) o[o.length - 1] = last + " / " + x; else o.push(x);
    return o;
  }, []).filter(Boolean);
}
function spellingVariants(expected) {
  const parts = spellingParts(expected), out = new Set(parts), first = (parts[0] || "").split(" ");
  // „viņš a / b”, „der a / b”: der arī „viņš b”, „der b”
  if (first.length > 1 && (state.verbMode || /^(der|die|das)$/.test(first[0]))) parts.slice(1).forEach((x) => { if (x.split(" ").length < first.length) out.add(first[0] + " " + x); });
  // piezīmi iekavās var nerakstīt
  [...out].forEach((x) => { const y = x.replace(/\\s*\\([^)]*\\)\\s*/g, " ").trim(); if (y) out.add(y); });
  return [...out];
}
function nearestSpellingVariant(answer, expected) {
  const a = normalizeTypedAnswer(answer), parts = spellingParts(expected);
  if (!a || parts.length < 2 || /[•;]|\\s\\/\\s/.test(a)) return a ? expected : parts[0] || expected;
  const dist = (b) => { let p = Array.from({ length: b.length + 1 }, (_, j) => j); for (let i = 1; i <= a.length; i++) { const c = [i]; for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c; } return p[b.length]; };
  return spellingVariants(expected).map((x) => [dist(x), x]).sort((x, y) => x[0] - y[0])[0][1];
}
function typedAnswerIsCorrect(answer, expected) {
  const a = normalizeTypedAnswer(answer), ok = spellingVariants(expected);
  return Boolean(a) && (a === normalizeTypedAnswer(expected) || ok.includes(a) || a.split(/\\s*[•;,]\\s*|\\s+\\/\\s+/).every((x) => ok.includes(x)));
}`);
  return ui;
};
