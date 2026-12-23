import re,json,glob,os,csv,collections
import cmudict
B='/home/claude/de-lv-app/courses/en/'
def norm(s):return s.replace('ɡ','g').replace('ɹ','r').replace('ɫ','l').replace('ˌ','').replace('͡','').replace('ɐ','ʌ').replace('/','').replace('ʧ','tʃ').replace('ʤ','dʒ')
GB=collections.defaultdict(lambda:collections.defaultdict(set));US=collections.defaultdict(lambda:collections.defaultdict(set))
for fn,D in(('ipa-dict-en_UK.txt',GB),('ipa-dict-en_US.txt',US)):
    for l in open(fn):
        w,_,p=l.rstrip('\n').partition('\t')
        for x in p.split(','):D[w.lower()]['ipa-dict'].add(norm(x.strip()))
for l in open('Britfone-britfone.main.3.0.1.csv'):
    w,_,p=l.rstrip('\n').partition(',');w=re.sub(r'\(\d+\)','',w).lower();GB[w]['britfone'].add(norm(p.replace(' ','')))
A=dict(AA='ɑ',AE='æ',AH='ʌ',AO='ɔ',AW='aʊ',AY='aɪ',B='b',CH='tʃ',D='d',DH='ð',EH='ɛ',ER='ɝ',EY='eɪ',F='f',G='g',HH='h',IH='ɪ',IY='i',JH='dʒ',K='k',L='l',M='m',N='n',NG='ŋ',OW='oʊ',OY='ɔɪ',P='p',R='r',S='s',SH='ʃ',T='t',TH='θ',UH='ʊ',UW='u',V='v',W='w',Y='j',Z='z',ZH='ʒ')
for w,ps in cmudict.dict().items():
    for p in ps:
        US[w]['cmu'].add(''.join(('ˈ' if x[-1]=='1' else '')+('ə' if x=='AH0' else A[re.sub(r'\d','',x)]) for x in p))
SC=r'(?:[eaiou]|)'
gb=[('eɪ','ei'),('aɪə','(?:aie?|aia)'),('aʊə','(?:aua|aue)'),('aɪ','ai'),('ɔɪ','oi'),('əʊ','ou'),('aʊ','au'),('ɪə','(?:ia|ie)'),('eə','ea'),('ɛə','ea'),('ɛː','ea'),('ʊə','(?:ua|ō)'),('iː','ī'),('uː','ū'),('ɑː','ā'),('ɔː','ō'),('ɜː','ē'),('ɪ','(?:i|e)'),('i','[iī]'),('ʊ','u'),('u','[uū]'),('e','e'),('ɛ','e'),('æ','ä'),('a','ä'),('ʌ','a'),('ɒ','o'),('ə',SC)]
us=[('eɪ','ei'),('aɪ','ai'),('ɔɪ','oi'),('oʊ','ou'),('aʊ','au'),('ɝ','(?:ēr|er)'),('ɚ','er'),('ɛr','er'),('ɪr','ir'),('ɪ','(?:i|e)'),('i','[iī]'),('ʊ','u'),('u','[uū]'),('ɛ','e'),('æ','ä'),('ʌ','a'),('ɑ','ā'),('ɔ','[ōā]'),('ə',SC),('o','ō')]
co=[('tʃ','č'),('dʒ','dž'),('ʃ','š'),('ʒ','ž'),('θ','th'),('ð','dh'),('ŋk','nk'),('ŋg','ngg'),('ŋ','ng'),('j','j'),('r','r')]
def rx(p,v):
    M=(gb if v=='GB' else us)+co;o='';k=0;st=False;pend=False
    while k<len(p):
        if p[k]=='ˈ':pend=True;k+=1;continue
        for a,b in M:
            if p.startswith(a,k):
                isv=(a,b) not in co
                if isv and pend:o+='(?P<s>'+b+')' if '?P<s>' not in o else b;pend=False
                else:o+=b
                k+=len(a);break
        else:
            c=p[k]
            if c in"ː'. ":k+=1;continue
            if c=='t' and v=='US':o+='[td]'
            elif c=='r' and v=='GB':o+='r'
            else:o+=re.escape(c)
            k+=1
    return o
WK={'the':{'dhe','dhī'},'a':{'e'},'an':{'en'},'to':{'tu','te'},'of':{'ov','ev','av'},'and':{'änd','end'},'at':{'ät'},'as':{'äz','ez'},'than':{'dhän','dhen'}}
def look(w,v):return (GB if v=='GB' else US).get(w.lower().replace('’',"'"))
def one(w,q,v):
    if w.lower() in WK and q in WK[w.lower()]:return 'ok',''
    d=look(w,v)
    if d is None:
        return 'nav',''
    res=[]
    for src,ps in d.items():
        for p in ps:
            m=re.fullmatch(rx(p,v),q.lower())
            if m:
                poly=len(re.findall(r'[aeiouäāēīōū]+',q.lower()))>1
                if poly and 's' in m.re.groupindex and m.group('s') and q[m.start('s'):m.end('s')].upper()!=q[m.start('s'):m.end('s')]:res.append('uzsvars '+p);continue
                return 'ok',src
            res.append(p)
    return 'ATŠĶ',' '.join(sorted(set(res)))
if __name__=='__main__':
    P=collections.OrderedDict()
    def put(v,en,q,ref):P.setdefault((v,en.strip(),q.strip()),[]).append(ref)
    un=[]
    for f in sorted(glob.glob(B+'lessons/lv/*.json')):
        n=os.path.basename(f)[:-5];d=json.load(open(f));m=json.load(open(B+'variants/us/lessons/lv/'+n+'.json'))
        for s in d['sections']:
            for g in s['groups']:
                for i in g['items']:
                    if m.get(i['id'],1) is None:u=None
                    else:u={**i,**(m.get(i['id']) or {})}
                    for v,x in(('GB',i),('US',u)):
                        if not x:continue
                        if 'ipa' in x and 'en' in x:put(v,x['en'],x['ipa'],n+' '+i['id'])
                        for a,b in re.findall(r'\*([A-Za-z\' ]+)\*(?: — [^(*,;]*)? \(([^()]*)\)',x.get('lv','')):
                            if re.search('[a-zāēīōūäšžč]',b):put(v,a,b,n+' '+i['id']+' piez.')
    C=collections.Counter();out=[];W={}
    for(v,en,q),refs in P.items():
        e=re.sub(r'[?!….,()]|—','',en).replace('-',' ');qq=re.sub(r'[?!….,()]|—','',q)
        ew=e.replace('/',' ').split();qw=qq.replace('/',' ').split()
        if len(ew)!=len(qw):
            if len(ew)==1 or len(qw)<len(ew):out.append((v,en,q,'GARUMS','',refs[0]));C['garums']+=1;continue
        for a,b in zip(ew,qw):W.setdefault((v,a,b),[]).extend(refs)
    for(v,a,b),refs in W.items():
        r,x=one(a,b,v);C[v+' '+r]+=1
        if r!='ok':out.append((v,a,b,r,x,refs[0]+(f' +{len(refs)-1}' if len(refs)>1 else '')))
    print(C)
    for o in out:print('\t'.join(o))
