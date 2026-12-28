"""Ieliek izvērtētos LABOT spriedumus: $W/<l>/claude.txt (paliek arī pēc lang_merge 3) un labojumi.tsv caur lang_build"""
import sys,os,json; sys.path.insert(0,'/home/claude/w/net'); from lapas import *
NO={'cs':['b2:1640'],'es':['b2:1417','b1:1510'],'it':['b1:669'],'sk':['b1:2854','b2:470','b2:2130'],'sl':['b2:2644'],'tr':['b1:3699','b2:2398','c1:227']}
OWN={'de':{'c1:181':'vollzeitbeschäftigt • vollbeschäftigt'},'ro':{'a1:168':'lingură (15 ml)'},'sv':{'b1:450':'redovisningsekonom • bokförare'},'tr':{'b1:2886':'ova'}}
for l in sys.argv[1:]:
    A={x.split('|')[0]:x.rstrip('\n').split('|',3) for x in open(f'{W}net/{l}/spriedumi.txt',encoding='utf8') if x.strip()} if os.path.exists(f'{W}net/{l}/spriedumi.txt') else {}
    V={r[0]:r for r in rd(E+l+'/vardi.tsv')}; ci=GL[0].index('de_gl' if l=='de' else l); B={r[0]:r[ci] for r in GL[1:]}
    p=E+l+'/labojumi.tsv'; R=[x.rstrip('\n').split('\t') for x in open(p,encoding='utf8')]; I={r[0]:r for r in R}; n=0; o=[]
    do={i:(OWN.get(l,{}).get(i,a[2]),a[3]) for i,a in A.items() if a[1]=='LABOT' and i not in NO.get(l,[])}
    for i,g in OWN.get(l,{}).items(): do.setdefault(i,(g,'vārdnīcas foto: revisor = auditor' if l=='sv' else 'internets'))
    for i,(g,src) in do.items():
        g=g.strip(); assert i in V and g,(l,i)
        if g==V[i][4]: continue
        why='internets: '+src.replace('\t',' ')[:300]; n+=1; o.append(f'{i}|{g}|P|{why}')
        if g==B[i]:
            if i in I: R.remove(I[i])
        elif i in I: I[i][1:]=[g,'P',why]
        else: R.append([i,g,'P',why])
    open(p,'w',encoding='utf8').write('\n'.join('\t'.join(r) for r in R)+'\n')
    if o: open(f'{W}{l}/claude.txt','a',encoding='utf8').write('\n'+'\n'.join(o)+'\n')
    print(l,'ielikti',n,end='; ')
