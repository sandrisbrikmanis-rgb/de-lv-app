#!/usr/bin/env python3
"""Uzmeklē vārdus bez tīkla. en: angļu Vikivārdnīcas nozīmes + PONS EN–DE; lv: Tēzaurs (nozīmes, atzīmes, vai forma ir); de: DE–LV vārdnīca.
python3 lang_mekle.py en callus blister   |  lv tulzna "urīnpūslis"  |  de Schwiele"""
import sys,sqlite3,json,re,unicodedata
W='/home/claude/w'
n=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower().strip()) if unicodedata.category(c)!='Mn')
def sen(l,w,k):
    c=sqlite3.connect(f'{W}/bib/{l}/vardnica.sqlite')
    R=[x for x in c.execute('select v,pos,nr,sk,zimes,sin from nozimes where n=?',(n(w),)) if x[0].lower()==w.lower()]
    for v,p,nr,sk,z,s in R[:k]: print(f'  {v} {p} {nr}. {sk[:150]}'+(f' ({z})' if z else '')+(f' = {s[:60]}' if s else ''))
    return R
k,ws=sys.argv[1],sys.argv[2:]
if k=='pde':
    P=json.load(open(f'{W}/pons-en.json'))['de']
    for w in ws:
        print('==',w)
        for x in [x for x in P if x[1].lower().strip('*').replace('·','')==w.lower()][:3]: print('  PONS DE–EN:',x[2][:60],x[3][:450])
    sys.exit()
for w in ws:
    print('==',w)
    if k=='en':
        if not sen('EN',w,14): print('  Vikivārdnīcā nav')
        P=json.load(open(f'{W}/pons-en.json'))['en']; m=[x for x in P if x[1].lower().strip('*')==w.lower()]
        for x in m[:4]: print('  PONS:',x[2][:50],x[3][:420])
    elif k=='lv':
        for t in re.findall(r'[^\W\d_]+(?:-[^\W\d_]+)*',w) if ' ' in w else [w]:
            r=sen('LV',t,8); f=sqlite3.connect(f'{W}/bib/LV/formas.sqlite')
            L=[a for a, in f.execute('select lemmas.l from formas join lemmas on lemmas.id=formas.l where f=?',(t.lower(),))]
            if L and t.lower() not in [x.lower() for x in L]: print('  forma no:',', '.join(sorted(set(L))[:5]))
            if not r and not L: print(f'  Tēzaurā NAV: {t}')
    else:
        for x in json.load(open(f'{W}/delv.json')):
            if x[1].lower()==w.lower(): print('  DE-LV:',x[3][:500])
