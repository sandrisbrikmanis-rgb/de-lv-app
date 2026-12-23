"""Kartītes no teksta (*zils* _violets_) uz JSON ar sectionAccents.
python3 tools/build_nozimes.py cards/nozimes/txt/paraugs.txt cards/nozimes/lv/paraugs.json"""
import re,sys,json
def acc(s):
    d={}
    b=re.findall(r'\*([^*]+)\*',s);p=re.findall(r'_([^_]+)_',s)
    if b:d['blue']=list(dict.fromkeys(b))
    if p:d['purple']=list(dict.fromkeys(p))
    t=re.sub(r'[*_]','',s);assert all(x in t for v in d.values() for x in v),s
    return t,d
out=[]
for bl in re.split(r'(?m)^@ ',open(sys.argv[1]).read())[1:]:
    L=[l for l in bl.strip().split('\n') if l];en,i,lev,tr,fo=[x.strip() for x in L[0].split('|')]
    c=dict(id=i,level=lev,es=en,type='POLY',translation=tr,forms=fo.split(', '),explanation=[],examples=[],comparison=[],tip=[],important=[],check='')
    a=dict(explanation=[],examples=[],comparison=[],tip=[],important=[])
    for l in L[1:]:
        k,s=l[0],l[2:]
        if k in'XTI':
            n={'X':'explanation','T':'tip','I':'important'}[k];t,d=acc(s);c[n].append(t);a[n].append(d)
        elif k=='E':
            x,y=s.split(' = ');t,d=acc(x);u,e=acc(y);assert d and e,('piemērā trūkst izcēluma',l)
            c['examples'].append({'es':t,'lv':u});a['examples'].append({'es':d,'lv':e})
        elif k=='K':c['check']=s.strip()
        elif k=='C':
            w,m,x=s.split(' = ');assert ' – ' in x
            c['comparison'].append(dict(word=w,meaning=m,example=x))
            a['comparison'].append({'word':{'green':[w]},'meaning':{'purple':re.split(r'; ',m)}})
    n=[len(c[k]) for k in('explanation','examples','comparison','tip','important')];assert n==[3,5,3,2,2],(en,n)
    assert c['explanation'][0].startswith('Galvenā doma:')
    txt=json.dumps(c,ensure_ascii=False).lower()
    for f in c['forms']:
        if txt.count(f.lower())<2:print('forma nav tekstā:',en,f)
    c['sectionAccents']=a;out.append(c)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1);print(len(out),'kartītes')
