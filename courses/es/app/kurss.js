(() => {
  const $ = id => document.getElementById(id), body = $('body');
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const m = s => esc(s).replace(/\*(.+?)\*/g, '<b lang="es">$1</b>');
  const NC = ['red', 'green', 'purple', 'blue', 'orange'];
  const APP = !!window.ES_APP; // pilnajā darba versijā (app/pilna) kurss ir lietotnes sadaļa
  let D, decks = [], view = ['menu'];

  const item = (go, icon, cls, title, desc, es) => `<button class="kurss-item" type="button" data-go="${go}"><span class="kurss-icon ${cls}">${icon}</span><span><strong class="kurss-item-title">${m(title)}</strong><span class="kurss-item-desc"${es ? ' lang="es"' : ''}>${m(desc)}</span></span><span class="kurss-arrow">›</span></button>`;
  const acc = (i, title, html) => `<details class="lesson1-accordion"${i ? '' : ' open'}><summary><span class="lesson1-number lesson1-number-${NC[i % 5]}">${i + 1}.</span><span>${m(title)}</span></summary><div class="lesson1-content">${html}</div></details>`;
  const deck = (cards, hint) => { decks.push({ cards, i: 0, s: 0 }); return `<div class="lesson1-training-wrap"><button class="lesson1-training-flashcard" type="button" data-deck="${decks.length - 1}"></button><p class="lesson1-training-hint">${esc(hint)}</p></div>`; };
  const row = i => `<div class="kurss-example">${[i.rule && m(i.rule) + ' →', i.es && `<b lang="es">${m(i.es)}</b>` + (i.ipa ? ` (${esc(i.ipa)})` : ''), i.es && i.lv ? '— ' + m(i.lv) : m(i.lv || '')].filter(Boolean).join(' ')}</div>`;

  // vingrinājuma solis pa solim: „a → b → c” vai „vārds: a / b / c”
  const steps = i => {
    if (i.type === 'fill') return { q: i.es, a: [i.answer], es: 1 };
    const p = i.es.split(' → ');
    if (p.length > 1) return { t: i.lv, q: p[0], a: p.slice(1), es: 1 };
    const k = i.es.indexOf(': ');
    return k > 0 ? { t: i.lv, q: i.es.slice(0, k), a: i.es.slice(k + 2).split(' / '), es: 1 } : { q: i.lv, a: [i.es] };
  };
  const group = (s, g) => {
    const tr = g.items.filter(i => i.type === 'translate');
    let h = g.title ? `<h5 class="es-h">${m(g.title)}</h5>` : '';
    if (tr.length) h += deck(tr.map(i => ({ q: i.lv, a: [i.es], also: i.also })), D.ui.tapReveal);
    else if (s.key === 'vingrinajums') h += deck(g.items.filter(i => i.es).map(steps), D.ui.tapContinue);
    else h += `<div class="lesson1-card-grid">${g.items.map(row).join('')}</div>`;
    return h;
  };
  const lesson = d => `<div class="kurss-lesson course-lesson"><p class="kurss-lesson-intro">${m(d.intro)}</p>${d.sections.map((s, i) => acc(i, s.title, (s.intro ? `<p class="gr-t">${m(s.intro)}</p>` : '') + s.groups.map(g => group(s, g)).join(''))).join('')}</div>`;

  const block = b => {
    if (b.t === 'text') return `<p class="gr-t">${m(b.s)}</p>`;
    if (b.t === 'forms') return `<div class="gr-w"><table><tr>${b.head.map(x => `<th>${m(x)}</th>`).join('')}</tr>${b.rows.map(r => `<tr>${r.map(c => `<td lang="es">${m(c)}</td>`).join('')}</tr>`).join('')}</table></div>`;
    if (b.t === 'cards') return deck(b.rows.map(r => ({ q: r[0], a: [r[1]] })), D.ui.tapReveal);
    const sep = b.t === 'ex' ? '<br>' : ' — ';
    return `<div class="lesson1-card-grid">${b.rows.map(r => `<div class="kurss-example"><b lang="es">${m(r[0])}</b>${sep}${m(r[1])}${r[2] ? `<span class="es-n">${m(r[2])}</span>` : ''}</div>`).join('')}</div>`;
  };
  const gram = d => `<div class="kurss-lesson course-lesson"><p class="gr-pec">${m(d.pec)}</p><p class="kurss-lesson-intro">${m(d.intro)}</p>${d.sections.map((s, i) => acc(i, s.title, s.b.map(block).join(''))).join('')}</div>`;

  // skaidrojošās kartītes: K = [id, līmenis, es, formas, piemēri es, salīdzinājums es, tulkojums, skaidrojums, piemēri, salīdzinājums, padoms, svarīgi]
  let K = null, KL = '', find = '';
  const LV = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'], base = {};
  const js = f => new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'data/' + f + '.js'; s.onload = () => { s.remove(); ok(); }; s.onerror = no; document.head.append(s); });
  async function cards() {
    const l = D.l, id = l + D.v; if (KL === id) return;
    if (!window.ES_KART_ES) await js('k-es');
    if (!base[l]) { await js('k-' + l); base[l] = window.ES_KART; }
    let x = null; if (D.v === 'mx') { await js('k-' + l + '-mx'); x = window.ES_KART_MX; }
    K = window.ES_KART_ES.map((e, i) => {
      if (x && x.n.includes(i)) return null;
      const t = base[l][i];
      const c = [e[0], e[1], e[2], t[0], e[3], t[1].slice(), e[4].map((a, j) => [a, t[2][j]]), e[5].map((a, j) => [a[0], t[3][j][0], a[1], t[3][j][1]]), t[4].slice(), t[5].slice(), e[2]];
      for (const [p, v] of Object.entries((x && x.c[i]) || {})) { const q = p.split('.'); let o = c; while (q.length > 1) o = o[q.shift()]; o[q[0]] = v; }
      return c;
    });
    KL = id;
  }
  const col = s => esc(s).replace(/\*([^*]+)\*/g, '<span class="study-accent-blue" lang="es">$1</span>').replace(/_([^_]+)_/g, '<span class="study-accent-purple">$1</span>');
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const kList = q => {
    const n = norm(find.trim()), h = K.map((c, i) => [c, i]).filter(([c]) => c && (n ? norm(c[10] + ' ' + c[3]).includes(n) : c[1] === q));
    return h.length ? h.slice(0, n ? 100 : 2000).map(([c, i]) => `<button class="es-k" type="button" data-go="k/${i}"><b lang="es">${esc(c[10])}</b><span>${esc(c[3])}</span></button>`).join('') : `<p class="gr-t">${esc(D.ui.kart[2])}</p>`;
  };
  const next = (i, d) => { const c = K[i]; for (let j = i + d; j >= 0 && j < K.length; j += d) if (K[j]) return K[j][1] === c[1] ? j : -1; return -1; };
  const kNav = i => { const a = next(i, -1), b = next(i, 1), f = (j, s) => j < 0 ? '<span></span>' : `<button type="button" data-go="k/${j}" lang="es">${s < 0 ? '‹ ' : ''}${esc(K[j][10])}${s > 0 ? ' ›' : ''}</button>`; return `<nav class="es-knav">${f(a, -1)}${f(b, 1)}</nav>`; };
  const card = i => {
    const c = K[i], S = D.ui.study, k = c[5][0].search(/:|：/), sec = (cl, ic, t, h) => `<section class="${cl}"><h3>${ic} ${esc(t)}</h3>${h}</section>`, ps = a => a.map(x => `<p>${col(x)}</p>`).join('');
    return `<article class="card has-study-card es-card"><div class="word" lang="es">${esc(c[10])}</div><div class="es-tr">${esc(c[3])}</div>
<div class="card-study-extra"><section class="study-main-idea"><h3>${esc(S.mainIdea)}</h3><p>${col(c[5][0].slice(k + 1).trim())}</p></section>
${sec('study-explanation', 'ℹ️', S.explanation, ps(c[5].slice(1)))}
${sec('study-section study-examples', '⏳', S.examples, `<div class="study-standard-table study-examples-table">${c[6].map(e => `<div lang="es">${col(e[0])}</div><span>=</span><span>${col(e[1])}</span>`).join('')}</div>`)}
${sec('study-section study-comparison', '⚖️', S.comparison, `<div class="study-standard-table study-comparison-table">${S.th.map(t => `<div class="study-table-header">${esc(t)}</div>`).join('')}${c[7].map(e => `<strong lang="es"><span class="study-accent-green">${esc(e[0])}</span></strong><span class="study-accent-purple">${esc(e[1])}</span><span><span lang="es">${esc(e[2])}</span> – ${esc(e[3])}</span>`).join('')}</div>`)}
${sec('study-section study-tip', '💡', S.tip, `<div class="study-tip-panel">${ps(c[8])}</div>`)}
${sec('study-section study-important', '❗', S.important, ps(c[9]))}</div></article>${kNav(i)}`;
  };

  const lt = i => (D.ui.lt && D.ui.lt[i + 1]) || D.lessons[i].title;
  const V = {
    menu: () => { const p = D.pages, u = D.ui, pg = (k, ic, c) => item('page/' + k, ic, c, p[k].title, p[k].subtitle);
      return [u.title, u.subtitle, `<div class="es-var" role="group">${u.variants.map((n, i) => `<button type="button" data-var="${['es', 'mx'][i]}" lang="${D.l}" aria-pressed="${D.v === ['es', 'mx'][i]}">${esc(n)}</button>`).join('')}</div><div class="kurss-list">${item('sounds', 'Aa', 'sound', u.pronunciation, p.pronunciation.title + ', ' + p.consonants.title)}${pg('articles', 'el<br>la', 'article')}${pg('pronouns', 'yo', 'pronoun')}${item('lessons', '📘', 'lessons', u.lessons, u.lessonsDesc)}${pg('verbs', 'yo', 'verb')}${pg('sentences', 'SVO', 'sentence')}${item('gram', '✎', 'lessons', u.grammar, D.gram.slice(0, 3).map(g => g.title).join(' · ') + ' …')}${item('kart', '2×', 'sentence', u.kart[0], LV.join(' · '))}</div><div class="kurss-tip"><span class="kurss-tip-icon" aria-hidden="true">💡</span><span><strong>${esc(u.tipTitle)}</strong>${esc(u.tipBody)}</span></div>`]; },
    sounds: () => [D.ui.pronunciation, '', `<div class="kurss-sublesson-list">${item('page/pronunciation', 'Aa', 'sound', D.pages.pronunciation.title, D.pages.pronunciation.subtitle)}${item('page/consonants', 'ñ', 'sentence', D.pages.consonants.title, D.pages.consonants.subtitle)}</div>`],
    lessons: () => [D.ui.lessons, D.ui.lessonsDesc, `<div class="kurss-sublesson-list">${D.lessons.map((d, i) => item('lesson/' + i, '📘', 'lessons', lt(i), d.subtitle)).join('')}</div>`],
    gram: () => [D.ui.grammar, '', `<div class="kurss-sublesson-list">${D.gram.map((d, i) => item('g/' + i, i + 1, 'lessons', d.title, d.subtitle)).join('')}</div>`],
    kart: () => [D.ui.kart[0], '', `<input id="kfind" class="es-find" type="search" autocomplete="off" aria-label="${esc(D.ui.kart[1])}" placeholder="${esc(D.ui.kart[1])}" value="${esc(find)}"><div id="klist">${kMenu()}</div>`],
    kl: q => [D.ui.kart[0], q, `<div class="es-klist">${kList(q)}</div>`],
    k: i => [K[i][10], K[i][1], card(+i)],
    page: k => [D.pages[k].title, D.pages[k].subtitle, lesson(D.pages[k])],
    lesson: i => [lt(+i), D.lessons[i].subtitle, lesson(D.lessons[i])],
    g: i => [D.gram[i].title, D.gram[i].subtitle, gram(D.gram[i])]
  };
  const kMenu = () => find.trim() ? `<div class="es-klist">${kList()}</div>` : `<div class="kurss-sublesson-list">${LV.map(q => item('kl/' + q, q, 'lessons', q + ' · ' + K.filter(c => c && c[1] === q).length, '')).join('')}</div>`;
  const parent = { kart: ['menu'], kl: ['kart'], sounds: ['menu'], lessons: ['menu'], gram: ['menu'], lesson: ['lessons'], g: ['gram'] };
  const up = () => view[0] === 'k' ? (find.trim() ? ['kart'] : ['kl', K[view[1]][1]]) : view[0] === 'page' ? (/pronunciation|consonants/.test(view[1]) ? ['sounds'] : ['menu']) : parent[view[0]];
  const pos = {};

  function draw(e) {
    const d = decks[e.dataset.deck], c = d.cards[d.i];
    e.innerHTML = `<span class="lesson1-training-progress">${d.i + 1} / ${d.cards.length}${c.t ? ' · ' + m(c.t) : ''}</span><span class="lesson1-training-text"${c.es ? ' lang="es"' : ''}>${m(c.q)}</span>` + (d.s ? '<span class="lesson1-training-divider"></span>' + c.a.slice(0, d.s).map(a => `<span class="lesson1-training-answer" lang="es">${m(a)}${c.also ? `<small>${m(c.also.join(' / '))}</small>` : ''}</span>`).join('') : '');
  }
  function show(back) {
    decks = [];
    const [t, s, h] = V[view[0]](view[1]);
    if (!APP) document.documentElement.lang = D.l === 'gr' ? 'el' : D.l;
    $('title').innerHTML = m(t); $('sub').innerHTML = m(s); $('back').textContent = APP && view[0] === 'menu' ? '✕' : D.ui.back; $('back').hidden = view[0] === 'menu' && !APP; $('lang').hidden = view[0] !== 'menu' || APP;
    body.innerHTML = h; body.querySelectorAll('[data-deck]').forEach(draw);
    body.scrollTop = back ? pos[view.join('/')] || 0 : 0;
  }
  const isK = v => /^(kart|kl|k)$/.test(v[0]);
  const go = async v => { pos[view.join('/')] = body.scrollTop; if (isK(v)) await cards(); if (v[0] === 'kart') find = ''; view = v; show(); };
  let vr = 'es'; try { if (localStorage.getItem('es-kurss-v') === 'mx') vr = 'mx'; } catch (e) {}
  function load(l) {
    const s = document.createElement('script'); s.src = 'data/' + l + (vr === 'mx' ? '-mx' : '') + '.js';
    s.onload = () => { D = window.ES_KURSS; s.remove(); show(); try { localStorage.setItem('es-kurss-l', l); localStorage.setItem('es-kurss-v', vr); } catch (e) {} };
    document.head.append(s);
  }
  document.addEventListener('input', e => { if (e.target.id === 'kfind') { find = e.target.value; $('klist').innerHTML = kMenu(); } });
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-go]'); if (b) return go(b.dataset.go.split('/'));
    const c = e.target.closest('[data-deck]'); if (c) { const d = decks[c.dataset.deck]; if (d.s < d.cards[d.i].a.length) d.s++; else { d.s = 0; d.i = (d.i + 1) % d.cards.length; } return draw(c); }
    const w = e.target.closest('[data-var]'); if (w) { vr = w.dataset.var; if (APP) window.EsVariant.set(vr); return load(D.l); }
    if (e.target.closest('#back')) { if (view[0] === 'menu') return window.closeKurss(); view = up(); show(true); }
  });
  const sel = $('lang'); let l = 'lv'; try { l = localStorage.getItem('es-kurss-l') || 'lv'; } catch (e) {}
  sel.innerHTML = window.LANGS.map(([c, n]) => `<option value="${c}">${esc(n)}</option>`).join('');
  if (!window.LANGS.some(x => x[0] === l)) l = 'lv';
  sel.value = l; sel.onchange = () => load(sel.value);
  if (!APP) load(l);
  else window.EsKurss = { open(l, v) { vr = v; view = ['menu']; if (D) show(); load(l); $('esKurss').hidden = false; }, close() { $('esKurss').hidden = true; } };
})();
