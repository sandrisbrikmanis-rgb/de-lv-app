"""Vikivārdnīcu izdevumi (kaikki.org) → dl/def_<l>.<ed>.tsv (vārds, šķira, dzimte, skaidrojums, atzīmes; izdevuma paša valoda), dl/tr_<l>.<ed>.tsv (avota vārds, šķira, vārds, nozīme), dl/eng.<ed>.tsv (angļu vārds → izdevuma valodā)
python3 kop/dl.py de pl …"""
import subprocess,json,sys,re
C={'sv':'sv','ro':'ro','el':'gr','tr':'tr','cs':'cs','uk':'uk','pl':'pl','nl':'nl','pt':'pt','it':'it','fr':'fr','es':'es','ru':'ru','de':'de'}
B={c:(f'"{c}"').encode() for c in C}
cl=lambda s:re.sub(r'\s+',' ',str(s)).strip()
try:import orjson;L=orjson.loads
except ImportError:L=json.loads
for ed in sys.argv[1:]:
    O={};n=0
    def w(p,x):
        if p not in O:O[p]=open(f'dl/{p}.{ed}.tsv','w')
        O[p].write('\t'.join(cl(y) for y in x)+'\n')
    p=subprocess.Popen(f'curl -sSfL --retry 3 https://kaikki.org/{ed}wiktionary/raw-wiktextract-data.jsonl.gz | zcat',shell=True,stdout=subprocess.PIPE)
    for l in p.stdout:
        d=L(l);c=d.get('lang_code');W=d.get('word')
        if not W:continue
        n+=1
        if c==ed or c=='en':
            for s in d.get('senses',[]):
                g='; '.join(x for x in s.get('glosses',[]) if x)
                if not g or s.get('form_of') and c==ed:continue
                t=','.join(s.get('tags',[])+s.get('raw_tags',[])+s.get('topics',[]))
                if c==ed:w('def_'+C[ed],[W,d.get('pos',''),','.join(x for x in d.get('tags',[])),g[:400],t[:120]])
                else:w('eng',[W,d.get('pos',''),g[:300],t[:120]])
        if c==ed:
            for t in d.get('translations',[]):
                k=t.get('lang_code')
                if k in C and k!=ed and t.get('word'):w('tr_'+C[k],[W,d.get('pos',''),t['word'],t.get('sense','')])
                elif k=='en' and t.get('word'):w('uzen',[W,d.get('pos',''),t['word'],t.get('sense','')])
    print(ed,n,p.wait(),flush=True)
    for f in O.values():f.close()
