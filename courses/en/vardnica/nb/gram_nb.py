"""Likumu pārbaude PIRMS palīgiem (bokmål): dzimte/artikuls, īpašības vārds, dubultā noteiktība, skaitlis, å / modāls + nenoteiksme, har/er + divdabis, predikāts, komati"""
import re,sys,collections
import nbtok
from nkan import *
T=[(f'{x[0]}:{x[1]} {x[2]}',x[3],x[4]) for x in list(nbtok.cards())+list(nbtok.lessons())]
C=collections.defaultdict(list)
@functools.lru_cache(None)
def AN(w):return an(w) or (an(dalas(w)[-1]) if dalas(w) else [])
P=lambda w:{a[1] for a in AN(w)}
FW=set('i på om for til av med en ei et den det de der som eller og ut opp ned inn her oss meg deg seg er var har side før etter over under ved fra men man vi han hun du jeg nok like så mye mer mest kan hvor at det selv alt godt annen annet andre første to tre lang fire kun mot uten hele når siste som samme neste få ta se si be gå stå bo tro ha være bli gi ser blir hos da enn bare litt noe noen ingen alle hver hvert vil skal må bør'.split())
def Nn(w):
    o=set()
    if w in FW and w not in('side',):return o
    for a in AN(w):
        if a[1]=='N' and not a[2].endswith('gen'):
            g=a[2].split('.');o.add((g[1],g[2],'b' if g[3]=='best' else 'u'))
    return o
def Ad(w):
    o=set()
    for a in AN(w):
        g=a[2]
        if a[1]=='A' or g.startswith('vb.part'):
            k=g.split('.')[-1]
            if 'kompar' in g or 'superl' in g or k=='præs':o.add('x')
            elif k=='mf':o|={'m','f'}
            elif k in 'mfn':o.add(k)
            elif k=='pl':o.add('pl')
            elif k=='best':o.add('b')
        if a[1]=='M':o.add('x')
    return o
Vb=lambda w:{a[2] for a in AN(w) if a[1]=='V'}
IND={'en':'m','ei':'f','et':'n','én':'m','ett':'n','noen':'m','noe':'n','ingen':'m','intet':'n','hver':'m','hvert':'n','hvilken':'m','hvilket':'n','annen':'m','annet':'n','enhver':'m','ethvert':'n'}
DEF={'den':'mf','det':'n','denne':'mf','dette':'n'}
POS={'min':'m','mi':'f','mitt':'n','din':'m','di':'f','ditt':'n','sin':'m','si':'f','sitt':'n','vår':'m','vårt':'n','hans':'','hennes':'','deres':'','dens':'','dets':''}
PLD=set('de disse mine dine sine våre mange få flere to tre fire fem seks sju åtte ni ti alle noen begge hvilke tjue hundre'.split())
MOD=set('kan kunne skal skulle vil ville må måtte bør burde tør'.split())
MID=set('ikke jeg du han hun vi dere de det den man aldri alltid også bare gjerne nok like kun så da nå her der ofte snart kanskje straks selv sikkert fortsatt ennå heller deg meg oss seg jo vel først heller godt helt nesten allerede virkelig bedre fort'.split())
HM=MID|{'nettopp','vært','blitt'}
AV=set('ikke veldig svært så for ganske helt alltid også litt ofte fortsatt virkelig nå alt mer allerede igjen særlig fryktelig utrolig like bare'.split())
def norm_(s):
    s=re.sub(r'\{[^}]*\}',' ',s);s=re.sub(r'\*[^*]*\*',' § ',s).replace('_','');return re.sub(r'\([^)]*\)',lambda m:' ( '+m[0][1:-1]+' ) ',s)
