#!/usr/bin/env python3
"""SAOL + SO (svenska.se) no čaulas: python3 sv.py ord …
Izdrukā ATRASTS/NAV, vārdšķiru, stila atzīmes (vard., åld., högtidl. …) un pirmās SO/SAOL nozīmes.
Kešs /home/claude/cache/sv/api. SAOL = pareizrakstība, SO = nozīme/lietojums."""
import json, os, subprocess, sys, urllib.parse
C = '/home/claude/cache/sv/api'; os.makedirs(C, exist_ok=True)


def get(book, w):
    p = os.path.join(C, book + '_' + urllib.parse.quote(w, safe='') + '.json')
    if not os.path.exists(p):
        r = subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0', '--max-time', '20',
                            f'https://svenska.se/api/search/{book}?q={urllib.parse.quote(w)}&exactMatch=true&size=4'],
                           capture_output=True, text=True)
        open(p, 'w', encoding='utf-8').write(r.stdout)
    try:
        return [h['_source'] for h in json.load(open(p, encoding='utf-8'))['hits']['hits']]
    except Exception:
        return None


for w in sys.argv[1:]:
    saol, so = get('saol', w), get('so', w)
    if not saol and not so:
        print(f'{w}: NAV (ne SAOL, ne SO; vārdnīcā lemmas, ne locītas formas)'); continue
    for s in (saol or [])[:2]:
        hb = s.get('huvudbetydelser') or []
        notes = '; '.join(f"{h.get('bruklighetskommentar', '')} {h.get('definition', '')}".strip() for h in hb[:3])
        print(f"{w}: SAOL „{s.get('ortografi')}” {s.get('ordklass', '')} {s.get('böjning', '')} — {notes[:200]}")
    for s in (so or [])[:2]:
        hb = s.get('huvudbetydelser') or []
        d = '; '.join((h.get('bruklighetskommentar', '') + ' ' + h.get('definition', '')).strip() for h in hb[:3])
        print(f"{w}: SO „{s.get('ortografi')}” {s.get('ordklass', '')} — {d[:260]}")
