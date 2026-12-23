#!/usr/bin/env python3
"""Lēmumu fails (id|en|tips|likums|kartīte|piezīme) → work/out/en-<partija>.tsv ar artikulu, daudzskaitli.
python3 build_out.py PARTIJA (lēmumi: work/dec/en-PARTIJA.txt)"""
import sys,os,re
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work')
IRR={'man':'men','woman':'women','child':'children','foot':'feet','tooth':'teeth','goose':'geese','mouse':'mice','person':'people',
 'fish':'fish','sheep':'sheep','aircraft':'aircraft','series':'series','species':'species','deer':'deer','salmon':'salmon','trout':'trout',
 'gentleman':'gentlemen','leaf':'leaves','half':'halves','knife':'knives','wife':'wives','life':'lives','loaf':'loaves','shelf':'shelves','thief':'thieves','wolf':'wolves','calf':'calves','scarf':'scarves','self':'selves','elf':'elves',
 'potato':'potatoes','tomato':'tomatoes','hero':'heroes','echo':'echoes','mosquito':'mosquitoes','volcano':'volcanoes','ox':'oxen','crisis':'crises','analysis':'analyses','basis':'bases','diagnosis':'diagnoses','thesis':'theses','hypothesis':'hypotheses','phenomenon':'phenomena','criterion':'criteria','stimulus':'stimuli','axis':'axes','oasis':'oases','synthesis':'syntheses','hoof':'hooves','cactus':'cacti','nucleus':'nuclei','quiz':'quizzes','stomach':'stomachs','monarch':'monarchs','patriarch':'patriarchs','Mr':'','Mr.':''}
def plural(w):
    if w in PH: return PH[w]
    if ' of ' in w: a,b=w.split(' of ',1); return plural(a)+' of '+b
    if ' ' in w: a,b=w.rsplit(' ',1); return a+' '+plural(b)
    if w in IRR: return IRR[w]
    if re.search(r'[^e]sis$',w) and w!='chassis': return w[:-2]+'es'
    if w.endswith('person'): return w+'s'
    for k in ('wife','scarf','shelf','leaf','loaf','knife','thief','woman','man','child','foot','tooth','mouse','fish'):
        if w.endswith(k) and w not in ('German','human','Roman','talisman','shaman','Norman'): return w[:-len(k)]+IRR[k]
    if re.search(r'[^aeiou]y$',w): return w[:-1]+'ies'
    if re.search(r'(s|x|z|ch|sh)$',w): return w+'es'
    return w+'s'
PH={'seaman':'seamen','species':'species','epoch':'epochs','genus':'genera','appendix':'appendices','Chinese':'Chinese','Japanese':'Japanese','Portuguese':'Portuguese','Vietnamese':'Vietnamese','journey through':'journeys through','public morals':'public morals','offence against public morals':'offences against public morals','sheaf':'sheaves','culture medium':'culture media','offspring':'offspring','steelworks':'steelworks','glassworks':'glassworks','corps':'corps','chassis':'chassis','layperson':'laypeople','gap in the market':'gaps in the market','person in the know':'people in the know','oil embargo':'oil embargoes','embargo':'embargoes','petty bourgeois':'petty bourgeois',"lion's mane":"lions' manes","lion's paw":"lions' paws",'cultivation':'','transport':'','attention':'','cod':'cod','perch':'perch','pike':'pike','hoof':'hooves','crossroads':'crossroads','oasis':'oases','emphasis':'emphases','editor-in-chief':'editors-in-chief','storage medium':'storage media','water cannon':'water cannon','fun':'','paving':'','while':'','gateau':'gateaux','Swiss':'Swiss','means':'means','means of transport':'means of transport','point in time':'points in time',"chemist's":"chemist's","dry cleaner's":"dry cleaner's","doctor's surgery":"doctors' surgeries","doctor's office":"doctors' offices",'passer-by':'passers-by','mother-in-law':'mothers-in-law','father-in-law':'fathers-in-law','brother-in-law':'brothers-in-law','sister-in-law':'sisters-in-law','son-in-law':'sons-in-law','daughter-in-law':'daughters-in-law'}
AN_EX=re.compile(r"^(hour|honest|honour|honor|heir|X-|MP|SMS|FM|NGO|LED|MRI|FBI|HR|LP|SOS|S-|F-)")
A_EX=re.compile(r"^(uni(?!n)|unit|use|usu|uk|ure|uten|ut[io]|eu|ewe|one|once|U-|UFO|US|UN\b)",re.I)
def article(w,t):
    if t!='c' or w.startswith('Mr') or PH.get(w)=='': return ''
    if AN_EX.match(w): return 'an'
    if A_EX.match(w): return 'a'
    return 'an' if re.match('[aeiou]',w,re.I) else 'a'
HEAD=['id','de','en','en_article','en_plural','en_count','pos','rule','card','note']
def main():
    part=sys.argv[1]; src=f"{W}/dec/en-{part}.txt"; lvl=""
    dec={}
    for l in open(src,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        f=(l.split('|')+['']*6)[:6]
        if lvl+f[0] in dec: sys.exit('divreiz: '+f[0])
        dec[lvl+f[0]]=f[1:]
    out=[HEAD]
    for l in list(open(f'{W}/in/en-{part}.tsv',encoding='utf-8'))[1:]:
        id,de=l.split('\t')[:2]
        if id not in dec: sys.exit('trūkst '+id)
        en,t,rule,card,note=dec.pop(id)
        ws=en.split(' • ') if en else []
        noun=t in('c','u','pl','np')
        if not rule and len(ws)>1: rule='R1'
        out.append([id,de,en,' • '.join(article(w,t) for w in ws).strip(' •') if t=='c' else '',
          ' • '.join(x for x in (plural(w) for w in ws) if x) if t=='c' else '',t if noun else '','n' if noun else t,rule,card,note])
    if dec: sys.exit('lieki: '+str(list(dec)[:9]))
    open(f'{W}/out/en-{part}.tsv','w',encoding='utf-8').write('\n'.join('\t'.join(r) for r in out)+'\n')
    print(part,len(out)-1)
if __name__=='__main__': main()
