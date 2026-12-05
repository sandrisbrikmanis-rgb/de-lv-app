# Pievieno OWNER apstiprinātos IS tulkojumus data/is/{a1,a2,b1,b2}.js beigās (master secībā). Esošie ieraksti netiek mainīti.
import json,subprocess,sys
R='reports/papildinajums-vardi/'
L={x['de']:x for x in json.load(open(R+'owner-lemumi-is-jaunie-vardi.json'))['lemumi']}
assert all(x['lemums']=='APSTIPRINĀT' for x in L.values())
def load(f):
    return json.loads(subprocess.check_output(['node','-e',
      "global.window={};const fs=require('fs');let s=fs.readFileSync(process.argv[1],'utf8');const m=s.match(/const (\\w+)\\s*=/);"
      "eval(s.replace(m[0],'global.__X=').replace(/window\\.\\w+\\s*=\\s*\\w+;?/g,''));console.log(JSON.stringify(global.__X))",f]))
tot=0
for lv in ('a1','a2','b1','b2'):
    m=load(f'data/{lv}.js'); i=load(f'data/is/{lv}.js')
    assert [x['de'] for x in m[:len(i)]]==[x['de'] for x in i], lv
    new=m[len(i):]; add=[]
    for e in new:
        d=L.pop(e['de']); assert d['level'].lower()==lv
        o={k:e[k] for k in ('de','de_article','de_plural') if k in e}; o['lv']=d['is_lemums']; o['level']=e['level']; add.append(o)
    s=open(f'data/is/{lv}.js').read(); p=s.rindex('\n];')
    blk=',\n'.join('  '+json.dumps(o,ensure_ascii=False,indent=2).replace('\n','\n  ') for o in add)
    open(f'data/is/{lv}.js','w').write(s[:p]+',\n'+blk+s[p:])
    print(lv,len(i),'+',len(add),'=',len(i)+len(add)); tot+=len(add)
assert not L, L.keys(); print('kopā',tot)
