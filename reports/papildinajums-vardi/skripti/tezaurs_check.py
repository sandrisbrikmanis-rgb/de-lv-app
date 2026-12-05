import json,re,time,subprocess,os,urllib.parse,sys
sys.path.insert(0,'/home/claude/goethe_scripts')
import importlib,lv1,lv2
LV={**lv1.LV1,**lv2.LV2}
C='/tmp/tezaurs/cache'
def exists(w):
    p=os.path.join(C,w.replace('/','_')+'.txt')
    if os.path.exists(p): return open(p).read()
    time.sleep(5)
    r=subprocess.run(['curl','-sS','-m','20','-A','Mozilla/5.0 (personal vocabulary check)','-o','/dev/null','-w','%{http_code}','https://tezaurs.lv/'+urllib.parse.quote(w)],capture_output=True,text=True)
    code=r.stdout.strip(); open(p,'w').write(code); return code
res={}
for de,lv in LV.items():
    core=re.sub(r'\([^)]*\)','',lv).strip()
    words=[t for t in re.findall(r'[A-Za-zĀ-žā-ž\-]+',core) if len(t)>=3 and t.lower() not in ('par','pie','pēc','kā','kas','uz','no','ar','tas','pa')]
    st={t:exists(t.lower() if not de[:1].isupper() or t!=core else t) for t in words}
    whole=exists(core) if ' ' in core and len(core)<40 else None
    res[de]={'lv':lv,'words':st,'whole':whole}
json.dump(res,open('/tmp/tezaurs/res.json','w'),ensure_ascii=False)
print('DONE',len(res))
