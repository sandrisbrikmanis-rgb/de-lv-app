# OWNER lēmumi 2026-12-06 (vācu fakti + LV nozīmes) jaunajiem vārdiem LV master un data/is.
# Maina/izņem tikai jaunos ierakstus (pēc vecā skaita); vecie ieraksti netiek aiztikti.
import json,subprocess
OLD={'a1':702,'a2':1638,'b1':3359,'b2':2114}
# 5 dublikāti — vārds lietotnē jau ir ar to pašu nozīmi (OWNER 2026-12-06: izlaist)
DROP={'West','obdachlos','Angestellter','Abgeordneter','Ketschup'}
# de: {lauks: vērtība}; None = noņemt lauku; 'is' = islandiešu tulkojums
CH={
 'Finnin':{'lv':'somiete'},
 'Auszubildender':{'de':'Auszubildende'},
 'Daten':{'de_article':'die'}, 'Medien':{'de_article':'die'},
 'Ostsee':{'de_article':'die'}, 'Schweiz':{'de_article':'die'}, 'Ukraine':{'de_article':'die'},
 'Reform':{'de_article':'die','de_plural':'die Reformen'},
 'Tierpark':{'de_article':'der','de_plural':'die Tierparks'},
 'Wunder':{'de_article':'das','de_plural':'die Wunder'},
 'Prost':{'de':'prost','de_article':None,'de_plural':None},
 'dran':{'lv':'pie tā; kārtā'},
 'zurecht':{'de':'zu Recht','lv':'pamatoti'},
 'wiederhaben':{'lv':'atkal dabūt'},
 'infrage':{'de':'infrage stellen','lv':'apšaubīt','is':'draga í efa'},
 'ausfindig':{'de':'ausfindig machen','lv':'sameklēt'},
 'vorsprechen':{'lv':'iet uz noklausīšanos'},
}
ORDER=('de','de_article','de_plural','lv','level')
def load(f):
    return json.loads(subprocess.check_output(['node','-e',
      "global.window={};const fs=require('fs');let s=fs.readFileSync(process.argv[1],'utf8');const m=s.match(/const (\\w+)\\s*=/);"
      "eval(s.replace(m[0],'global.__X=').replace(/window\\.\\w+\\s*=\\s*\\w+;?/g,''));console.log(JSON.stringify(global.__X))",f]))
def rewrite(path,n_old,fix):
    arr=load(path); s=open(path,encoding='utf8').read()
    first=arr[n_old]['de']; p=s.index('\n  {\n    "de": '+json.dumps(first,ensure_ascii=False)+',')
    q=s.rindex('\n];')
    tail=[]
    for e in arr[n_old:]:
        if e['de'] in DROP: continue
        e=fix(dict(e)); tail.append({k:e[k] for k in ORDER if k in e})
    blk='\n'+',\n'.join('  '+json.dumps(o,ensure_ascii=False,indent=2).replace('\n','\n  ') for o in tail)
    open(path,'w',encoding='utf8').write(s[:p]+blk+s[q:])
    new=load(path); assert new[:n_old]==arr[:n_old], path
    return len(new)
def fix_lv(e):
    for k,v in CH.get(e['de'],{}).items():
        if k=='is': continue
        if v is None: e.pop(k,None)
        else: e[k]=v
    return e
def fix_is(e):
    c=CH.get(e['de'],{}); fix_lvless=dict(c); isv=fix_lvless.pop('is',None); fix_lvless.pop('lv',None)
    for k,v in fix_lvless.items():
        if v is None: e.pop(k,None)
        else: e[k]=v
    if isv: e['lv']=isv
    return e
tot=0
for lv,n in OLD.items():
    a=rewrite(f'data/{lv}.js',n,fix_lv); b=rewrite(f'data/is/{lv}.js',n,fix_is)
    assert a==b; print(lv,n,'+',a-n,'=',a); tot+=a
print('LV kopā A1–B2:',tot)
