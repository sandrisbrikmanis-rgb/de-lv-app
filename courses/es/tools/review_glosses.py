#!/usr/bin/env python3
"""Pārbaudes lapa: visi glosu labojumi vienā valodā (sākotnējā vācu kursa glosa → jaunā).
Lietošana: python3 tools/review_glosses.py lv izvade.html [filtrs iemeslā, piem. "2. kārta"]"""
import csv, html, os, sys, collections
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
lang, outp = sys.argv[1], sys.argv[2]
COL = 'de_gl' if lang == 'de' else lang  # DE: vācu vārds ar artikulu
gl = {r['id']: r for r in csv.DictReader(open(f'{B}/work/glosses.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
V = {r['id']: r for r in csv.DictReader(open(f'{B}/lang/{lang}/vardi.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
F = list(csv.DictReader(open(f'{B}/lang/{lang}/labojumi.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
if len(sys.argv) > 3: F = [f for f in F if sys.argv[3] in f['iemesls']]
LVV = {r['id']: r['glosa'] for r in csv.DictReader(open(f'{B}/lang/lv/vardi.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)} if lang != 'lv' and os.path.exists(f'{B}/lang/lv/vardi.tsv') else {}
grp = collections.OrderedDict()
for f in F:
    k = f['iemesls'].split(';')[0].split(' (')[0].strip()
    grp.setdefault(k, []).append(f)
e = html.escape
NAME = {'lv': 'latviešu', 'en': 'angļu', 'de': 'vācu', 'ru': 'krievu', 'uk': 'ukraiņu', 'pl': 'poļu', 'cs': 'čehu', 'sk': 'slovāku', 'hr': 'horvātu', 'sr': 'serbu', 'bs': 'bosniešu', 'sl': 'slovēņu', 'bg': 'bulgāru', 'mk': 'maķedoniešu', 'gr': 'grieķu', 'tr': 'turku', 'fi': 'somu', 'sv': 'zviedru', 'da': 'dāņu', 'nb': 'norvēģu (bukmols)', 'nn': 'norvēģu (nīnoršks)', 'nl': 'nīderlandiešu', 'is': 'islandiešu', 'lt': 'lietuviešu', 'et': 'igauņu', 'hu': 'ungāru', 'ro': 'rumāņu', 'pt': 'portugāļu', 'it': 'itāļu', 'fr': 'franču', 'sq': 'albāņu', 'lb': 'luksemburgiešu'}.get(lang, lang.upper())
h = ['<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
     f'<title>Spāņu kurss — {lang.upper()} glosu labojumi</title><style>body{{font-family:system-ui,sans-serif;margin:16px;line-height:1.4;color:#222}}',
     'h1{font-size:1.3em}h2{font-size:1.05em;margin-top:28px;border-bottom:1px solid #ccc}table{border-collapse:collapse;width:100%;font-size:.92em}',
     'td,th{border-bottom:1px solid #eee;padding:5px 6px;text-align:left;vertical-align:top}.old{color:#999;text-decoration:line-through}.new{color:#0a5;font-weight:600}.es{color:#1565c0}.id{color:#999;font-size:.85em}</style></head><body>',
     f'<h1>Spāņu kurss — {NAME} glosas: {len(F)} labojumi no {len(V)} vārdiem</h1>',
     '<p>Glosas ņemtas no vācu kursa. Šeit ir tikai mainītās: <span class="old">sākotnējā glosa</span> → <span class="new">jaunā glosa</span>. ' + ('Lūdzu, pārbaudi latviešu tekstu.' if lang == 'lv' else 'Latviešu glosa dota salīdzināšanai.') + '</p>']
for k, rows in grp.items():
    h.append(f'<h2>{e(k)} ({len(rows)})</h2><table><tr><th>Spāņu vārds</th><th>Glosa</th></tr>')
    for f in rows:
        v = V[f['id']]
        h.append(f'<tr><td><span class="es">{e(v["es"])}</span><br><span class="id">{e(f["id"])} · {e(v["de"])}</span></td>'
                 f'<td><span class="old">{e(gl[f["id"]][COL])}</span><br><span class="new">{e(f["glosa"])}</span>' + (f'<br><span class="id">LV: {e(LVV[f["id"]])}</span>' if f['id'] in LVV else '') + '</td></tr>')
    h.append('</table>')
h.append('</body></html>')
open(outp, 'w', encoding='utf-8').write('\n'.join(h))
print(outp, len(F), {k: len(v) for k, v in grp.items()})
