"""Papildu pārbaude tulkojumam: python3 i18n_qa.py <l> (pēc i18n_asm.py; no repo saknes). Izdrukā aizdomīgās rindas."""
import json,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import i18n_prep as prep
l=sys.argv[1];lv=prep.lv;tr=json.load(open(f'courses/es/lessons/i18n/{l}.json'))
STAR=re.compile(r'\*[^*]+\*');PAR=re.compile(r'\([^()]*[A-ZČŅΑ-ΩА-ЯҐЄІЇЈЊΘÞİÉÈÍÚÁ]{1,}[^()]*\)')
n=0
def P(i,w,a,b):
    global n;n+=1;print(f'{i} [{w}] {a}  =>  {b}')
endp=lambda s:(re.sub(r'[”"“»«’\'\s)]+$','',s)[-1:]);seen={}
for i,K in enumerate(prep.order):
    a=lv[K];b=tr.get(K)
    if b is None: P(i,'trūkst',a,'');continue
    if K in prep.isipa and prep.ctx[K][1]=='ipa': continue
    x=PAR.sub('',STAR.sub('',b))
    if a==b and len(a)>5 and re.search('[a-zāčēģīķļņšūž]{3}',STAR.sub('',a)): P(i,'tāds pats kā LV',a,b)
    bad={'lt':'[āēīķļņģ]','hr':'[āēīūķļņģ]','lb':'[āīūķļņģ]'}.get(l,'[āēīūķļņģ]')
    if re.search(bad,x): P(i,'LV burti',a,b)
    if l in('ru','uk','bg','mk','gr') and re.search(r'[A-Za-z]{2,}',re.sub(r'-?\b(ar|er|ir|ito|ita|es|os|as|emos|imos|amos)\b','',x)): P(i,'latīņu burti',a,b)
    ea,eb=endp(a),endp(b)
    if (ea in '.?!:…')!=(eb in '.?!:…;;') or (ea=='?')!=(eb in '?;;'): P(i,'beigu zīme',a,b)
    if b!=b.strip() or '  ' in b or '|' in b: P(i,'atstarpes',a,b)
    if len(a)>25 and not .45<len(b)/len(a)<2.4: P(i,'garums',a,b)
    if re.search(r'Luiss|Havjers|Huans|Oskars|Garsija|Karmena|Terēza|Inesa',b): P(i,'LV vārds',a,b)
print('aizdomīgas:',n)
