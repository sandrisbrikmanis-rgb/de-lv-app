#!/usr/bin/env python3
"""sq_fj.py vārds … [--n 400] — albāņu skaidrojošā vārdnīca no čaulas (fjale.al, FGJSH teksts): vārdšķira, dzimte (m. / f.), nozīmes.
Nav šķirkļa → „—” (vārdus meklē pamatformā: lietvārds nenoteiktā formā, darb. v. 1. pers. vsk. tagadnē). Normas vārdnīca — arī fjalorthi.com (/prod/define/<vārds>)."""
import html, re, subprocess, sys, urllib.parse


def define(w):
    r = subprocess.run(['curl', '-s', '-m', '20', '-A', 'Mozilla/5.0', 'https://fjale.al/' + urllib.parse.quote(w)], capture_output=True, text=True).stdout
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', r, flags=re.S)))
    t = re.sub(r'\s+', ' ', t)
    i = t.find('FJALË Fjalor Shqip')
    t = t[i + 18:].strip() if i >= 0 else t
    return t if t.upper().startswith(w.upper()[:2]) else ''


if __name__ == '__main__':
    a = sys.argv[1:]; n = 300
    if '--n' in a: i = a.index('--n'); n = int(a[i + 1]); del a[i:i + 2]
    for w in a: print(f'{w}: {define(w)[:n] or "—"}\n')
