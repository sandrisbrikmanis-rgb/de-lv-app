import json,os
ES='/home/claude/repo/courses/es/'
def R(i,es,lv='',ipa=None,**k):
    d={'id':i,'es':es,'lv':lv}
    if ipa: d['ipa']=ipa
    d.update(k); return d
def N(i,lv): return {'id':i,'lv':lv}
def T(i,lv,es,*also):
    d={'id':i,'type':'translate','lv':lv,'es':es}
    if also: d['also']=list(also)
    return d
def G(title,items,gid=None):
    d={'title':title,'items':items} if title else {'items':items}
    if gid: d['id']=gid
    return d
def S(key,title,groups,intro=None):
    d={'key':key,'title':title}
    if intro: d['intro']=intro
    d['groups']=groups; return d
def conj(p,forms,lv,mxlast=None):
    "forms: 6 es forms with pronouns; lv: 6 lv"
    return [R(f'{p}.{n+1}',f,l) for n,(f,l) in enumerate(zip(forms,lv))]
def save(n,lesson,mx):
    json.dump(lesson,open(ES+f'lessons/lv/lesson-{n:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    json.dump(mx,open(ES+f'variants/mx/lessons/lv/lesson-{n:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
def F(i,es,answer): return {'id':i,'type':'fill','es':es,'answer':answer}
PT='Pasaki spāniski. Kartītē pēc tam redzama atbilde.'
import re as _re
def _walk(x):
    if isinstance(x,dict):
        if 'id' in x and ('es' in x or 'lv' in x) and 'sections' not in x: yield x
        for v in x.values(): yield from _walk(v)
    elif isinstance(x,list):
        for v in x: yield from _walk(v)
def autoipa(L,MX):
    "Meksikā th → s izrunā (seseo), ja nav jau dota cita MX izruna"
    for i in _walk(L):
        p=i.get('ipa')
        if p and _re.search('th',p,_re.I):
            o=MX.get(i['id'],{})
            if o is None or 'ipa' in o: continue
            o=dict(o); o['ipa']=p.replace('th','s').replace('TH','S').replace('Th','S'); MX[i['id']]=o
    return MX
