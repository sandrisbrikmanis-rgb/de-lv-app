#!/usr/bin/env python3
"""prep_scan_tr.py k-NN … — TR gala skenēšana (tikai izdrukā, nelabo):
 MIS  — spāņu pretérito perfecto (he/has/ha … -ado/-ido) piemērā, bet turku tulkojumā -miş/-mış/-muş/-müş (bez -ti/-tı: evidencialitāte, jābūt -di);
 NUM  — skaitļa vārds + daudzskaitlis („iki kitaplar” → „iki kitap”);
 APO  — spāņu vārds + apostrofs/defise + galotne (check E, šeit visiem failiem);
 POST — spāņu vārds tieši pirms sonra/önce/göre/beri/itibaren/dolayı/rağmen;
 LANG — valodas nosaukums ar apostrofu (İspanyolca'da) vai mazais i (ispanyolca, ispanya).
"""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
W = r"[^\W\d_]+"
NUM = re.compile(r"(?<![^\W\d_])(iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|yirmi|otuz|kırk|elli|yüz|bin|birkaç|birçok|kaç|çok sayıda)\s+(" + W + r"(?:ler|lar)" + W + r"?)", re.I)
PERF = re.compile(r"\b(he|has|ha|hemos|habéis|han)\s+\w+(ado|ido|to|cho|so|sto|erto)\b", re.I)
MIS = re.compile(r"(?<![^\W\d_])(" + W + r"(?:miş|mış|muş|müş)(?!t[iıuü]|ti|tı)" + r"[^\W\d_]*)")
def tok(t): return re.findall(W, t or '')
for f in sys.argv[1:]:
    D = json.load(open(f'{ES}/cards/tr/{f}.json', encoding='utf-8'))
    for c in D:
        S = set()
        for t in [c['es'], *c.get('forms', []), *[e['es'] for e in c['examples']], *[x['word'] for x in c['comparison']],
                  *[x['example'].split(' – ')[0] for x in c['comparison']]]:
            S |= {w.lower() for w in tok(t)}
        texts = [('translation', c['translation'])] + [(f'explanation[{i}]', x) for i, x in enumerate(c['explanation'])] \
            + [(f'examples[{i}].lv', e['lv']) for i, e in enumerate(c['examples'])] \
            + [(f'comparison[{i}].meaning', x['meaning']) for i, x in enumerate(c['comparison'])] \
            + [(f'comparison[{i}].example', x['example'].split(' – ', 1)[-1]) for i, x in enumerate(c['comparison'])] \
            + [(f'tip[{i}]', x) for i, x in enumerate(c['tip'])] + [(f'important[{i}]', x) for i, x in enumerate(c['important'])]
        for i, e in enumerate(c['examples']):
            if PERF.search(e['es']) and (m := MIS.findall(e['lv'])):
                print('MIS', f, c['id'], f'examples[{i}]', e['es'], '|', e['lv'])
        for i, x in enumerate(c['comparison']):
            es, tr = (x['example'].split(' – ', 1) + [''])[:2]
            if PERF.search(es) and MIS.findall(tr): print('MIS', f, c['id'], f'comparison[{i}]', es, '|', tr)
        for k, t in texts:
            for m in NUM.finditer(t): print('NUM', f, c['id'], k, m.group())
            for m in re.finditer(r"(?<![^\W\d_])(" + W + r")['’-]([a-zçğıöşü]+)(?![^\W\d_])", t):
                if m.group(1)[:1].islower() and m.group(1).lower() in S and len(m.group(1)) > 2:
                    print('APO', f, c['id'], k, m.group())
            for m in re.finditer(r"(?<![^\W\d_])([a-záéíóúüñ]{2,})\s+(sonra|önce|göre|beri|itibaren|dolayı|rağmen)(?![^\W\d_])", t):
                if m.group(1) in S: print('POST', f, c['id'], k, m.group())
            for m in re.finditer(r"(?:Türkçe|İspanyolca|İngilizce|Almanca|Letonca)'\w+|(?<![^\W\d_])[Ii]spany\w*", t):
                print('LANG', f, c['id'], k, m.group())
