#!/usr/bin/env python3
"""et_sv.py sõna … — EKI Sõnaveeb (ühendsõnastik) no čaulas: nozīmes, stila atzīmes (kõnekeelne, vananenud, harv), rekcija un piemēri.
JA/NEI: vai vārds vārdnīcā ir. Vārdi pa vienam, ~1 s katrs; taupīgi (tikai šaubām). Formas/locījumi — et_ord.py (bez tīkla)."""
import html, re, subprocess, sys, urllib.parse
DROP = {'record_voice_over', 'book_ribbon', 'content_copy', 'et', 'Näita vähem', 'Näita rohkem', 'visibility', 'open_in_new'}
for w in sys.argv[1:]:
    t = subprocess.run(['curl', '-s', '-m', '40', 'https://sonaveeb.ee/search/unif/dlall/dsall/' + urllib.parse.quote(w)], capture_output=True).stdout.decode('utf-8', 'replace')
    t = re.sub(r'<(script|style).*?</\1>', '', t, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', '\n', t)).replace('\xad', '')
    L = [x.strip() for x in t.split('\n') if x.strip()]
    i = next((k for k, x in enumerate(L) if x == 'Kopeeritud viide:'), None)
    if i is None:
        print(f'{w}\tNEI (Sõnaveebā nav)' if L else f'{w}\t? (lapa neatbild)'); continue
    L = L[i + 1:]; out = []; skip = False
    for x in L:
        if x == 'Tõlkevasted': skip = True; continue
        if skip and x in ('Näited', 'Tähendused', 'Sarnase tähendusega', 'Sõnavormid', 'Rektsioon', 'Kollokatsioonid', 'Naabersõnad', 'Ühendid', 'Päritolu') or skip and re.fullmatch(r'\d+(?:\.\d+)*', x): skip = False
        if skip or x in DROP: continue
        out.append(x)
    s = re.sub(r'\s+([,.;:!?])', r'\1', ' '.join(out))
    s = re.sub(r'EKI ühendsõnastik 2026\. .*?Viimati muudetud \S+ ', '', s)
    print(f'{w}\tJA\t{s[:1400]}')