for v,en,s in T:
    tk=re.findall(r"[\wæøåÆØÅéÉ-]+|[^\w\s]",norm_(s));lw=[t.lower() for t in tk]
    for i,w in enumerate(lw):
        ctx=' '.join(tk[max(0,i-3):i+8])
        def add(k,j):C[k].append((v,en,' '.join(tk[i:j+1]),ctx))
        nx=lw[i+1] if i+1<len(lw) else ''
        pv=lw[i-1] if i else ''
        if (w in IND or w in DEF or w in POS or w in PLD) and nx and re.match(r'\w',nx):
            j=i+1;adj=[]
            while j<len(lw) and j<i+5 and not(lw[j] in IND or lw[j] in PLD) and not(w in('de','det','den','dette','disse','noen','alle') and Vb(lw[j])&{'vb.præt','vb.præs'}) and (lw[j] in AV or lw[j] in('og','lille','egen','eget','egne','små') or Ad(lw[j])) and not(Nn(lw[j]) and not(j+1<len(lw) and Nn(lw[j+1]) and Ad(lw[j]))):
                if Ad(lw[j]) and lw[j] not in AV:adj.append(lw[j])
                j+=1
            if j<len(lw) and Nn(lw[j]) and P(lw[j])<=({'N','V'} if adj else {'N'}) and not (w in DEF and pv in('er','var','blir','ble','har','hadde','gjør','heter','betyr','kan','får','fikk') and not adj):
                n=Nn(lw[j]);W=lw[j]
                if w in IND:
                    g=IND[w];sg={x[0] for x in n if x[1]=='sg' and x[2]=='u'}
                    if w in('noen','ingen','noe') :
                        if not any(x[2]=='u' for x in n):add('1 noen/ingen ',j)
                    elif g not in sg and 'x' not in sg:add('1 dzimte ',j)
                    for a in adj:
                        k=Ad(a)
                        if 'x' not in k and g not in k and not(w in('noen','ingen','noe')):add('2 īp.v. dzimte ',j)
                elif w in DEF:
                    if not any(x[1]=='sg' and x[2]=='b' and x[0] in DEF[w] for x in n) and not any(x[0]=='x' for x in n):add('3 dubultā noteiktība ',j)
                    for a in adj:
                        if not Ad(a)&{'b','x'}:add('2 īp.v. noteikta ',j)
                elif w in POS:
                    g=POS[w]
                    if not any(x[2]=='u' and (not g or x[1]=='sg' and x[0]==g or x[0]=='x') for x in n):add('1 dzimte piederība ',j)
                    for a in adj:
                        if not Ad(a)&{'b','x','pl'}:add('2 īp.v. noteikta ',j)
                else:
                    q='b' if w in('de','disse') or (w=='alle' and 0) else 'u'
                    if not any(x[1]=='pl' and (x[2]==q or w in('alle','begge')) for x in n) and not any(x[0]=='x' for x in n):add('4 daudzskaitlis '+('b' if q=='b' else 'u'),j)
                    for a in adj:
                        if not Ad(a)&{'pl','x'}:add('2 īp.v. dsk ',j)
        # lietvārds noteiktā + piederība (boka mi)
        if w in('min','mi','mitt','mine','din','di','ditt','dine','sin','si','sitt','sine','vår','vårt','våre') and pv and P(pv)=={'N'} and any(x[2]=='b' for x in Nn(pv)):
            g={'min':'m','din':'m','sin':'m','vår':'mf','mi':'f','di':'f','si':'f','mitt':'n','ditt':'n','sitt':'n','vårt':'n'}.get(w,'pl')
            if not any(x[2]=='b' and (x[1]=='pl' if g=='pl' else x[1]=='sg' and x[0] in g) for x in Nn(pv)):C['1 aizliktā piederība'].append((v,en,pv+' '+w,ctx))
        if w=='å' and nx and Vb(nx) and not any(q in('vb.inf','vb.pass','vb.ubøy') for q in Vb(nx)):add('5 å + nenoteiksme ',i+1)
        if w=='å' and nx and not Vb(nx) and re.match(r'\w',nx) and nx not in MID|{'ha'}:add('5 å + ne darb.v. ',i+1)
        if w=='og' and nx and Vb(nx)=={'vb.inf'} and P(nx)=={'V'} and pv and not any('inf' in g for q in lw[max(0,i-7):i] for g in Vb(q)):add('5 og/å ',i+1)
        if w in MOD:
            j=i+1
            while j<len(lw) and lw[j] in MID:j+=1
            if j<len(lw) and P(lw[j])=={'V'} and not any(g in('vb.inf','vb.pass','vb.ubøy') for g in Vb(lw[j])):add('5 modālais ',j)
        if w in('har','hadde','ha'):
            j=i+1
            while j<len(lw) and lw[j] in HM:j+=1
            if j<len(lw) and P(lw[j])=={'V'} and not any('perf' in g or 'part' in g for g in Vb(lw[j])):add('6 divdabis har',j)
        if w in('er','var','blir','ble','bli','blitt','få','får','fikk'):
            j=i+1
            while j<len(lw) and lw[j] in HM:j+=1
            if j<len(lw) and P(lw[j])=={'V'} and not any('part' in g for g in Vb(lw[j])):add('6 divdabis er',j)
        if w in('jeg','du','han','hun','vi','man','dere') and not(set(lw[max(0,i-2):i])&(MOD|{'la','lar','lot','å'})) and nx and P(nx)=={'V'} and not Vb(nx)&{'vb.præs','vb.præt','vb.perf.part'} :add('7 persona + forma ',i+1)
        if w==',' and nx in('at','der','som','hvis','fordi','når','hvor','hva','hvem','hvordan','hvorfor','mens','innen','før','om','da','siden','inntil','med','enn','så','og','eller') or (w==',' and lw[i+1:i+3]==['selv','om']):C['8 komats '+nx].append((v,en,'',' '.join(tk[max(0,i-9):i+8])))
    # predikāts
    z=norm_(s).split(' = ',1)[-1] if v[-1]=='C' else norm_(s)
    for m in re.finditer(r"(?:^|[.!?—:«] ?|, (?:men|og|når|fordi|hvis)? ?)([A-ZÆØÅa-zæøå]+(?: [a-zæøåé]+){0,3}) (er|var|blir|ble|virker|ser|føles) (?:(?:"+'|'.join(AV)+r") )*([a-zæøåé]+)(?: ut)?(?=[ .,!?;:»)]|$)",z):
        w=m[1].lower().split();a=m[3].lower();k=Ad(a)
        if not k or 'x' in k or not P(a)<={'A','V','R'} or any('præs' in g or g=='vb.præt' for g in Vb(a)) and 'part' not in ' '.join(Vb(a)):continue
        if any(t in('i','på','fra','til','av','om','med','for','og','er') for t in w):continue
        ns=[Nn(t) for t in w if Nn(t) and P(t)<={'N','V'}]
        if ns:need={'pl' if x[1]=='pl' else x[0] for x in ns[0]}
        elif w[-1] in('det','dette','alt','den','de','vi','jeg','han','hun','disse'):need={'det':{'n'},'dette':{'n'},'alt':{'n'},'de':{'pl'},'vi':{'pl'},'disse':{'pl'}}.get(w[-1],{'m'})
        else:continue
        rest=(z[m.end():].strip().split(' ') or [''])[0].lower()
        if not need&k and 'x' not in need and P(rest)!={'N'}:C['9 predikāts'].append((v,en,m[0].strip(),z[m.start():m.end()+30]))
if __name__=='__main__':
    for k,v in sorted(C.items()):
        print('##',k,len(v))
        if len(sys.argv)>1 and re.match(sys.argv[1],k):
            for x in v:print('  ',x[0],f'[{x[1][:14]}]',x[2],'|',x[3])
