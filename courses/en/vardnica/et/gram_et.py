"""Saskaņa, skaitļi, prievārdi, noliegums, infinitīvi ET kartītēs un nodarbībās (Vabamorf, visas analīzes)"""
import re,collections,ettok,et_ord as O
out=collections.defaultdict(list);seen=set()
def A(w):return O.look(w)
def nf(w,P='SACUPNOH'):
    r=set()
    for l,p,f,_ in A(w):
        if p in P and f:
            r.add('sg ill' if f=='adt' else f)
    return r
allnom=lambda w,P:bool(A(w)) and all(z[1] in P for z in A(w))
GEN='all alla alt peal peale pealt ees ette eest taga taha tagant juures juurde juurest järel järele kõrval kõrvale kõrvalt sees sisse seest vahel vahele vahelt kohta kohal kohale jaoks pärast asemel järgi kaudu poolt poole ajal jooksul vastu tõttu kätte käes käest ääres äärde äärest keskel üle ümber hulgas hulka seas seast abil kasuks arvel nimel suhtes puhul korral läbi suunas'.split()
INFMA='hakka(?:n|d|b|me|te|vad|sin|sid|s|si|ks|nud|ta|ma)?|pea(?:n|d|b|me|te|vad|ks|ksid)|pid(?:i|in|id|ime|ite|ada)|jäi(?:n|d|me)?|jää(?:b|n|vad|da)|lähe(?:n|d|b|me|te|vad)|läks(?:in|id)?|läks'
INFDA='saa(?:n|d|b|me|te|vad|ks|ksin|ksid)?|sai(?:n|d|me)?|või(?:n|d|b|me|te|vad|ks|ksin|ksid)|võis(?:in|id)?|taha(?:n|d|b|me|te|vad|ks|ksin|ksid)?|tahtis(?:in|id)?|tahtsi(?:n|d|me)|oska(?:n|d|b|me|te|vad)?|oskas(?:in|id)?|suuda(?:n|d|b|me|te|vad)?|suutis(?:in|id)?|tohi(?:n|d|b|me|te|vad)?|tohtis?|meeldi(?:b|s|ks)?|proovi(?:n|d|b|me|te|vad|s|sin)|püüa(?:n|d|b|me|te|vad)|püüdis(?:in|id)?|otsusta(?:n|s|sin|sid|sime|b)|lubas(?:in|id)?|luba(?:n|b)|jõua(?:n|b)|jõudis|viitsi(?:n|b)?|armasta(?:n|d|b|me|te|vad)|soovi(?:n|d|b|me|te|vad|ks|ksin)|loodab|loodan|kavatse(?:n|b|me|vad|s|sin)|unustas(?:in|id)?|unusta'
PRON={'ma':'n','mina':'n','sa':'d','sina':'d','me':'me','meie':'me','te':'te','teie':'te','nad':'vad','nemad':'vad'}
NUM='kaks kolm neli viis kuus seitse kaheksa üheksa kümme üksteist kaksteist viisteist kakskümmend kolmkümmend viiskümmend sada tuhat paar mitu'.split()
VB={'n':{'n','sin','ksin','nuksin'},'d':{'d','sid','ksid','nuksid'},'me':{'me','sime','ksime'},'te':{'te','site','ksite'},'vad':{'vad','sid','ksid','nuksid'}}
for x in list(ettok.cards())+list(ettok.lessons()):
    s=ettok.clean(x[4])
    if s in seen:continue
    seen.add(s)
    def rep(k,fr):out[k].append(f"{x[0]}:{x[1]}\t{x[3][:40]}\t{fr}\t{x[4][:260]}")
    for seg in re.split(r'[^\w\s’\'-]+|\s[—–-]\s|\s{2,}',s):
        ws=seg.split()
        for i,w in enumerate(ws):
            lw=w.lower();v=ws[i+1] if i+1<len(ws) else ''
            if v:
                a=nf(w,'ACUPON');b=nf(v,'S')
                if a and allnom(w,'ACUO') and b and allnom(v,'S') and not re.search('(tud|dud|nud)$',w) and lw not in('eri','väärt','valmis','täis','katki','kõrge'):
                    ok=bool(a&b) or any(q[3:] in('ter','es','ab','kom') and q[:2]+' g' in a for q in b)
                    if not ok:rep('SASKANA',w+' '+v)
                if lw in('see','selle','seda','need','nende','neid','sel','mu','sellel') and allnom(v,'S') and b:
                    D={'see':{'sg n'},'selle':{'sg g','sg ter','sg es','sg ab','sg kom'},'need':{'pl n'}}
                    if lw in D and not b&D[lw] and not (lw=='selle'):rep('SEE',w+' '+v)
            if lw in NUM and v and allnom(v,'SA') and nf(v,'SA') and i and True:
                if not nf(v,'SA')&{'sg p'} :rep('SKAITLIS',w+' '+v)
            if lw in GEN and i:
                p=ws[i-1];f=nf(p)
                if allnom(p,'SPAH') and f and not 'sg g' in f and not 'pl g' in f and not (lw in('vastu','üle','ümber','läbi','pärast') and f&{'sg p','pl p'}) and not f&{'sg n'}and lw not in('alla','peale','sisse','ette','üle','vastu','ümber','taha','poole','vahele','läbi','pärast','all','ees','taga','järele','kohale','kõrvale','eest','alt'):rep('KAASSONA',p+' '+w)
            if lw in('enne','keset','mööda','piki') and v and allnom(v,'SPAH') and nf(v) and not nf(v)&{'sg p','pl p'} :rep('EESSONA p',w+' '+v)
            if lw=='ilma' and v and allnom(v,'SPH') and nf(v) and not any(q.endswith(' ab') for q in nf(v)):rep('ILMA',w+' '+v)
            if lw=='koos' and v and allnom(v,'SPH') and nf(v) and not any(q.endswith((' kom',' g')) for q in nf(v)):rep('KOOS',w+' '+v)
            nx=ws[i+1:i+4]
            if re.fullmatch('(?:'+INFDA+')',lw) :
                for u in nx:
                    q={z[2] for z in A(u) if z[1]=='V'}
                    if 'da' in q:break
                    if q=={'ma'} and lw not in('sai','saa','jõudis','jõuan','jõuab') and allnom(u,'V'):rep('INF da',' '.join(ws[i:i+4]));break
                    if q and allnom(u,'V'):break
            if re.fullmatch('(?:'+INFMA+')',lw):
                for u in nx:
                    q={z[2] for z in A(u) if z[1]=='V'}
                    if 'ma' in q:break
                    if q=={'da'} and allnom(u,'V'):rep('INF ma',' '.join(ws[i:i+4]));break
                    if q and allnom(u,'V'):break
            if lw in PRON and v:
                q={z[2] for z in A(v) if z[1]=='V'}
                if q and allnom(v,'V') and not q&VB[PRON[lw]] and not q<={'nud','tud','ma','da','des','mas','o','v','mata'} and not (q&{'ks','nuks'}) and v.lower() not in('ei',):rep('ISIK',w+' '+v)
            if lw in('ei','ära','pole','ärge') and v:
                k=i+1 if lw!='pole' else i
                for u in ws[k+1:k+3]:
                    if allnom(u,'S') and nf(u,'S'):
                        f=nf(u,'S')
                        if not f&{'sg p','pl p'} and f&{'sg g','sg n','pl n'} :rep('EITUS',' '.join(ws[i:k+4]))
                        break
for k,v in out.items():print(k,len(v))
open('et/L5-saskana.txt','w').write('\n'.join(f'{k}\t{l}' for k,v in sorted(out.items()) for l in v))
