import json,re,sys,os,urllib.parse,collections,glob
sys.path.insert(0,'/home/claude/w');import mktok
from mktok import WR
D='/home/claude/w/mk/';G=json.load(open(D+'kg.json'));K=json.load(open(D+'kf.json'));B=json.load(open(D+'best.json'))
FN='се си на у за со од од до о в во при низ по ја го ги му им ѝ ми ти нѐ нè да не е сум'.split()
_c={}
IX=json.load(open(D+'drmj-visi.json')) if os.path.exists(D+'drmj-visi.json') else {}
def dr(l):  # SEFIX
    if l.startswith('се ') or l.startswith('си '):l=l[3:]
    if l.lower() in IX:return IX[l.lower()]
    if l not in _c:
        p='/home/claude/w/drmj-cache/'+urllib.parse.quote(l,safe='')+'.json';_c[l]=json.load(open(p)) if os.path.exists(p) else None
    return _c[l]
def lem(w):
    l=w.lower();return list(dict.fromkeys(([l] if l in G or l not in K else [])+K.get(l,[])+B.get(l,[l])))
def hit(en,mk):
    """vai kāds vārdnīcas (Wikt vai DRMJ) angļu tulkojums satur angļu vārdu"""
    e=re.sub(r'\(.*?\)','',en).lower().strip('* ');ks=[x for x in re.findall('[a-z]+',e) if x not in('the','a','an','to','up','of','be','out','off','on','in','someone','something','somebody','one','your')] or [e]
    gl=''
    for w in WR.findall(re.sub(r'\([^)]*\)','',mk)):
        if w.lower() in FN:continue
        for l in lem(w):
            gl+=' '+' '.join(g[1].lower() for g in G.get(l,[]))
            for x in dr(l) or []:gl+=' '+' '.join(' '.join(d['en']).lower() for d in x['d'])
    return any(re.search(r'\b'+(k[:-1] if k[-1] in'ey' and len(k)>3 else k),gl) for k in ks)
