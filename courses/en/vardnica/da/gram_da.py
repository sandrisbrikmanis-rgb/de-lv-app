"""Likumu pārbaude PIRMS palīgiem: dzimte/artikuls, īpašības vārds, skaitlis, at/modāls + nenoteiksme, har/er + divdabis, komati, nutids-r"""
import re,sys,collections
import datok
from dkan import *
from lem_da import best,FQ
T=[(f'{x[0]}:{x[1]} {x[2]}',x[3],x[4]) for x in list(datok.cards())+list(datok.lessons())]
C=collections.defaultdict(list)
def AN(w):return [a for a in an(w) if a[3] in 'NKEU'] or ([a for a in an(dalas(w)[-1])] if dalas(w) else [])
P=lambda w:{a[1] for a in AN(w)}
FW=set('i på om for til af med en et den det de der som eller og ud op ned ind her os mig dig sig er var har lide ret side før efter over under ved fra men man vi han hun du jeg fri sent nok lige så meget mere mest kan hvor at det rejse før selv alt godt anden andet andre første anden tredje to tre lang fire selv kun mod uden hele når færdigt helt sidste ligesom orlov samme næste få her'.split())
def Nn(w):
    o=set()
    if w in FW and w not in('ret','side','rejse','orlov'):return o
    for a in AN(w):
        if a[1]=='N' and not a[2].endswith('sms') and not a[2].endswith('gen'):
            g=a[2].split('.');o.add(('fk' if 'fk' in g else 'itk' if 'itk' in g else '?','sg' if 'sg' in g else 'pl','b' if g[-1]=='best' or 'best' in g else 'u'))
    return o
def Ad(w):
    o=set()
    for a in AN(w):
        g=a[2]
        if a[1]=='A':
            if g=='adj.sg.ubest.fk':o.add('fk')
            elif g=='adj.sg.ubest.itk':o.add('itk')
            elif g=='adj.pl':o|={'pl'}
            elif g=='adj.sg.best':o.add('b')
            elif 'kompar' in g or 'superl' in g:o.add('x')
        if a[1]=='V' and 'part' in g:
            if g.endswith('sg.fk'):o.add('fk')
            elif g.endswith('sg.itk'):o.add('itk')
            elif g.endswith('best'):o.add('b')
            elif g.endswith('pl'):o.add('pl')
            elif 'præs' in g:o.add('x')
        if a[1]=='M':o.add('x')
    return o
