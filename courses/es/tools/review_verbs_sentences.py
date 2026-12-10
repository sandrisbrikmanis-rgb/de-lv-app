#!/usr/bin/env python3
"""Pārbaudes lapa: visi darbības vārdi (lang/<l>/verbi.json) + teikumu labojumi (sākotnējais → jaunais, LV salīdzināšanai).
Lietošana: python3 tools/review_verbs_sentences.py <l> "<izvade>.html" "<ievada teksts par formām>" """
import csv, html, json, os, sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
l, outp = sys.argv[1], sys.argv[2]; intro = sys.argv[3] if len(sys.argv) > 3 else ''
e = html.escape; Q = dict(delimiter='\t', quoting=csv.QUOTE_NONE)
V = json.load(open(f'{B}/lang/{l}/verbi.json', encoding='utf-8'))
sp = f'{B}/lang/{l}/teikumi-labojumi.tsv'
S = {r['idx']: r for r in csv.DictReader(open(sp, encoding='utf-8'), **Q)} if os.path.exists(sp) else {}
orig = {r['idx']: r for r in csv.DictReader(open(f'{B}/work/sentences-glosses.tsv', encoding='utf-8'), **Q)}
T = list(csv.DictReader(open(f'{B}/lang/{l}/teikumi.tsv', encoding='utf-8'), **Q))
LV = {r['idx']: r['teikums'] for r in csv.DictReader(open(f'{B}/lang/lv/teikumi.tsv', encoding='utf-8'), **Q)}
K = ['infinitivo', 'presente', 'indefinido', 'imperfecto', 'futuro', 'subjuntivo', 'participio']
h = ['<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
     f'<title>Spāņu kurss — {l.upper()} darbības vārdi un teikumi</title><style>body{{font-family:system-ui,sans-serif;margin:16px;line-height:1.4;color:#222}}'
     'table{border-collapse:collapse;width:100%;font-size:.9em}td,th{border-bottom:1px solid #eee;padding:4px 6px;text-align:left;vertical-align:top}'
     '.es{color:#1565c0}.old{color:#999;text-decoration:line-through}.new{color:#0a5;font-weight:600}h2{margin-top:28px}</style></head><body>',
     f'<h1>Spāņu kurss — {l.upper()} darbības vārdi un teikumi</h1>', f'<p>{e(intro)}</p>' if intro else '',
     f'<h2>Darbības vārdi ({len(V)})</h2><table><tr><th>#</th>' + ''.join(f'<th>{k}</th>' for k in K) + '</tr>']
for i, v in enumerate(V, 1):
    h.append(f'<tr><td>{i}</td>' + ''.join(f'<td><span class="es">{e(v[k]["es"])}</span><br>{e(v[k][l])}</td>' for k in K) + '</tr>')
h.append(f'</table><h2>Teikumi: {len(S)} labojumi no {len(T)}</h2><p>Pārējie teikumi = vācu kursa {l.upper()} teikumi (visi pārskatīti).</p>'
         '<table><tr><th>#</th><th>spāniski</th><th>' + l.upper() + '</th><th>latviski</th><th>iemesls</th></tr>')
for r in T:
    if r['idx'] in S:
        h.append(f'<tr><td>{r["idx"]}</td><td class="es">{e(r["es"])}</td><td><span class="old">{e(orig[r["idx"]][l])}</span><br>'
                 f'<span class="new">{e(r["teikums"])}</span></td><td>{e(LV.get(r["idx"], ""))}</td><td>{e(S[r["idx"]]["iemesls"])}</td></tr>')
h.append('</table></body></html>')
open(outp, 'w', encoding='utf-8').write('\n'.join(h)); print(outp)
