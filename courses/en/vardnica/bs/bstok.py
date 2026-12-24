"""BS vārdi no kartītēm un nodarbībām -> W.json {vārds:[vieta]}"""
import re,glob,collections,json,sys
R='/home/claude/de-lv-app/courses/en/'
WR=re.compile(r"[A-Za-zČĆĐŠŽčćđšžÀ-ÿ]+(?:-[A-Za-zČĆĐŠŽčćđšž]+)*")
def clean(t):return re.sub(r'\*[^*]*\*',' ',re.sub(r'\{[^}]*\}',' ',t)).replace('_','')
def cards(l='bs'):
    for f in sorted(glob.glob(R+f'cards/tulk/{l}/*.txt')):
        en=''
        for n,s in enumerate(open(f),1):
            if not re.match(r'[@XECTI] ',s):continue
            s=s.rstrip('\n')
            if s[0]=='@':en,_,h=s[2:].partition(' | ');yield f.split('/')[-1][:-4],n,'@',en,h
            else:yield f.split('/')[-1][:-4],n,s[0],en,s[2:]
def lessons(l='bs'):
    sys.path.insert(0,R+'tools');import lesson_i18n as L
    d=json.load(open(R+f'lessons/i18n/{l}.json'))
    for i,t,(n,en) in L.order():
        yield 'nod',i,'L',en,d.get(L.key(t),''),t
if __name__=='__main__':
    W=collections.defaultdict(list)
    for x in list(cards())+list(lessons()):
        for w in WR.findall(clean(x[4])):W[w].append(f'{x[0]}:{x[1]}')
    json.dump(W,open('W.json','w'),ensure_ascii=False)
    print('formas',len(W),'mazie burti',len({w.lower() for w in W}),'vārdlietojumi',sum(map(len,W.values())))
