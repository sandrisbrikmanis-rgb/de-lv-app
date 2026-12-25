from gram_is import *
o=[];seen=set();VB={'er','eru','var','voru','verður','urðu','varð'}
AV={'mjög','svo','of','alveg','ekki','orðin','alltaf','enn','nú','yfirleitt','oft','frekar','þegar','nýi','afar','líka','dálítið','aðeins','allt'}
for x in list(istok.cards())+list(istok.lessons()):
    s=istok.clean(x[4])
    if s in seen:continue
    seen.add(s)
    for seg in re.split(r'[^\w\s’\'-]+|\s[—–-]\s',s):
        ws=seg.split();A=[ana(w) for w in ws]
        for i,w in enumerate(ws):
            if w.lower() in VB and 0<i:
                N1,A1,O1=A[i-1]
                nf={(d,s2) for d,k,s2 in N1 if k=='NF'}
                if not N1 or not nf:continue
                j=i+1
                while j<len(ws) and ws[j].lower() in AV:j+=1
                if j>=len(ws):continue
                N2,A2,O2=A[j]
                if A2 and not N2 and not O2:
                    n2={(d,s2) for d,k,s2 in A2 if k=='NF'}
                    if n2 and not n2&nf and (j+1>=len(ws) or not A[j+1][0]):o.append(f"{x[0]}:{x[1]}\t{x[3][:50]}\t{' '.join(ws[max(0,i-3):j+1])}\t{x[4][:230]}")
open(D+'L6-predikats.txt','w').write('\n'.join(o));print(len(o));print('\n'.join(o)[:9000])
