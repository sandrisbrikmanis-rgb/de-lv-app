"""Likumu pārbaude PIRMS palīgiem: saskaņa, skaitļa vārds + partitīvs, īpašuma galotne, persona, komati, noliegums"""
import re,sys,collections
import fitok
from voi import an
T=[(f'{x[0]}:{x[1]} {x[2]}',x[3],x[4]) for x in list(fitok.cards())+list(fitok.lessons())]
C=collections.defaultdict(list)
CASES='nimento omanto osanto olento tulento kohdanto sisaolento sisaeronto sisatulento ulkoolento ulkoeronto ulkotulento vajanto seuranto keinonto kerrontosti'.split()
def cn(w,K):
    o=set()
    for l,k,t,p in an(w):
        if k in K:
            for c in CASES:
                if c in t.split():
                    n='pl' if 'plural' in t.split() else 'sg'
                    o.add((c,n))
    return o
NUM={'kaksi','kolme','neljä','viisi','kuusi','seitsemän','kahdeksan','yhdeksän','kymmenen','kaksikymmentä','sata','tuhat','puoli','pari','monta','muutama'} - {'muutama'}
MANA={'minun':'1s','sinun':'2s','hänen':'3','heidän':'3','meidän':'1p','teidän':'2p'}
PV={'minä':('1','singular'),'sinä':('2','singular'),'hän':('3','singular'),'me':('1','plural'),'te':('2','plural'),'he':('3','plural')}
for v,en,s in T:
    s0=s;s=re.sub(r'\{[^}]*\}',' ',s);s=re.sub(r'\*[^*]*\*',' § ',s).replace('_','')
    tk=re.findall(r"[\wäöåÄÖÅšž-]+|[^\w\s]",s);lw=[t.lower() for t in tk]
    for i in range(len(tk)-1):
        a,b=tk[i],tk[i+1];la,lb=lw[i],lw[i+1]
        if not re.match(r'\w',b):continue
        ka=cn(a,('A','NA','P','M'));kb=cn(b,('N','NA','Np'))
        ctx=' '.join(tk[max(0,i-3):i+5])
        A_=an(a)
        if ka and kb and A_ and A_[0][1] in('A','NA') and not (ka&kb) and not any(x[1] in('V','R','S') for x in an(b)) :
            if not ({('nimento','sg')}==ka and 0):C['1 saskaņa '].append((v,en,f'{a} {b}',ctx))
        if la in NUM and kb and ('osanto','sg') not in kb and not any(x[1] in 'VRS' for x in an(b)):C['2 skaitlis+part'].append((v,en,f'{a} {b}',ctx))
        if la in MANA:
            nn=[j for j in range(i+1,min(i+5,len(tk))) if cn(tk[j],('N',))]
            if nn:
                j=nn[0]
                if not any(re.search(r'\b(1s|2s|3|1p|2p)\b',x[2]) for x in an(tk[j]) if x[1] in('N','NA')):C['3 īpašuma galotne'].append((v,en,f'{a} … {tk[j]}',' '.join(tk[max(0,i-3):j+3])))
        if la in PV:
            for j in range(i+1,min(i+3,len(tk))):
                VV=[x for x in an(tk[j]) if x[1]=='V' and re.search(r'indicative|conditional|imperative',x[2])]
                if VV and VV==[x for x in an(tk[j])]:
                    if not any(PV[la][0] in x[2].split() and PV[la][1] in x[2].split() or 'passive' in x[2] or not re.search(r'\b[123]\b',x[2]) for x in VV):C['4 persona'].append((v,en,f'{a} {tk[j]}',ctx))
                    break
        if lb in('että','jotta','koska','jos','joka','jonka','jota','jossa','josta','johon','jolla','jolle','jolta','jotka','joiden','joita','joissa','kun','ettei','ettet','etten','mikä','mitä','missä','milloin','miksi','miten','vaikka','kuinka','kenen','kenelle') and re.match(r'\w',a) and la not in('ja','tai','sekä','mutta','eli','vaan','kuin','niin','siitä','siis','vain','ikään','sitten','silloin','eikä','jopa','myös','ei','vaikka','kun','ennen','samalla','aina','heti') and i>0:
            C['5 komats '+lb].append((v,en,f'{a} {b}',ctx))
        if la in('ennen','ikään') and 0:pass
if __name__=='__main__':
    for k,v in sorted(C.items()):
        print('##',k,len(v))
        if len(sys.argv)>1 and k.startswith(sys.argv[1]):
            for x in v:print('  ',x[0],f'[{x[1][:18]}]',x[2],'|',x[3])