def Vb(w):return {a[2] for a in AN(w) if a[1]=='V'}
DET={'en':('fk','u'),'et':('itk','u'),'den':('fk','u'),'det':('itk','u'),'denne':('fk','u'),'dette':('itk','u'),'min':('fk','u'),'mit':('itk','u'),'din':('fk','u'),'dit':('itk','u'),'sin':('fk','u'),'sit':('itk','u'),'nogen':('fk','u'),'noget':('itk','u'),'ingen':('fk','u'),'intet':('itk','u'),'anden':('fk','u'),'andet':('itk','u'),'hver':('fk','u'),'hvert':('itk','u'),'hvilken':('fk','u'),'hvilket':('itk','u'),'vores':(None,'u'),'hans':(None,'u'),'hendes':(None,'u'),'jeres':(None,'u'),'deres':(None,'u'),'én':('fk','u'),'ét':('itk','u')}
PLD=set('de disse mine dine sine mange få flere to tre fire fem seks syv otte ni ti alle nogle begge hvilke tyve hundrede'.split())
MOD=set('kan kunne skal skulle vil ville må måtte bør burde gider gad tør turde lad'.split())
MID=set('ikke jeg du han hun vi i de det den man aldrig altid også bare gerne nok lige kun så da nu her der ofte snart måske straks selv sikkert stadig endnu heller dig mig os sig jo vel først hellere godt helt næsten allerede virkelig tit let'.split())
HM=MID|{'lige','netop','været'}
for v,en,s in T:
    s=re.sub(r'\{[^}]*\}',' ',s);s=re.sub(r'\*[^*]*\*',' § ',s).replace('_','')
    s=re.sub(r'\([^)]*\)',lambda m:' ( '+m[0][1:-1]+' ) ',s)
    tk=re.findall(r"[\wæøåÆØÅéÉ-]+|[^\w\s]",s);lw=[t.lower() for t in tk]
    for i,w in enumerate(lw):
        ctx=' '.join(tk[max(0,i-3):i+7])
        def add(k,j):C[k].append((v,en,' '.join(tk[i:j+1]),ctx))
        nx=lw[i+1] if i+1<len(lw) else ''
        if w in DET and nx and re.match(r'\w',nx) and not (w in('det','den','dette','anden','andet','noget','nogen','ingen') and i and lw[i-1] in('er','var','bliver','blev','havde','har','have','havde','gør','hedder','betyder','kan','skal','vil','må','får','fik','gik','går','kommer','tager','tog')):
            g,d=DET[w];j=i+1;adj=[]
            if w in('den','det') and nx in('her','der'):j+=1
            while j<len(lw) and j<i+5 and (Ad(lw[j]) or lw[j] in('meget','lidt','ret','mere','mest','så','helt','og')) and not (Nn(lw[j]) and not(j+1<len(lw) and Nn(lw[j+1]))):
                if Ad(lw[j]) and lw[j] not in('meget','lidt','ret','mere','mest','helt'):adj.append(lw[j])
                j+=1
            if j<len(lw) and Nn(lw[j]) and (P(lw[j])<={'N'} or adj or w in('en','et','min','mit','din','dit')):
                n=Nn(lw[j]);sg=[x for x in n if x[1]=='sg' and x[2]=='u']
                if g and not any(x[0] in(g,'?') for x in sg) and not(w in('ingen','nogen') and any(x[1]=='pl' for x in n)):add('1 dzimte/forma ',j)
                if not g and not any(x[2]=='u' for x in n):add('1 dzimte/forma ',j)
                gg={x[0] for x in sg};B=w in('den','det','denne','dette','min','mit','din','dit','sin','sit','vores','hans','hendes','jeres','deres')
                for a in adj:
                    k=Ad(a)
                    if 'x' in k:continue
                    if B and 'b' not in k and 'pl' not in k:add('2 īp.v. noteikta ',j)
                    if not B and g and g not in k:add('2 īp.v. dzimte ',j)
        if w in PLD and w not in('få',) and nx:
            j=i+1;adj=[]
            while j<len(lw) and j<i+4 and Ad(lw[j]) and not Nn(lw[j]):adj.append(lw[j]);j+=1
            if j<len(lw) and P(lw[j])=={'N'}:
                if not any(x[1]=='pl' for x in Nn(lw[j])) :add('3 daudzskaitlis ',j)
                elif not any(x[1]=='pl' and x[2]=='u' for x in Nn(lw[j])) and w not in('alle','begge'):add('3 daudzskaitlis u ',j)
                for a in adj:
                    if not Ad(a)&{'pl','x'}:add('2 īp.v. dsk ',j)
        if w=='at' and nx and Vb(nx) and P(nx)=={'V'} and not any('inf' in g for g in Vb(nx)):add('4 at + nenoteiksme ',i+1)
        if w in MOD:
            j=i+1
            while j<len(lw) and lw[j] in MID:j+=1
            if j<len(lw) and P(lw[j])=={'V'} and not any('inf' in g for g in Vb(lw[j])):add('4 modālais ',j)
        if w in('har','havde','have','er','var','bliver','blev','blive','blevet','få','fik','får'):
            j=i+1
            while j<len(lw) and lw[j] in HM:j+=1
            if j<len(lw) and P(lw[j])=={'V'} and not any('perf' in g or 'præs.part' in g for g in Vb(lw[j])):add('5 divdabis '+('har' if w[0]=='h' else 'er'),j)
        if w in('jeg','du','han','hun','vi','man') and not(set(lw[max(0,i-2):i])&(MOD|{'lade','at'})) and nx and P(nx)=={'V'} and not any(q in g for g in Vb(nx) for q in('præs.akt','præs.pass','præt','perf.part')):add('6 persona + '+'forma ',i+1)
        if w in('er','bliver','var','blev') and i>0 and nx:
            j=i+1
            while j<len(lw) and lw[j] in('ikke','meget','så','for','ret','helt','altid','også','lidt','ofte','stadig','virkelig','ganske','nu','alt'):j+=1
            pv=lw[i-1];n=Nn(pv);b=[x for x in n if x[2]=='b']
            if j<len(lw) and P(lw[j])<={'A','V'} and Ad(lw[j]) and 'x' not in Ad(lw[j]) and (b or pv in('det','de','vi','den','jeg','han','hun')) and not (j+1<len(lw) and (Nn(lw[j+1]) or Ad(lw[j+1])))and not any('præs' in g or 'præt' in g for g in Vb(lw[j])):
                need={'pl' if x[1]=='pl' else x[0] for x in b} if b else {{'det':'itk','de':'pl','vi':'pl','den':'fk','jeg':'fk','han':'fk','hun':'fk'}[pv]}
                if not need&Ad(lw[j]) and not (Vb(lw[j])&{'vb.perf.part'}):add('7 predikāts ',j)
        if w==',' and nx in('at','der','som','hvis','fordi','når','hvor','hvad','hvem','hvornår','hvordan','hvorfor','selvom','så','mens','inden','før','om','da','siden','indtil','hvilket','medmindre','end'):C['8 komats '+nx].append((v,en,'',' '.join(tk[max(0,i-9):i+8])))
if __name__=='__main__':
    for k,v in sorted(C.items()):
        print('##',k,len(v))
        if len(sys.argv)>1 and re.match(sys.argv[1],k):
            for x in v:print('  ',x[0],f'[{x[1][:14]}]',x[2],'|',x[3])
