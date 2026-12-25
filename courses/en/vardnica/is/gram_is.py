"""Saskaņa: (1) īpašības v./artikulvārds + lietvārds blakus: vai ir kopīgs locījums+skaitlis+dzimte; (2) prievārds + nomena grupa: locījums."""
from isan import *
from binl import look
PC={'frá':'ÞGF','af':'ÞGF','úr':'ÞGF','að':'ÞGF','hjá':'ÞGF','gegn':'ÞGF','um':'ÞF','gegnum':'ÞF','umhverfis':'ÞF','til':'EF','án':'EF','vegna':'EF','milli':'EF','meðal':'EF','innan':'EF','utan':'EF','við':'ÞF ÞGF','með':'ÞF ÞGF','á':'ÞF ÞGF','í':'ÞF ÞGF','eftir':'ÞF ÞGF','fyrir':'ÞF ÞGF','undir':'ÞF ÞGF','yfir':'ÞF ÞGF'}
c={}
KY={'kk':'KK','kvk':'KVK','hk':'HK'}
def ana(w):
    """{('n'|'a', dz, kas, sk)}, citas vārdšķiras karogs"""
    if w in c:return c[w]
    a,b=look(w);N=set();A=set();O=set()
    for m in a or b:
        t=m.mark
        k=re.search(r'(NF|ÞGF|ÞF|EF)(ET|FT)',t)
        if m.ofl in KY and k:N.add((KY[m.ofl],k[1],k[2]))
        elif m.ofl in('lo','fn','to','gr','rt') or (m.ofl=='so' and 'LHÞT' in t):
            z=re.search(r'(KK|KVK|HK)',t)
            if k and z:A.add((z[1],k[1],k[2]))
            elif k and m.ofl=='fn':O.add('pfn')
            else:O.add(m.ofl)
        else:O.add(m.ofl)
    c[w]=(N,A,O);return c[w]
out=[];out2=[];seen=set()
for x in list(istok.cards())+list(istok.lessons()):
    if '*' in x[4] and x[2]=='L':pass
    s=istok.clean(x[4])
    if s in seen:continue
    seen.add(s)
    for seg in re.split(r'[^\w\s’\'-]+|\s[—–-]\s',s):
        ws=seg.split();i=0
        A=[ana(w) for w in ws]
        for i,w in enumerate(ws):
            N_,A_,O_=A[i]
            # adj + noun
            if A_ and not N_ and not O_ and i+1<len(ws):
                N2,A2,O2=A[i+1]
                if N2 and not A2 and not O2 and not (A_&N2):out.append(f"{x[0]}:{x[1]}\t{x[3][:60]}\t{w} {ws[i+1]}\t{x[4][:260]}")
                elif A2 and not N2 and not O2 and not (A_&A2):out.append(f"{x[0]}:{x[1]}\t{x[3][:60]}\t{w} {ws[i+1]} (adj+adj)\t{x[4][:260]}")
            p=PC.get(w.lower())
            if p and i+1<len(ws):
                N2,A2,O2=A[i+1];K={q[1] for q in N2|A2}
                if K and not O2 and not K&set(p.split()):out2.append(f"{x[0]}:{x[1]}\t{x[3][:60]}\t{w} {ws[i+1]}\t{x[4][:260]}")
open(D+'L4-saskana.txt','w').write('\n'.join(out));open(D+'L5-prievardi.txt','w').write('\n'.join(out2));print(len(out),len(out2))
