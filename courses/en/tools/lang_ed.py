"""<izdevums>: no kaikki datiem izvelk (a) tulkojumus no izdevuma valodas uz mūsu valodām, (b) mūsu valodu šķirkļus ar skaidrojumu izdevuma valodā. -> net/ed-<h>.json"""
import sys,gzip,json,re,os
from collections import defaultdict
h=sys.argv[1]; C={'el':'gr','no':'nb'}; OUR=set('bg bs cs da de es et fi fr el hr hu is it lb lt mk nb nn no nl pl pt ro ru sk sl sq sr sv tr uk en sh'.split())
T=defaultdict(set); G=defaultdict(list)
for x in gzip.open(f'/home/claude/w/kaikki/ed/{h}.gz','rt',encoding='utf8'):
    try: r=json.loads(x)
    except Exception: continue
    lc=r.get('lang_code'); w=r.get('word')
    if not w or lc not in OUR: continue
    if lc==h:
        tr=list(r.get('translations') or [])
        for s in r.get('senses') or []: tr+=s.get('translations') or []
        for t in tr:
            c=t.get('lang_code') or t.get('code'); y=t.get('word')
            if c in OUR and y: T[c].add((w.lower(),y.lower()))
    gl=[g for s in r.get('senses') or [] for g in (s.get('glosses') or [])[-1:]]
    if gl and lc!=h: G[lc].append((w.lower(),' ; '.join(gl)[:600].lower()))
json.dump({'T':{k:sorted(v) for k,v in T.items()},'G':G},open(f'/home/claude/w/net/ed-{h}.json','w'),ensure_ascii=False); print(h,{k:len(v) for k,v in T.items()},{k:len(v) for k,v in G.items()},flush=True)
