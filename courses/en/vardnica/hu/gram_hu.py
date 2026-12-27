"""Vienveidīgu kļūdu meklēšana ar likumiem PIRMS palīgiem. python3 gram_hu.py [grupa]"""
from huskan import *
J=set(json.load(open(D+'W.json')));O.preload(list(J))
def ensnd(w):
    """angļu vārda sākums: V patskanis / C līdzskanis / ? """
    l=w.lower()
    if len(l)==1:return '?'
    if w.isupper() and len(w)<5:return 'V' if w[0] in 'AEFHILMNORSX' else 'C'
    if re.match(r"(hour|honest|honou?r|heir)",l):return 'V'
    if re.match(r"herb",l):return '?'
    if re.match(r"(uni(?!n|m)|unanim|us(e|u|ab|age|er)|ut(e|il|ens|op)|ur(in|an)|eu|ew|one\b|once|ub?iq|uk)",l):return 'C'
    return 'V' if l[0] in 'aeiou' else 'C'
RX=[(f'{x[0]}:{x[1]}',x[2],x[3],x[4]) for x in list(hutok.cards())+list(hutok.lessons())]
out=collections.defaultdict(list)
def add(k,v,en,h,t):out[k].append(f'{v}\t[{en}]\t{h}\t{t}')
HV='aáeéiíoóöőuúüű'
NUM='két|kettő|három|négy|öt|hat|hét|nyolc|kilenc|tíz|száz|ezer|sok|néhány|kevés|több|hány|mindkét|minden|pár|számos|valamennyi|rengeteg'
def inf(w,p='noun|adj'):return [a for a in O.look(w) if re.match(p,a['pos'])]
def plural(w):
    A=O.look(w);return bool(A) and all(re.match('noun|adj',a['pos']) and any(i=='PLUR' for i in a['inf']) for a in A)
def isacc(w):
    A=O.look(w);return bool(A) and any(a['inf'][-1:]==['ACC'] for a in A)
def poss(w):return any(any(i.startswith('POSS') for i in a['inf']) for a in O.look(w))
def fin(w):
    """('DEF'|'INDEF'|…, persona) tikai, ja vārds ir viennozīmīgi personas forma"""
    A=O.look(w)
    if not A or not all(a['pos']=='vrb' and not a['ds'] for a in A):return set()
    return {(k,t[-4:]) for l,k,t in O.verbs(w)}
