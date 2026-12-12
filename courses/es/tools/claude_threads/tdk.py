#!/usr/bin/env python3
"""TDK Güncel Türkçe Sözlük (sozluk.gov.tr/gts) no čaulas: python3 tdk.py kelime …
Izdrukā ATRASTS/NAV + pirmās nozīmes. Kešs /home/claude/cache/tdk. Vajag curl --http1.1 -A Mozilla (bez tā — „Empty reply”)."""
import json, os, subprocess, sys, urllib.parse
C = '/home/claude/cache/tdk'; os.makedirs(C, exist_ok=True)
for w in sys.argv[1:]:
    p = os.path.join(C, urllib.parse.quote(w, safe='') + '.json')
    if not os.path.exists(p):
        r = subprocess.run(['curl', '-s', '--http1.1', '-A', 'Mozilla/5.0', '--max-time', '20',
                            'https://sozluk.gov.tr/gts?ara=' + urllib.parse.quote(w)], capture_output=True, text=True)
        open(p, 'w', encoding='utf-8').write(r.stdout)
    try:
        d = json.load(open(p, encoding='utf-8'))
    except Exception:
        d = None
    if not isinstance(d, list):
        print(f'{w}: NAV'); continue
    for e in d[:2]:
        ms = '; '.join(a['anlam'] for a in e.get('anlamlarListe', [])[:3])
        print(f"{w}: ATRASTS „{e['madde']}” — {ms[:220]}")
