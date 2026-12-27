"""Citi kursi (vācu data/bg, spāņu, Meksikas): BG teksta rindas → tās pašas kļūdu grupas. python3 citi_skan.py [grupa]"""
import glob,json
from bgskan import *
E='/home/claude/w/es/'
FI=sorted(glob.glob(E+'data/bg/*.js')+glob.glob(E+'courses/es/cards/bg/*.json')+glob.glob(E+'courses/es/cards/nozimes/tulk/bg/*.txt')+glob.glob(E+'courses/es/lang/bg/*')+[E+'courses/es/lessons/i18n/bg.json']+glob.glob(E+'courses/es/variants/mx/**/bg*',recursive=True)+glob.glob(E+'courses/es/variants/mx/**/bg/*',recursive=True)+[E+'languages/bg/ui.js'])
FI=[f for f in FI if os.path.isfile(f)]
def lines():
    for f in FI:
        for i,s in enumerate(open(f,encoding='utf-8',newline='').read().split('\n'),1):
            if re.search('[а-я]',s):yield f[len(E):],i,s
@functools.lru_cache(None)
def full(w):
    a=feats(w,'NAMV');return bool(a) and all(q[2]=='dp' for q in a)
PR='с|със|след|пред|от|за|на|в|във|до|при|без|към|по|чрез|като|над|под|между|през|около|освен|срещу|върху|сред|заради|против|зад|край|вместо|относно|според|въпреки'
if __name__=='__main__':
    o=collections.defaultdict(list);forms=collections.Counter();where={}
    for f,i,s in lines():
        t=re.sub(r'[*_]','',s)
        for m in re.finditer(r'(?<![А-Яа-я-])(означава|означават|значи|'+PR+r')(?: и| също)? [„"(]*([а-я]+)(?![а-я-])',t,re.I):
            if full(m[2]):o['ozn' if m[1].lower() in('означава','означават','значи') else 'prep'].append((f,i,m[0],t.strip()[:260]))
        for m in re.finditer(r'(?<![А-Яа-я])([А-Яа-я]+) (че|който|която|което|които|чийто|защото)(?![а-я])',t):
            if m[1].lower() in 'и или само а но дори освен така затова тогава точно даже не нито на от за с в до по при към без след преди като със във под над пред през чрез у около вместо въпреки макар има няма върху независимо именно всеки всички то тоест сравнено какво как ли случай условие значение между зад поради според срещу сред относно заради покрай край'.split():continue
            o['komats'].append((f,i,m[0],t.strip()[:220]))
        for m in re.finditer(r'(Когато|Ако|Щом)[^,.:;!?—"]*(?=[.:;!?—"])',t):
            if len(m[0].split())>5:o['kad'].append((f,i,'',m[0][:220]))
        for m in re.finditer(r'(?<![А-Яа-я])(с) ([сз][а-я]+)|(?<![А-Яа-я])(в) ([вф][а-я]+)|(?<![А-Яа-я])(със) ((?![сз])[а-я]+)|(?<![А-Яа-я])(във) ((?![вф])[а-я]+)',t):o['ssus'].append((f,i,m[0],t.strip()[:200]))
        if re.search(r'(?<![А-Яа-я])(ви|вас|ваш\w*|вие)(?![а-я])',t) and re.search(r'\b(Sie|Ihnen|Ihr\w*|usted|Usted|señor\w*|Ud)\b',t):o['vi'].append((f,i,'',t.strip()[:260]))
        for w in WR.findall(t):
            forms[w]+=1;where.setdefault(w,(f,i,t.strip()[:160]))
    unk=[w for w in forms if not an(w)];hb=hunbad(unk);Z=set(open(E+'tools/vardu-parbaude/zinami/bg.txt').read().split())
    for w in unk:
        if w in hb and w not in Z and w.lower() not in Z and not w[0].isupper() and len(w)>2:o['nav'].append(where[w][:2]+(w+f' ×{forms[w]}',where[w][2]))
    for k,v in o.items():print(k,len(v))
    json.dump(o,open('/home/claude/w/bg/citi.json','w'),ensure_ascii=False)