for v,ty,en,t in RX:
    u=t.replace('_','');nos=re.sub(r'\*','',u)
    # 1 a/az
    for m in re.finditer(r"(?<![\w*-])([Aa]z?) (_?)(\*?)(„?)([\w'’-]+)",t):
        art=m[1].lower();w=m[5]
        if m[3]:
            z=ensnd(w)
            if z!='?' and (z=='V')!=(art=='az'):add('a-az-EN',v,en,m[0],t)
            elif z=='?':add('a-az-burti',v,en,m[0],t[:200])
        elif w[0].isdigit():
            if (w[0] in '15' and not re.match(r'1\d(?!\d\d\d)|1\d\d\b|1\d\d\d\b|10',w))!=(art=='az') and not(w[0]=='5' and art=='az'):add('a-az-skaitlis',v,en,m[0],t[:200])
        elif (w[0].lower() in HV)!=(art=='az') and not(art=='az'):add('a-az-HU',v,en,m[0],t)
        elif art=='az' and w[0].lower() not in HV:add('az-lidzskanis',v,en,m[0],t[:160])
    # 2 skaitlis + daudzskaitlis
    for m in re.finditer(rf'(?<!\w)({NUM}) ([\w]+)(?: ([\w]+))?',nos,re.I):
        for w in (m[2],m[3]):
            if w and plural(w) and not poss(w):add('skaitlis+dsk',v,en,m[0],nos);break
    # 4 komati
    for m in re.finditer(r'(?<![,;:.!?„»(–—-])(?<!\w,) (hogy|aki\w*|amely\w*|ami\w*|ahol|ahová|ahonnan|amikor|amíg|mert|mivel|hanem|de|ezért|tehát|vagyis|mintha|miközben|bár|ha)(?![\w-])',nos):
        a=nos[:m.start()].split()
        prev=re.sub(r'\W','',a[-1]).lower() if a else ''
        if prev in 'és vagy mint de hogy ha csak még akkor úgy is az a mert mintsem ám nem és/vagy anélkül ahelyett attól pedig illetve főleg például'.split() or not a:
            if not(prev in('anélkül','ahelyett','úgy','akkor') ):continue
        add('komats',v,en,'… '+' '.join(a[-3:])+' '+m[1],nos[:260])
    # 5 nem + priekšpiedēklis
    for m in re.finditer(r'(?<!\w)(ne|nem|se|sem|miért|hol|mikor|ki|mit|hogyan|hová|kit) ([\w]+)',nos,re.I):
        A=O.look(m[2])
        if A and all(a['pre'] and a['pos']=='vrb' and not a['ds'] and not (a['inf'] or [''])[-1].startswith('INF') for a in A):add('nem+piedeklis',v,en,m[0],nos[:240])
    # 7 jelent
    for m in re.finditer(r'(?<!\w)(jelent|jelenti|jelentenek|jelentheti|jelenthet)(?!\w) (.{0,50})',nos,re.I):
        q=m[2]
        if re.match(r'(is )?(azt|ugyanazt|„|, hogy|a[zt]?\b.*,)',q):continue
        add('jelent',v,en,m[0],u[:240])
    for m in re.finditer(r'(?<!\w)(jelentés\w*)[:]? (?:még |pedig |itt |is |általában |többnyire |gyakran |többes számban )*(_[^_]+_)',t):
        w=m[2].strip('_').split(' ')[-1].strip('.,')
        if m[1] in('jelentése','jelentései') and isacc(w) and not any(not a['inf'] for a in O.look(w)):add('jelentese+t',v,en,m[0],u[:240])
    for m in re.finditer(r'(?<!\w)(jelent|jelenti|jelentheti|jelenthet) ((?:is |még )*)(_[^_]+_)',t):add('jelent-violets',v,en,m[0],u[:240])
    # 3 noteiktā/nenoteiktā konjugācija
    for cl in re.split(r'[.,;:!?–—„”()=/]| (?:és|de|vagy|hogy|mert|ha|mint|pedig|aki\w*|ami\w*|amely\w*) ',re.sub(r'\*[^*]*\*','X',u)):
        ws=WR.findall(cl);F=[(w,fin(w)) for w in ws];F=[(w,f) for w,f in F if f]
        if len(F)!=1:continue
        k={x[0] for x in F[0][1]}
        ac=[i for i,w in enumerate(ws) if isacc(w) and w!=F[0][0]]
        lw=[w.lower() for w in ws]
        for i in ac:
            w=lw[i]
            if w in('azt','ezt','őt','őket','önt','önöket','magát','magam','magamat','magad','mindet','melyiket','mindegyiket','azokat','ezeket','egymást','ugyanazt'):df=1
            elif w in('mit','valamit','semmit','kit','valakit','senkit','sokat','keveset','egyet','engem','téged','minket','titeket','bármit','bárkit','mást','mindent','ilyet','olyat','többet','annyit','ennyit','jót','rosszat','amit','akit') :df=0 if w not in('engem','téged','minket','titeket') else 2
            elif poss(ws[i]):df=1
            else:
                j=i-1;df=0
                while j>=0 and j>=i-4:
                    if lw[j] in('a','az','ezt','azt'):df=1;break
                    if lw[j] in('egy','két','három','sok','néhány') or fin(ws[j]):break
                    j-=1
            if df==1 and k=={'INDEF'} or df==0 and k=={'DEF'} and not set(lw)&{'azt','ezt','őt'}:
                add('konjugacija',v,en,f'{ws[i]} + {F[0][0]}',nos[:260])
        # 11 ön + 2. persona
        if set(lw)&{'ön','önnek','önt','önnel','önök','uram','asszonyom','kérem'} and any(p.endswith('SG_2') or 'SG_2' in p for x,p in F[0][1]):add('on+2p',v,en,F[0][0],nos[:240])
        # 12 dsk. teikuma priekšmets + vsk. darb. v.
        N=[w for w in ws if (A:=O.look(w)) and all(re.match('noun',a['pos']) and a['inf']==['PLUR','NOM'] for a in A)]
        if N and all(p.endswith('SG_3') for x,p in F[0][1]):add('dsk+vsk',v,en,f'{N} {F[0][0]}',nos[:240])
if __name__=='__main__':
    json.dump(out,open(D+'gram.json','w'),ensure_ascii=False)
    for k,v in out.items():
        v=list(dict.fromkeys(v));open(D+f'G-{k}.txt','w').write('\n'.join(v)+'\n');print(k,len(v))
