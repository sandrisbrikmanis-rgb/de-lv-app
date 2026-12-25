"""MK vārdi no kartītēm un nodarbībām -> mk/W.json {vārds:[vieta]}"""
import re,glob,collections,json,sys
R='/home/claude/de-lv-app/courses/en/'
WR=re.compile(r"[А-Яа-яЀ-ЏѐёђѓєѕіїјљњћќѝўџѢ-ӿ]+(?:['’-][А-Яа-яЀ-ЏѐёђѓєѕіїјљњћќѝўџѢ-ӿ]+)*")
def clean(t):return re.sub(r'\*[^*]*\*',' ',re.sub(r'\{[^}]*\}',' ',t)).replace('_','')
def cards(l='mk'):
    for f in sorted(glob.glob(R+f'cards/tulk/{l}/*.txt')):
        if f.endswith('.md'):continue
        en=''
        for n,s in enumerate(open(f),1):
            if not re.match(r'[@XECTI] ',s):continue
            s=s.rstrip('\n')
            if s[0]=='@':en,_,h=s[2:].partition(' | ');yield f.split('/')[-1][:-4],n,'@',en,h
            else:yield f.split('/')[-1][:-4],n,s[0],en,s[2:]
def lessons(l='mk'):
    sys.path.insert(0,R+'tools');sys.dont_write_bytecode=True;import lesson_i18n as L
    d=json.load(open(R+f'lessons/i18n/{l}.json'))
    for i,t,(n,en) in L.order():yield 'nod',i,'L',en,d.get(L.key(t),''),t
if __name__=='__main__':
    W=collections.defaultdict(list);lat=collections.Counter();mix=[]
    for x in list(cards())+list(lessons()):
        for w in WR.findall(clean(x[4])):W[w].append(f'{x[0]}:{x[1]}')
        for m in re.findall(r'\w+',clean(x[4])):
            if re.search('[A-Za-z]',m):
                lat[m]+=1
                if re.search('[Ѐ-ӿ]',m):mix.append((x[0],x[1],m))
        for m in re.findall(r'[^\sА-ШЃЅЈЉЊЌЏа-шѓѕјљњќџѐѝЀЍ]*[ЩЪЫЬЭЮЯщъыьэюяёЁіїўђћЂЋйЙ]\w*',clean(x[4])):mix.append((x[0],x[1],m))
    json.dump(W,open('mk/W.json','w'),ensure_ascii=False)
    print('formas',len(W),'mazie',len({w.lower() for w in W}),'lietojumi',sum(map(len,W.values())));print('sveši/jaukti burti',mix[:60]);print('latīņu ārpus *',lat.most_common(80))
