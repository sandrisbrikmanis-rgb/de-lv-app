"""Saliek i18n/<l>.json: python3 i18n_asm.py <l> tulkojums1.txt … (rindas „nr|tulkojums”; izruna — no pron_<l>.py)."""
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import importlib,i18n_prep as prep
W=prep.W
l=sys.argv[1];files=sys.argv[2:]
P=importlib.import_module('pron_'+l)
# LV izrunā nepareizi atzīmēts uzsvars -> tulkojumos pareizi (pero, rojo, rosa, cenador)
STRESS={'Pero':'PEro','RRoho':'RROho','RRosa':'RROsa','theNAdor':'thenaDOR','seNAdor':'senaDOR'}
_p=P.pron;P.pron=lambda t:_p(re.sub(r'[A-Za-zČčŅņ]+',lambda x:STRESS.get(x[0],x[0]),t))
prep_main=[prep.w(json.load(open(f)),f) for f,_ in prep.T.files()]
prep.words.update({a for i in prep.ipa for a in re.split(r'[ ,/]+',i)})
isp={prep.T.key(i) for i in prep.ipa}
lv=prep.lv;m=json.load(open(f'{W}/map_{l}.json'))
tr={}
for f in files:
    for ln in open(f):
        if '|' in ln: a,b=ln.rstrip('\n').split('|',1);tr[int(a)]=b
def inl(s,src):  # pārraksta tikai tās iekavas, kas LV tekstā ir izruna
    ok={p for p in re.findall(r'\(([^()]*)\)',src) if prep.ispron(p) and p!='a, al, le, les'}
    return re.sub(r'\(([^()]*)\)',lambda x:'('+P.pron(x[1])+')' if x[1] in ok else x[0],s)
def bare(s,src):return inl(s,src).replace('aDONde.',P.pron('aDONde')+'.').replace('deTRAS.',P.pron('deTRAS')+'.')
o={};miss=[]
for i,K in enumerate(prep.order):
    t=lv[K]
    if prep.ctx[K][1]=='ipa' and i not in tr: o[K]=P.pron(t)
    elif i in tr:o[K]=bare(tr[i],t)
    elif t in m:o[K]=m[t].replace("'",'’')
    elif re.fullmatch(r'(-[a-záéíóúñ]+|[^āčēģīķļņšūž]*)',t) and (prep.ctx[K][1]=='rule' or re.fullmatch(r'\*[^*]+\*|[a-zñü,. ;…/]+',t)):o[K]=t
    else:miss.append((i,t))
print('trūkst',miss);json.dump(o,open(f'courses/es/lessons/i18n/{l}.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
