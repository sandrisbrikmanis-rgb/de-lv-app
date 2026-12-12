#!/usr/bin/env python3
"""tri.py λέξη [λέξη…] — Τριανταφυλλίδη (greek-language.gr): vai vārds ir lemma + pirmās nozīmes (īsi)."""
import sys, re, html, urllib.parse, subprocess
for w in sys.argv[1:]:
    u = 'https://www.greek-language.gr/greekLang/modern_greek/tools/lexica/triantafyllides/search.html?lq=' + urllib.parse.quote(w)
    t = subprocess.run(['curl', '-s', '-m', '25', u], capture_output=True, text=True).stdout
    body = re.sub(r'<[^>]+>', ' ', t); body = html.unescape(re.sub(r'\s+', ' ', body))
    i = body.find('Λεξικό της κοινής νεοελληνικής')
    m = re.search(r'(\S+)\s*\[[^\]]*\]', body[i:] if i >= 0 else body)
    ok = 'δεν επέστρεψε κανένα αποτέλεσμα' not in body
    j = body.find(w)
    print(f'{w}: {"ATRASTS" if ok else "NAV"} | {body[j:j+260] if j>=0 else body[:200]}')
