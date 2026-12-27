"""Saskaņa, artikuls, skaitļi, с/със в/във, ѝ/и, enklītikas, komati, uzruna (classla + „Речко”) → bg/L5-saskana.txt"""
import re,json,collections,bgtok,lemmas_bg as M
from bgskan import *
PREP='с със след пред от за на в във до при без към по чрез като над под между у през около освен срещу върху сред според заради поради против зад край покрай вместо относно спрямо въпреки благодарение чрез извън вътре'.split()
out=collections.defaultdict(list)
def rep(k,V,fr,t):out[k].append(f"{V[0]}{'×'+str(len(V)) if len(V)>1 else ''}\t{fr}\t{t[:260]}")
def meet(a,b,adj=True):
    for g,n,d in a:
        for G,N,D_ in b:
            if N=='c':
                if n=='p':return True
                continue
            if n!=N:continue
            if n=='s' and g and G and g!=G:continue
            return True
    return False
W=lambda q:re.match(r'[А-Яа-яѝЍ]',q)
CL='ме те го я ни ви ги ми ти му ѝ им се си'.split()
if __name__=='__main__':
  for k,V,S,h,ok in M.run():
    for s in S:
        for i,w in enumerate(s):
            f,lw,x,hd,dr=w[0],w[0].lower(),w[2] or 'X',w[3],w[4]
            nx=s[i+1] if i+1<len(s) else None
            fa=feats(f,'NAMV') if W(f) else set()
            full=bool(fa) and all(q[2]=='dp' for q in fa)
            short=bool(fa) and any(q[2]=='dk' for q in fa) and not any(q[2] in('dp','') or q[1]=='c' for q in fa)
            # saskaņa
            if dr in('amod','det') and hd>i+1 and x[0] in 'AMV':
                n=s[hd-1];a=feats(f,'AMV');b=feats(n[0],'N')
                if a and b and not meet(a,b):rep('SASKANA',V,' '.join(q[0] for q in s[i:hd]),k)
                # dubults / trūkstošs artikuls
                if a and b and all(q[2] for q in a) and all(q[2] for q in b) and i+2==hd and i and feats(s[i-1][0],'A') is not None:rep('DIVI ARTIKULI',V,f+' '+n[0],k)
            if dr in('nsubj','nsubj:pass') and x[0] in 'NA' and short and not (i and s[i-1][0].lower() in PREP) and feats(f,'N')|feats(f,'A') and all(q[0] in('m','') for q in fa):rep('PRIEKSMETS-ISAIS',V,f,k)
            if dr in('amod','det') and hd>i+1 and short and s[hd-1][4] in('nsubj','nsubj:pass'):
                if not any(q[0].lower() in PREP for q in s[max(0,i-2):i]):rep('PRIEKSMETS-ISAIS',V,' '.join(q[0] for q in s[i:hd]),k)
            if full:
                pr=[q[0].lower() for q in s[max(0,i-2):i]]
                if pr and pr[-1] in PREP or len(pr)>1 and pr[0] in PREP and s[i-1][2] and s[i-1][2][0] in 'AMRP':rep('PILNAIS AIZ PRIEVARDA',V,' '.join(pr+[f]),k)
                elif dr in('obj','iobj','obl','nmod') :rep('PILNAIS PAPILDINATAJS',V,' '.join(pr+[f]),k)
                elif dr not in('nsubj','nsubj:pass','amod','det','root','conj'):rep('PILNAIS CITS '+str(dr),V,' '.join(pr+[f]),k)
            # skaitļi
            if nx and W(nx[0]) and lw in 'два три четири пет шест седем осем девет десет единадесет дванадесет петнадесет двадесет тридесет сто няколко колко двеста хиляда'.split() or nx and re.fullmatch(r'\d+',f) and f!='1' and W(nx[0]):
                n=next((q for q in s[i+1:i+4] if q[2] and q[2][0]=='N'),None)
                if n:
                    b=feats(n[0],'N');
                    if b and all(q[0]=='m' and q[1]!='c' for q in b):rep('BROJNA',V,' '.join(q[0] for q in s[i:s.index(n)+1]),k)
                    if lw=='два' and b and all(q[0] in 'fn' for q in b):rep('ДВА-ДВЕ',V,f+' … '+n[0],k)
            if lw in('две',) and nx:
                n=next((q for q in s[i+1:i+4] if q[2] and q[2][0]=='N'),None)
                if n:
                    b=feats(n[0],'N')
                    if b and all(q[0]=='m' for q in b):rep('ДВА-ДВЕ',V,f+' … '+n[0],k)
            if nx and lw=='с' and re.match('[сз]',nx[0].lower()) or nx and lw=='в' and re.match('[вф]',nx[0].lower()):rep('С-СЪС В-ВЪВ',V,f+' '+nx[0],k)
            if nx and lw=='със' and W(nx[0]) and not re.match('[сз]',nx[0].lower()) or nx and lw=='във' and W(nx[0]) and not re.match('[вф]',nx[0].lower()):rep('С-СЪС В-ВЪВ',V,f+' '+nx[0],k)
            if lw in CL and (i==0 or s[i-1][0] in ',;(' ) and len(s)>2 and lw not in('ти','ви','ни') :rep('KLITIKA SAKUMA',V,' '.join(q[0] for q in s[max(0,i-2):i+3]),k)
            if lw in('се','си') and nx and nx[0].lower() in('ме','те','го','я','ги','ми','ти','му','ѝ','им','ви','ни') and not(lw=='си'):rep('KLITIKAS',V,f+' '+nx[0],k)
            if lw=='и' and i and nx and (s[i-1][2] or '')[:1] in 'NV' and (nx[0] in '.,;!?' or (nx[2] or '')[:1]=='V' and False):rep('Ѝ?',V,s[i-1][0]+' и '+nx[0],k)
            if lw=='не' and nx and nx[0]=='-':rep('NE',V,'не-',k)
            if lw=='по' and nx and (nx[2] or '')[:1] in 'AD' and nx[0]!='-' and feats(nx[0],'A') and not feats(nx[0],'N') and all(not q[2] for q in feats(nx[0],'A')) and (nx[2] or '')[:1]=='D':rep('ПО-',V,'по '+nx[0],k)
        t=' '.join(q[0] for q in s)
        for m in re.finditer(r'([А-Яа-яѝЍ]+) (че|който|която|което|които|когато|защото|докато|където|ако|чийто|чиято|чието|чиито|щом|макар|въпреки че|но|а)\b',t):
            if m[1].lower() in 'и или само а но дори освен така затова тогава точно даже не нито на от за с в до по при към без след преди като че със във под над пред през чрез у около вместо въпреки макар има няма върху независимо едва откакто именно всеки всички то тоест значи сравнено какво как ли'.split():continue
            rep('KOMATS '+m[2],V,m[0],k)
        if re.match(r'(Ако|Когато|Докато|Щом|Макар|Въпреки|Откакто|Преди да|След като) ',t) and ',' not in t and len(s)>5 and re.search(r'[.!?]$',t):rep('KOMATS-SAKUMA',V,s[0][0],k)
        for m in re.finditer(r'\bне(знам|мога|искам|може|трябва|съм|е|бях|ме|го|се)\b|\bникой не\b(?!)|\bвсе ки\b|\bедин два\b|\bс(е)? нас\b(?!)|\bдa\b|[ыэёЫЭЁіїєљњјџѓќђћ]|[a-zA-Z][а-я]|[а-я][a-zA-Z]',t):rep('RAKSTIBA',V,m[0],k)
        if re.search(r'\bда ли\b|\bна ли\b|\bв място\b|\bот горе\b|\bв къщи\b|\bпо някога\b|\bна всякъде\b|\bо време\b|\bна време\b|\bна края\b|\bс цел\b|\bв следствие\b|\bна против\b|\bна ново\b|\bна истина\b|\bна пример\b|\bна бързо\b|\bвсъщност\b(?!)|\bкаквото да е\b(?!)',t):rep('KOPA-SKIRTI',V,re.search(r'\bда ли\b|\bна ли\b|\bв място\b|\bот горе\b|\bв къщи\b|\bпо някога\b|\bна всякъде\b|\bо време\b|\bна време\b|\bна края\b|\bс цел\b|\bв следствие\b|\bна против\b|\bна ново\b|\bна истина\b|\bна пример\b|\bна бързо\b',t)[0],k)
        for m in re.finditer(r'\b(ви|вас|вие|ваш\w*|ваша|ваше|ваши\w*)\b',t):rep('uzruna mazais',V,m[0],k)
  for a,b in sorted(out.items()):print(a,len(b))
  open(D+'L5-saskana.txt','w').write('\n'.join(f'{a}\t{l}' for a,b in sorted(out.items()) for l in b))
