"""Pārlūka pārbaude lietotnei (Playwright, bez servera: pieprasījumi tiek apkalpoti no diska).

Lietošana: python3 e2e_app.py <repo_mape> <izvades_mape> [jaunie_vardi.json]
"""
import asyncio
import json
import mimetypes
import os
import random
import sys
from urllib.parse import unquote, urlparse

from playwright.async_api import async_playwright

ROOT = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
NEW = json.load(open(sys.argv[3], encoding="utf8")) if len(sys.argv) > 3 else None
os.makedirs(OUT, exist_ok=True)
BASE = "http://app.test/"
LANG_NAMES = {"lv": "Latviešu", "en": "British English", "ru": "Русский", "is": "Íslenska",
              "sr": "Srpski", "gr": "Ελληνικά", "tr": "Türkçe", "uk": "Українська"}
NO_CARDS = {"Šajā sesijā nav kartīšu.", "В этой сессии нет карточек.", "Engin spjöld eru í þessari lotu."}
report = {"errors": [], "missing_files": [], "checks": []}


def ok(name, cond, detail=""):
    report["checks"].append({"name": name, "ok": bool(cond), "detail": detail})


async def route_handler(route):
    url = urlparse(route.request.url)
    if url.hostname != "app.test":
        await route.abort()
        return
    rel = unquote(url.path.lstrip("/")) or "index.html"
    path = os.path.join(ROOT, rel)
    if os.path.isfile(path):
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if path.endswith(".js"):
            ctype = "application/javascript"
        await route.fulfill(status=200, body=open(path, "rb").read(), headers={"Content-Type": ctype})
    else:
        report["missing_files"].append(rel)
        await route.fulfill(status=404, body=b"")


async def new_page(browser, lang):
    ctx = await browser.new_context(viewport={"width": 400, "height": 860})
    await ctx.route("**/*", route_handler)
    pg = await ctx.new_page()
    pg.on("pageerror", lambda e: report["errors"].append(f"[{lang}] pageerror: {e}"))
    pg.on("console", lambda m: report["errors"].append(f"[{lang}] console.{m.type}: {m.text}") if m.type == "error" else None)
    await pg.goto(BASE + "index.html")
    await pg.wait_for_timeout(2500)
    await pg.get_by_text(LANG_NAMES[lang], exact=True).first.click()
    await pg.wait_for_timeout(3000)
    return ctx, pg


JS_CHECK_WORD = """
async ({de, level}) => {
  const group = level.toUpperCase();
  const cards = cardsForSessionKey(group) || [];
  const card = cards.find((c) => c.de === de);
  if (!card) return {found: false, count: cards.length};
  const res = {found: true, count: cards.length, lv: card.lv, art: card.de_article || "", pl: card.de_plural || ""};
  const prevDir = state.direction, prevRev = state.revealed;
  state.direction = "de-native"; state.revealed = true;
  renderWordCardContent(card, -1);
  res.front = elements.word.textContent;
  res.back = elements.translation.textContent;
  state.direction = "native-de"; state.revealed = true;
  renderWordCardContent(card, -1);
  res.front2 = elements.word.textContent;
  res.back2 = elements.translation.textContent;
  state.direction = prevDir; state.revealed = prevRev;
  const src = resolveFlashcardSingularAudioSrc(card, null);
  res.audio = src || "";
  res.plAudio = card.de_plural ? (a1AudioSrc(a1PluralAudioFile(card)) || "") : "";
  for (const k of ["audio", "plAudio"]) {
    if (res[k]) { const r = await fetch(res[k]); res[k + "Status"] = r.status; res[k + "Bytes"] = (await r.arrayBuffer()).byteLength; }
  }
  try {
    const task = currentSpellingTask(card);
    res.spellExpected = task ? task.expected : null;
    res.spellOk = task ? typedAnswerIsCorrect(Array.isArray(task.expected) ? task.expected[0] : task.expected, task.expected) : null;
  } catch (e) { res.spellErr = String(e); }
  return res;
}
"""


