(() => {
  const $ = id => document.getElementById(id), body = $('body');
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const m = s => esc(s).replace(/\*(.+?)\*/g, '<b lang="es">$1</b>');
  const NC = ['red', 'green', 'purple', 'blue', 'orange'];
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

  const lt = i => (D.ui.lt && D.ui.lt[i + 1]) || D.lessons[i].title;
  const V = {
    menu: () => { const p = D.pages, u = D.ui, pg = (k, ic, c) => item('page/' + k, ic, c, p[k].title, p[k].subtitle);
      return [u.title, u.subtitle, `<div class="es-var" role="group">${u.variants.map((n, i) => `<button type="button" data-var="${['es', 'mx'][i]}" lang="${D.l}" aria-pressed="${D.v === ['es', 'mx'][i]}">${esc(n)}</button>`).join('')}</div><div class="kurss-list">${item('sounds', 'Aa', 'sound', u.pronunciation, p.pronunciation.title + ', ' + p.consonants.title)}${pg('articles', 'el<br>la', 'article')}${pg('pronouns', 'yo', 'pronoun')}${item('lessons', '📘', 'lessons', u.lessons, u.lessonsDesc)}${pg('verbs', 'yo', 'verb')}${pg('sentences', 'SVO', 'sentence')}${item('gram', '✎', 'lessons', u.grammar, D.gram.slice(0, 3).map(g => g.title).join(' · ') + ' …')}</div><div class="kurss-tip"><span class="kurss-tip-icon" aria-hidden="true">💡</span><span><strong>${esc(u.tipTitle)}</strong>${esc(u.tipBody)}</span></div>`]; },
    sounds: () => [D.ui.pronunciation, '', `<div class="kurss-sublesson-list">${item('page/pronunciation', 'Aa', 'sound', D.pages.pronunciation.title, D.pages.pronunciation.subtitle)}${item('page/consonants', 'ñ', 'sentence', D.pages.consonants.title, D.pages.consonants.subtitle)}</div>`],
    lessons: () => [D.ui.lessons, D.ui.lessonsDesc, `<div class="kurss-sublesson-list">${D.lessons.map((d, i) => item('lesson/' + i, '📘', 'lessons', lt(i), d.subtitle)).join('')}</div>`],
    gram: () => [D.ui.grammar, '', `<div class="kurss-sublesson-list">${D.gram.map((d, i) => item('g/' + i, i + 1, 'lessons', d.title, d.subtitle)).join('')}</div>`],
    page: k => [D.pages[k].title, D.pages[k].subtitle, lesson(D.pages[k])],
    lesson: i => [lt(+i), D.lessons[i].subtitle, lesson(D.lessons[i])],
    g: i => [D.gram[i].title, D.gram[i].subtitle, gram(D.gram[i])]
  };
  const parent = { sounds: ['menu'], lessons: ['menu'], gram: ['menu'], lesson: ['lessons'], g: ['gram'] };
  const up = () => view[0] === 'page' ? (/pronunciation|consonants/.test(view[1]) ? ['sounds'] : ['menu']) : parent[view[0]];
  const pos = {};

  function draw(e) {
    const d = decks[e.dataset.deck], c = d.cards[d.i];
    e.innerHTML = `<span class="lesson1-training-progress">${d.i + 1} / ${d.cards.length}${c.t ? ' · ' + m(c.t) : ''}</span><span class="lesson1-training-text"${c.es ? ' lang="es"' : ''}>${m(c.q)}</span>` + (d.s ? '<span class="lesson1-training-divider"></span>' + c.a.slice(0, d.s).map(a => `<span class="lesson1-training-answer" lang="es">${m(a)}${c.also ? `<small>${m(c.also.join(' / '))}</small>` : ''}</span>`).join('') : '');
  }
  function show(back) {
    decks = [];
    const [t, s, h] = V[view[0]](view[1]);
    document.documentElement.lang = D.l === 'gr' ? 'el' : D.l;
    $('title').innerHTML = m(t); $('sub').innerHTML = m(s); $('back').textContent = D.ui.back; $('back').hidden = view[0] === 'menu'; $('lang').hidden = view[0] !== 'menu';
    body.innerHTML = h; body.querySelectorAll('[data-deck]').forEach(draw);
    body.scrollTop = back ? pos[view.join('/')] || 0 : 0;
  }
  const go = v => { pos[view.join('/')] = body.scrollTop; view = v; show(); };
  let vr = 'es'; try { if (localStorage.getItem('es-kurss-v') === 'mx') vr = 'mx'; } catch (e) {}
  function load(l) {
    const s = document.createElement('script'); s.src = 'data/' + l + (vr === 'mx' ? '-mx' : '') + '.js';
    s.onload = () => { D = window.ES_KURSS; s.remove(); show(); try { localStorage.setItem('es-kurss-l', l); localStorage.setItem('es-kurss-v', vr); } catch (e) {} };
    document.head.append(s);
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-go]'); if (b) return go(b.dataset.go.split('/'));
    const c = e.target.closest('[data-deck]'); if (c) { const d = decks[c.dataset.deck]; if (d.s < d.cards[d.i].a.length) d.s++; else { d.s = 0; d.i = (d.i + 1) % d.cards.length; } return draw(c); }
    const w = e.target.closest('[data-var]'); if (w) { vr = w.dataset.var; return load(D.l); }
    if (e.target.closest('#back')) { view = up(); show(true); }
  });
  const sel = $('lang'); let l = 'lv'; try { l = localStorage.getItem('es-kurss-l') || 'lv'; } catch (e) {}
  sel.innerHTML = window.LANGS.map(([c, n]) => `<option value="${c}">${esc(n)}</option>`).join('');
  if (!window.LANGS.some(x => x[0] === l)) l = 'lv';
  sel.value = l; sel.onchange = () => load(sel.value); load(l);
})();
