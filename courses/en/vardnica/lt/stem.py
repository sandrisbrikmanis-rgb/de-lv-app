import json,re
from ltan import *
W=json.load(open(D+'W.json'));fx=json.load(open(D+'fix.json'))
P=[(' o ui ą u e ai ų ams us ais uose',['as']),(' io iui į iu yje iai ių iams ius iais iuose',['is','ys','iai','ias']),('os ai ą a oje ų oms as omis ose',['a','os']),('ės ei ę e ėje ių ėms es ėmis ėse',['ė','ės']),('os oje ą ai a ų iems iais ojo ajam ąjį uoju ajame ieji ųjų iesiems uosius aisiais uosiuose oji osios ajai ąją ąja ojoje',['as'])]
n=0;miss=[]
for w in {x.lower() for x in W}:
    if look(w) or w in fx or w in HL or len(w)<4:continue
    ok=None
    for pre in ('','ne'):
        z=w[len(pre):] if w.startswith(pre) else None
        if not z:continue
        for es,nom in P:
            for e in es.split():
                if z.endswith(e) and len(z)-len(e)>2:
                    s=z[:-len(e)]
                    for s2 in (s,re.sub('č$','t',s),re.sub('dž$','d',s)):
                        for q in nom:
                            if s2+q in HL:ok=ok or s2+q
    if ok:fx[w]=[ok,'NOUN' if not ok.endswith('iškas') else 'ADJ'];n+=1;miss.append((w,ok))
print(n,miss);json.dump(fx,open(D+'fix.json','w'),ensure_ascii=False)
