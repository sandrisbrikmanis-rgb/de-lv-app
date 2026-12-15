#!/usr/bin/env python3
"""hu_hely.py 'könyves bolt' szó … — helyesiras.mta.hu no čaulas (tīkls; taupīgi, tikai šaubām). Vairāki vārdi ar atstarpi → „Külön vagy egybe?” (kopā / ar defisi / atsevišķi); viens vārds → „Helyes-e így?”.
Uzmanību: „helyes” saliktenim nozīmē tikai pareizu rakstību — pieņem arī izdomātus (naptárszék)."""
import html, re, sys, urllib.parse, urllib.request
for q in sys.argv[1:]:
    p = 'kulegy' if ' ' in q else 'suggest'
    r = urllib.request.Request(f'https://helyesiras.mta.hu/helyesiras/default/{p}?q=' + urllib.parse.quote(q), headers={'User-Agent': 'Mozilla/5.0'})
    try: t = urllib.request.urlopen(r, timeout=30).read().decode('utf-8', 'replace')
    except Exception as e: print(q, 'KĻŪDA', e, sep='\t'); continue
    t = re.sub(r'(?s)<(script|style).*?</\1>|<!--.*?-->', '', t); t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    m = re.search(r'(?:Ellenőrizendő szó:|A kérdéses szavakat szóközzel elválasztva írja be!)(.*?)(?:További információk|© 2013)', t)
    print(q, re.sub(r'Megjegyzés:.*', '', m.group(1) if m else t[-600:]).replace('megosztás facebookon', '').replace('Megosztás', '').strip()[:700], sep='\t')
