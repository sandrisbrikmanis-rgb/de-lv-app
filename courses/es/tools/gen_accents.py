#!/usr/bin/env python3
"""sectionAccents spāņu kursa skaidrojošajām kartītēm (formāts kā vācu kursā, ui.js ~8214).
blue = spāņu vārds un tā formas (card.forms + es bez artikula/ar artikulu) + salīdzinājuma vārdi tekstā;
purple = izejas valodas tulkojums (translation) un tā formas tekstā (celma sakritība) + salīdzinājuma nozīmes;
comparison: word → green, meaning → purple.
Lietošana: python3 tools/gen_accents.py <ieejas k-NN.json> <izejas.json> [valodas atslēga piemēros, noklusējums lv]"""
import json, re, sys
ART = re.compile(r'^(el|la|los|las|un|una|lo)\s+', re.I)
WORD = r"[^\W\d_]+(?:[-'’][^\W\d_]+)*"

def es_terms(card):
    t = set()
    for f in card.get('forms', []) + [p.strip() for p in card['es'].split('•')]:
        f = re.sub(r'\(.*?\)', '', f).strip()
        if not f: continue
        t.add(f); t.add(ART.sub('', f))
    return {x for x in t if len(x) > 1}

def find(text, terms):
    """atgriež terminus, kas tekstā ir kā veseli vārdi (ar oriģinālo burtu reģistru)"""
    out = []
    for term in sorted(terms, key=len, reverse=True):
        for m in re.finditer(r'(?<![^\W\d_])' + re.escape(term) + r'(?![^\W\d_])', text, re.I):
            s = m.group(0)
            if s not in out: out.append(s)
    return out

def lv_terms(phrases):
    """tulkojuma varianti → celmi locījumu atrašanai"""
    res = []
    for p in phrases:
        p = re.sub(r'\(.*?\)', '', p).strip(' ,;')
        if not p: continue
        words = p.split()
        stems = []
        for w in words:
            wl = w.lower()
            stems.append(wl[:-2] if len(wl) > 5 else wl[:-1] if len(wl) > 3 else wl)
        res.append((p, words, stems))
    return res

def find_lv(text, terms):
    out = []
    toks = [(m.group(0), m.start(), m.end()) for m in re.finditer(WORD, text)]
    for p, words, stems in terms:
        n = len(words)
        for i in range(len(toks) - n + 1):
            ok = True
            for j in range(n):
                tok = toks[i + j][0].lower(); w = words[j].lower(); st = stems[j]
                if len(w) <= 3:
                    if tok != w: ok = False; break
                elif not (tok.startswith(st) and len(tok) <= len(w) + 3): ok = False; break
            if ok:
                s = text[toks[i][1]:toks[i + n - 1][2]]
                if s not in out: out.append(s)
    return out

def acc(blue=(), purple=(), green=()):
    d = {}
    if blue: d['blue'] = list(blue)
    if green: d['green'] = list(green)
    if purple: d['purple'] = list(purple)
    return d

def card_accents(c, lk='lv'):
    B = es_terms(c)
    comp_words = {ART.sub('', x['word']).strip() for x in c.get('comparison', [])} | {x['word'] for x in c.get('comparison', [])}
    P = lv_terms([x.strip() for x in re.split(r'[•;]', c['translation'])])
    PM = lv_terms([y.strip() for x in c.get('comparison', []) for y in re.split(r'[•;,]', x['meaning'])])
    def uniq(xs):
        out = []
        for x in xs:
            if x not in out: out.append(x)
        return out
    def text_acc(t, with_comp=True):
        b = find(t, B | (comp_words if with_comp else set()))
        return acc(b, uniq(find_lv(t, P) + (find_lv(t, PM) if with_comp else [])))
    sa = {'explanation': [text_acc(t) for t in c['explanation']],
          'examples': [{'es': acc(find(e['es'], B)), lk: acc(purple=find_lv(e[lk], P))} for e in c['examples']],
          'comparison': [{'word': acc(green=[x['word']]), 'meaning': acc(purple=[x['meaning']])} for x in c.get('comparison', [])],
          'tip': [text_acc(t) for t in c.get('tip', [])],
          'important': [text_acc(t) for t in c.get('important', [])]}
    return sa

if __name__ == '__main__':
    lk = sys.argv[3] if len(sys.argv) > 3 else 'lv'
    cards = json.load(open(sys.argv[1], encoding='utf-8'))
    for c in cards: c['sectionAccents'] = card_accents(c, lk)
    json.dump(cards, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    empty = [c['id'] for c in cards if not any(e['es'] for e in c['sectionAccents']['examples'])]
    print(len(cards), 'kartītes; piemēri bez zilā akcenta:', len(empty), empty[:10])
