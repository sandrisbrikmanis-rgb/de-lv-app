#!/usr/bin/env python3
"""Pārbaudes lapa lietotājam: 5 nejaušas + visas ar `check`. python3 tools/review_page.py cards/lv/k-02.json out.html [seed]"""
import json,html,random,sys
cards=json.load(open(sys.argv[1])); outp=sys.argv[2]; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
flag=[c for c in cards if c.get('check')]
rest=[c for c in cards if not c.get('check')]
random.seed(seed); sel=sorted(flag+random.sample(rest,min(5,len(rest))),key=cards.index)
e=html.escape; n=sys.argv[1].split('k-')[-1].split('.')[0]
o=[f'''<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Spāņu kartītes — {int(n)}. partija</title><style>
body{{margin:0;background:#f3f1ec;font:16px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;color:#1d1d1f}}main{{max-width:720px;margin:0 auto;padding:20px 16px 60px}}h1{{font-size:22px;margin:0 0 4px}}.lead{{color:#555;margin:0 0 18px}}
.card{{background:#fff;border-radius:16px;padding:18px 20px;margin:0 0 22px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}.top{{display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap}}
.w{{font-size:24px;font-weight:700;color:#2f6fd6}}.tr{{font-size:18px;color:#7a3fb5;font-weight:600}}.tag{{font-size:12px;color:#666;border:1px solid #ddd;border-radius:999px;padding:1px 9px}}
.q{{background:#fde8e8;border-radius:10px;padding:8px 12px;margin-top:10px;font-size:15px}}h3{{font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:#888;margin:16px 0 6px}}
ul{{margin:0;padding-left:20px}}li{{margin:3px 0}}.ex{{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px}}.ex .es{{color:#2f6fd6}}.cmp div{{margin:4px 0}}.cmp b{{color:#2e9a5e}}
.tip{{background:#eef6ff;border-radius:10px;padding:8px 12px}}.imp{{background:#fff4e5;border-radius:10px;padding:8px 12px}}@media(max-width:520px){{.ex{{grid-template-columns:1fr}}.ex .lv{{margin-bottom:6px;color:#555}}}}
</style></head><body><main><h1>Spāņu kartītes — {int(n)}. partija</h1><p class="lead">No {len(cards)} kartītēm šeit ir {len(sel)}: {len(sel)-len(flag)} nejauši izvēlētas un {len(flag)} ar jautājumu (sarkanais lodziņš). Lūdzu, pārbaudi latviešu tekstu.</p>''']
for c in sel:
    o.append(f'<section class="card"><div class="top"><span class="w">{cards.index(c)+1}. {e(c["es"])}</span><span class="tr">{e(c["translation"])}</span><span class="tag">{c["id"]}</span></div>')
    if c.get('check'): o.append(f'<div class="q">❓ {e(c["check"])}</div>')
    o.append('<h3>Skaidrojums</h3><ul>'+''.join(f'<li>{e(x)}</li>' for x in c['explanation'])+'</ul>')
    o.append('<h3>Piemēri</h3><div class="ex">'+''.join(f'<span class="es">{e(x["es"])}</span><span class="lv">{e(x["lv"])}</span>' for x in c['examples'])+'</div>')
    o.append('<h3>Salīdzinājums</h3><div class="cmp">'+''.join(f'<div><b>{e(x["word"])}</b> — {e(x["meaning"])}<br><small>{e(x["example"])}</small></div>' for x in c['comparison'])+'</div>')
    o.append('<h3>Padoms</h3><div class="tip"><ul>'+''.join(f'<li>{e(x)}</li>' for x in c['tip'])+'</ul></div>')
    o.append('<h3>Svarīgi</h3><div class="imp"><ul>'+''.join(f'<li>{e(x)}</li>' for x in c['important'])+'</ul></div></section>')
o.append('</main></body></html>'); open(outp,'w').write(''.join(o)); print([c['es'] for c in sel])