async def check_new_words(browser, lang, sample):
    ctx, pg = await new_page(browser, lang)
    rows = []
    for w in sample:
        r = await pg.evaluate(JS_CHECK_WORD, {"de": w["de"], "level": w["level"]})
        r.update({"de": w["de"], "level": w["level"], "lang": lang})
        rows.append(r)
        good = (r.get("found") and r.get("lv") and r["lv"].strip()
                and w["de"] in (r.get("front") or "") and r.get("back")
                and r.get("audioStatus") == 200 and r.get("audioBytes", 0) > 1000
                and (not r.get("pl") or (r.get("plAudioStatus") == 200))
                and r.get("spellOk") is True)
        ok(f"[{lang}] {w['level']} {w['de']}", good, json.dumps(r, ensure_ascii=False)[:400])
    # vizuāla kartīte: pirmais vārds katrā līmenī
    for lv in ["A1", "A2", "B1", "B2"]:
        w = next((x for x in sample if x["level"] == lv and x.get("de_plural")), None) or next(x for x in sample if x["level"] == lv)
        await pg.get_by_text(lv, exact=True).first.click()
        await pg.wait_for_timeout(1500)
        await pg.evaluate("""({de, level}) => { const c = cardsForSessionKey(level).find((x) => x.de === de);
            state.direction = "de-native"; state.revealed = true; renderWordCardContent(c, -1); }""", {"de": w["de"], "level": lv})
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=f"{OUT}/jauns_{lang}_{lv}.png")
        await pg.evaluate("document.querySelector('.back-btn, #backBtn, [aria-label*=Atgriez]')?.click()")
        await pg.goto(BASE + "index.html")
        await pg.wait_for_timeout(2500)
    await ctx.close()
    return rows


