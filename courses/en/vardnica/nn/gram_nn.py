"""Saskaņa: artikuls/vietniekvārds + (īpašības v.) + lietvārds; har + divdabis; modālais/å + nenoteiksme; varianti vienā kartītē."""
from nnan import *
DT={'ein':'m','ei':'f','eit':'n','min':'m','mi':'f','mitt':'n','din':'m','di':'f','ditt':'n','sin':'m','si':'f','sitt':'n','nokon':'m','noka':'f','noko':'n','ingen':'mf','inga':'f','anna':'n','annan':'m','kvar':'mf','kvart':'n','kva':'','denne':'mf','dette':'n','den':'mf','det':'n','vår':'mf','vårt':'n','lita':'f','liten':'m','lite':'n','eiga':'f','eigen':'m','eige':'n'}
def N(w):return {(d,'Sing' if 'Sing' in x[3] else 'Plur','Def' if 'Def' in x[3] else 'Ind') for x in look(w) if x[1]=='NOUN' for d in x[2]}
def A(w):
    o=set()
    for x in look(w):
        t=x[3]
        if x[1]=='ADJ' or 'Adj' in t:o.add(('Plur' if 'Plur' in t else 'Def' if 'Def' in t else 'n' if 'Neuter' in t else 'mf' if t and 'Ind' in t else 'x' ))
    return o
def V(w):return [x[3] for x in look(w) if x[1]=='VERB']
P=lambda w:{x[1] for x in look(w)}
out=[];o5=[];o6=[];seen=set();var=collections.defaultdict(lambda:collections.defaultdict(set))
MOD=set('kan kunne skal skulle vil ville må måtte bør burde'.split())
for x in list(nntok.cards())+list(nntok.lessons()):
    s=nntok.clean(x[4])
    if (x[3],s) in seen:continue
    seen.add((x[3],s));card=(x[0].replace('us-',''),x[3])
    for w in WR.findall(s):
        for i in ids(w)[:1]:
            if len(ids(w))==1 and len({r[0] for r in AR[i]})>1:
                ls=frozenset(r[0] for r in look(w))
                if x[2]!='L':var[card][i].add((ls,w.lower()))
    for seg in re.split(r'[^\w\s’\'-]+|\s[—–-]\s',s):
        ws=seg.split();lo=[w.lower() for w in ws]
        for i,w in enumerate(lo):
            t=f"{x[0]}:{x[1]}\t{x[3][:50]}\t%s\t{x[4][:240]}"
            if w in DT and DT[w] and i+1<len(lo):
                j=i+1;adj=[]
                while j<len(lo) and j<i+4 and A(lo[j]) and not N(lo[j]) :adj.append(lo[j]);j+=1
                if j<len(lo) and N(lo[j]) and (P(lo[j])=={'NOUN'} or adj):
                    n=N(lo[j]);sg={a[0] for a in n if a[1]=='Sing'}
                    if not sg&set(DT[w]):out.append(t%(' '.join(ws[i:j+1])+f' [{"".join(sorted(sg)) or "tikai dsk"}]'))
                    d='Def' if w in('den','det','denne','dette') else 'Ind'
                    if P(lo[j])=={'NOUN'} and not any(a[1]=='Sing' and a[2]==d for a in n):out.append(t%(' '.join(ws[i:j+1])+f' [forma: vajag {d}]'))
                    for a in adj:
                        k=A(a);need='Def' if d=='Def' or w in('min','mi','mitt','din','di','ditt','sin','si','sitt','vår','vårt') else ('n' if DT[w]=='n' else 'mf')
                        if 'x' not in k and need not in k:out.append(t%(' '.join(ws[i:j+1])+f' [īp.v. {a}: vajag {need}, ir {sorted(k)}]'))
            if w in('dei','desse','mine','dine','sine','våre','mange','nokre','fleire','alle','to','tre','fire','fem','få') and i+1<len(lo):
                j=i+1;adj=[]
                while j<len(lo) and j<i+4 and A(lo[j]) and not N(lo[j]):adj.append(lo[j]);j+=1
                if j<len(lo) and P(lo[j])=={'NOUN'}:
                    n=N(lo[j])
                    if not any(a[1]=='Plur' for a in n):out.append(t%(' '.join(ws[i:j+1])+' [vajag dsk]'))
                    elif w in('dei','desse') and not any(a[1]=='Plur' and a[2]=='Def' for a in n) :out.append(t%(' '.join(ws[i:j+1])+' [vajag not. dsk]'))
                    for a in adj:
                        if not A(a)&{'Plur','x'}:out.append(t%(' '.join(ws[i:j+1])+f' [īp.v. {a} dsk]'))
            if w in('har','hadde','ha') and i+1<len(lo):
                j=i+1
                while j<len(lo) and lo[j] in('ikkje','alltid','aldri','allereie','nettopp','eg','du','han','ho','vi','de','dei','det','akkurat','nett','no','berre','også','alt','ofte','lenge','enno','nå','ein'):j+=1
                if j<len(lo) and P(lo[j])=={'VERB'} and not any('<PerfPart>' in z for z in V(lo[j])):o5.append(t%' '.join(ws[i:j+1]))
            if (w in MOD or w=='å') and i+1<len(lo):
                j=i+1
                while w!='å' and j<len(lo) and lo[j] in('ikkje','alltid','aldri','eg','du','han','ho','vi','de','dei','det','ein','berre','også','gjerne','no','nå','me','ofte','lett','heller'):j+=1
                if j<len(lo) and P(lo[j])=={'VERB'} and not any('Inf' in z for z in V(lo[j])):o5.append(t%' '.join(ws[i:j+1]))
            if w in('er','var','blir','vart','blei','vere','verte','bli') and 0<i<len(lo)-1:
                # predikāts: noteikts lietvārds pirms er
                j=i+1
                while j<len(lo) and lo[j] in('ikkje','veldig','svært','altfor','ganske','heilt','for','så','alltid','no','nå','meir','litt','berre','mykje','kjempe','også','ofte','enno','framleis'):j+=1
                n={(a[0],a[1]) for a in N(lo[i-1]) if a[2]=='Def'}
                if n and P(lo[i-1])=={'NOUN'} and j<len(lo):
                    k=A(lo[j]);nd={'Plur' if a[1]=='Plur' else 'n' if a[0]=='n' else 'mf' for a in n}
                    if k and P(lo[j])<={'ADJ','VERB'} and 'x' not in k and not nd&k and not(j+1<len(lo) and N(lo[j+1])) and not any('<PerfPart>' in z and 'Adj' not in z for z in V(lo[j])) and not any(set(z)&{'Pres','Past'} for z in V(lo[j])):o6.append(t%' '.join(ws[max(0,i-2):j+1]))
for f,o in(('L5-saskana',out),('L5b-verbi',o5),('L6-predikats',o6)):
    o=list(dict.fromkeys(o));open(D+f+'.txt','w').write('\n'.join(o));print(f,len(o))
o7=[]
for c,z in var.items():
    for i,s in z.items():
        S=[a for a,_ in s]
        if len(S)>1 and not frozenset.intersection(*S):o7.append(f"{c[0]}\t{c[1]}\t{' / '.join(sorted({w for _,w in s}))}\t{sorted({y for a in S for y in a})}")
open(D+'L7-varianti.txt','w').write('\n'.join(o7));print('L7',len(o7))
