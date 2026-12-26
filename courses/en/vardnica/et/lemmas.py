"""formas → pamatformas teikuma kontekstā (Vabamorf disambiguate) ; et/LEM.json {lemma:[pos,{forma:[vietas]}]}, et/need.json secība"""
import json,re,collections,sys
import ettok; from estnltk.vabamorf.morf import Vabamorf
V=Vabamorf.instance(); LEM={}; UNK=collections.defaultdict(list); HEAD=[];PH=[]
def ana(s,**k): return V.analyze(re.findall(r"[A-Za-zÀ-ÖØ-öø-ž]+(?:['’-][A-Za-zÀ-ÖØ-öø-ž]+)*|[^\w\s]",s),**k)
def put(t,vieta,head):
    try:R=ana(t,disambiguate=True,guess=False,propername=False)
    except Exception as e:print(e,t);return
    for x in R:
        w=x['text']
        if not re.match(r'[^\W\d]',w):continue
        A=[a for a in x['analysis'] if a['partofspeech']!='Z']
        if not A:
            UNK[w].append(vieta);continue
        for a in A:
            l=a['lemma'];d=LEM.setdefault(l,[a['partofspeech'],{},a['root']]);d[1].setdefault(w,[]).append(vieta)
            if head and l not in HEAD:HEAD.append(l)
seen=set()
for x in list(ettok.cards())+list(ettok.lessons()):
    t=ettok.clean(x[4]);v=f'{x[0]}:{x[1]}'
    if x[2]=='C':
        m,_,e=t.partition(' = ');put(m,v,True);put(e,v,False);ms=re.split('[;,•] ',re.sub(r'\([^)]*\)','',m))
    elif x[2]=='@':put(t,v,True);ms=re.split('[;,•] ',re.sub(r'\([^)]*\)','',t))
    else:put(t,v,False);ms=[]
    for m in ms:
        m=m.strip(' .!?')
        if ' ' in m and len(m.split())<=3:PH.append(m)
json.dump(LEM,open('et/LEM.json','w'),ensure_ascii=False);json.dump(UNK,open('et/UNK.json','w'),ensure_ascii=False)
rest=[l for l in sorted(LEM,key=lambda l:-sum(map(len,LEM[l][1].values()))) if l not in set(HEAD)]
ph=list(dict.fromkeys(PH))
json.dump({'head':HEAD,'rest':rest,'ph':ph},open('et/need.json','w'),ensure_ascii=False)
print('lemmas',len(LEM),'head',len(HEAD),'rest',len(rest),'phrases',len(ph),'unk',len(UNK))
print(ph[:40]);print(list(UNK)[:150])