async def check_features(browser, lang):
    ctx, pg = await new_page(browser, lang)
    t = lambda s: s
    # galvenais ekrāns
    await pg.screenshot(path=f"{OUT}/funk_{lang}_0_sakums.png")
    counts = await pg.evaluate("['A1','A2','B1','B2','C1','C2'].map(g => (cardsForSessionKey(g)||[]).length)")
    ok(f"[{lang}] kartīšu skaits A1–C2", sum(counts) == 9995, str(counts))
    sent = await pg.evaluate("getSentenceEntries().length")
    verbs = await pg.evaluate("(cardsForSessionKey('verbs')||[]).length")
    ok(f"[{lang}] teikumi un darbības vārdi ielādēti", sent > 0 and verbs > 0, f"teikumi {sent}, verbi {verbs}")
    # līmenis A1: kartīte, Zinu pareizi, progress saglabājas
    await pg.get_by_text("A1", exact=True).first.click()
    await pg.wait_for_timeout(1500)
    word_before = await pg.evaluate("elements.word.textContent")
    await pg.screenshot(path=f"{OUT}/funk_{lang}_1_A1.png")
    ok(f"[{lang}] A1 kartīte redzama", bool(word_before and word_before.strip()), word_before)
    await pg.evaluate("document.getElementById('knownBtn').click()")
    await pg.wait_for_timeout(600)
    store = await pg.evaluate("JSON.stringify(Object.keys(localStorage))")
    await pg.reload()
    await pg.wait_for_timeout(3500)
    store2 = await pg.evaluate("JSON.stringify(Object.keys(localStorage))")
    ok(f"[{lang}] progress saglabājas pēc pārlādes", store2 and store2 != "[]" and store == store2, store2[:300])
    # režīmi (līmeņa ekrānā)
    await pg.evaluate("selectGroup('A1')")
    await pg.wait_for_timeout(1500)
    modes = await pg.evaluate("Array.from(document.querySelectorAll('#modeButtons button')).map(b => b.textContent.trim())")
    ok(f"[{lang}] režīmu pogas", len(modes) > 0, json.dumps(modes, ensure_ascii=False))
    # Kurss
    try:
        await pg.goto(BASE + "index.html")
        await pg.wait_for_timeout(2500)
        clicked = await pg.evaluate("openKurss(), 'openKurss'")
        await pg.wait_for_timeout(1200)
        vis = await pg.evaluate("!document.getElementById('kurssPanel').hidden")
        await pg.screenshot(path=f"{OUT}/funk_{lang}_2_kurss.png")
        await pg.evaluate("document.getElementById('kurssLessonsBtn')?.click()")
        await pg.wait_for_timeout(600)
        await pg.evaluate("document.getElementById('kurssLesson1Btn')?.click()")
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path=f"{OUT}/funk_{lang}_3_lekcija1.png")
        ok(f"[{lang}] kurss atveras", vis, str(clicked))
    except Exception as e:
        ok(f"[{lang}] kurss atveras", False, str(e))
    # Teikumi un Darbības vārdi
    for key, shot in [("Sätze", "4_teikumi"), ("verbs", "5_verbi")]:
        await pg.goto(BASE + "index.html")
        await pg.wait_for_timeout(2500)
        await pg.evaluate("(k) => k === 'verbs' ? selectVerbs() : selectGroup(k)", key)
        await pg.wait_for_timeout(1500)
        txt = await pg.evaluate("elements.word.textContent")
        await pg.screenshot(path=f"{OUT}/funk_{lang}_{shot}.png")
        ok(f"[{lang}] {key} kartīte redzama", bool(txt and txt.strip()) and txt not in NO_CARDS, txt)
    # Premium logs
    try:
        has = await pg.evaluate("typeof window.AppPremium === 'object' && Object.keys(window.AppPremium).join(',')")
        ok(f"[{lang}] Premium modulis ielādēts", has)
    except Exception as e:
        ok(f"[{lang}] Premium modulis ielādēts", False, str(e))
    # Avoti un licences
    await pg.goto(BASE + "index.html")
    await pg.wait_for_timeout(2500)
    await pg.evaluate("typeof openSourcesPopup === 'function' && openSourcesPopup()")
    await pg.wait_for_timeout(400)
    title = await pg.evaluate("document.querySelector('#sourcesPopup h2')?.textContent")
    ok(f"[{lang}] avotu logs", bool(title), title)
    await ctx.close()


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        if NEW:
            random.seed(7)
            by = {}
            for w in NEW:
                by.setdefault(w["level"], []).append(w)
            special = {"infrage stellen", "prost", "zu Recht", "ausfindig machen", "Auszubildende", "Daten", "Schweiz", "Tierpark", "Finnin"}
            sample = [w for w in NEW if w["de"] in special]
            for lv, ws in by.items():
                sample += [ws[0], ws[-1]] + random.sample(ws, 4)
            seen, uniq = set(), []
            for w in sample:
                if w["de"] not in seen:
                    seen.add(w["de"]); uniq.append(w)
            if os.environ.get("SKIPNEW") != "1":
                for lang in ["lv", "en", "ru", "is", "sr", "gr"]:
                    await check_new_words(b, lang, uniq)
        for lang in ["lv", "ru", "is"]:
            await check_features(b, lang)
        await b.close()
    json.dump(report, open(f"{OUT}/report.json", "w"), ensure_ascii=False, indent=1)
    bad = [c for c in report["checks"] if not c["ok"]]
    print("pārbaudes:", len(report["checks"]), "neizdevās:", len(bad))
    for c in bad[:40]:
        print(" X", c["name"], str(c["detail"])[:250])
    print("trūkstoši faili:", sorted(set(report["missing_files"]))[:30])
    errs = sorted(set(report["errors"]))
    print("konsoles kļūdas:", len(errs))
    for e in errs[:20]:
        print(" ", e[:250])


asyncio.run(main())
