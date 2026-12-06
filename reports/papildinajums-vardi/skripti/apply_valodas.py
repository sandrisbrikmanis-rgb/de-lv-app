# Pievieno OWNER apstiprinātos 30 valodu tulkojumus data/{lang}/{a1,a2,b1,b2}.js beigās (LV master secībā).
# Avots: reports/papildinajums-vardi/valodas/owner-lemumi-{lang}-jaunie-vardi.json (visi APSTIPRINĀT, 2026-12-06).
# Esošie ieraksti netiek mainīti.
import json,subprocess
R='reports/papildinajums-vardi/valodas/'
OLD={'a1':702,'a2':1638,'b1':3359,'b2':2114}
LANGS='bg bs cs da en es et fi fr gr hr hu it lb lt mk nb nl nn pl pt ro ru sk sl sq sr sv tr uk'.split()
SKIP={'Westen','Obdachlose','Angestellte','Abgeordnete','Ketchup'}  # dublikāti, izlaisti (OWNER 2026-12-06)
def load(f):
    return json.loads(subprocess.check_output(['node','-e',
      "global.window={};const fs=require('fs');let s=fs.readFileSync(process.argv[1],'utf8');const m=s.match(/const (\\w+)\\s*=/);"
      "eval(s.replace(m[0],'global.__X=').replace(/window\\.\\w+\\s*=\\s*\\w+;?/g,''));console.log(JSON.stringify(global.__X))",f]))
M={lv:load(f'data/{lv}.js') for lv in OLD}
for L in LANGS:
    d=json.load(open(f'{R}owner-lemumi-{L}-jaunie-vardi.json',encoding='utf8')); assert d['valoda']==L
    T={x['de']:x for x in d['lemumi'] if x['de'] not in SKIP}
    assert all(x['lemums']=='APSTIPRINĀT' and x['lemums_teksts'].strip() for x in T.values()), L
    tot=0
    for lv,n in OLD.items():
        path=f'data/{L}/{lv}.js'; old=load(path); assert len(old)==n and [e['de'] for e in old]==[e['de'] for e in M[lv][:n]], path
        add=[]
        for e in M[lv][n:]:
            t=T.pop(e['de']); assert t['level'].lower()==lv, (L,e['de'])
            o={k:e[k] for k in ('de','de_article','de_plural') if k in e}; o['lv']=t['lemums_teksts'].strip(); o['level']=e['level']; add.append(o)
        s=open(path,encoding='utf8').read(); p=s.rindex('\n];')
        blk=',\n'.join('  '+json.dumps(o,ensure_ascii=False,indent=2).replace('\n','\n  ') for o in add)
        open(path,'w',encoding='utf8').write(s[:p]+',\n'+blk+s[p:])
        chk=load(path); assert chk[:n]==old and len(chk)==len(M[lv]), path
        tot+=len(add)
    assert not T, (L,list(T)); print(L,'+',tot)
