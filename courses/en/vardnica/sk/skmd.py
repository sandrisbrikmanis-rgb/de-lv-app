#!/usr/bin/env python3
"""SK: Slovenského národného korpusu morfologická databáze (JÚĽŠ SAV, 2015-02-05; AGPL/CC BY-SA) un slovāku WordNet, bez tīkla.
  skmd.py taisi            lejupielādē un uztaisa w/sk/md.sqlite (~1 min)
  skmd.py <vārdi>          forma → pamatforma, birka (SNK: S=lietv., A=īp.v., V=darb.v., D=apst.; m/i/f/n dzimte, s/p skaitlis, 1–7 locījums)
  skmd.py --p <pamatformas>  visas formas
  skmd.py --wn <vārdi>     WordNet: slovāku vārds vai angļu vārds → sinonīmi un skaidrojums ANGLISKI (tikai palīgs nozīmei)
Pamatforma ar * = šķirklis ārpus normas vai ar normas piezīmi (*kľud, *behom, *kamoš, bet arī *krabica, *hmoždinka): SKATĪT, nav automātiska kļūda.
Nozīmi NEDOD. NAV vēl nav kļūda (~99 000 pamatformu)."""
import sys,os,re,gzip,lzma,sqlite3,subprocess
D='/home/claude/w/sk'; DB=D+'/md.sqlite'
U='https://korpus.sk/wp-content/uploads/uploaded/documents/databases/morfologicka_databaza/ma-2015-02-05.txt.xz'
def taisi():
    os.makedirs(D,exist_ok=True); x=D+'/ma.xz'
    if not os.path.exists(x): subprocess.check_call(['curl','-sSfL','-A','Mozilla/5.0','-o',x,U])
    if os.path.exists(DB): os.remove(DB)
    c=sqlite3.connect(DB); c.execute('create table m(lemma,forma,tag)')
    def r():
        for l in lzma.open(x,'rt',encoding='utf-8'):
            p=l.rstrip('\n').split('\t')
            if len(p)>=3: yield p[0],p[1],p[2]
    c.executemany('insert into m values(?,?,?)',r()); c.execute('create index f on m(forma)'); c.execute('create index l on m(lemma)'); c.commit()
    print(c.execute('select count(*),count(distinct lemma),count(distinct forma) from m').fetchone())
W='https://korpus.sk/wp-content/uploads/uploaded/documents/databases/wordnet/sk-wn-2013-01-23.txt.gz'
def wn(w):
    x=D+'/wn.gz'
    if not os.path.exists(x): subprocess.check_call(['curl','-sSfL','-A','Mozilla/5.0','-o',x,W])
    for l in gzip.open(x,'rt',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)<4: continue
        a,_,g=p[3].partition(' | '); en=re.findall(r' ([A-Za-z][\w.\'()-]{2,}) [0-9a-f] ',a)
        if w in [v.strip() for v in p[2].split(';')] or w in en: print(' ',p[1],p[2],'=',', '.join(en),'|',g[:140])
def meklet(w,c=None):
    c=c or sqlite3.connect(DB); r=[]
    for v in dict.fromkeys([w,w.lower(),w[:1].upper()+w[1:]]):
        r+=c.execute('select distinct lemma,tag from m where forma=?',(v,)).fetchall()
    return r
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='taisi': taisi()
    elif a[0]=='--wn':
        for w in a[1:]: print(w); wn(w)
    else:
        c=sqlite3.connect(DB)
        if a[0]=='--p':
            for w in a[1:]: print(w,'|',' '.join(f'{f}/{t}' for f,t in c.execute('select distinct forma,tag from m where lemma=?',(w,))) or 'NAV')
        else:
            for w in a:
                d={}
                for l,t in meklet(w,c): d.setdefault(l,[]).append(t)
                print(w,'→',' ; '.join(f'{l} ({" ".join(sorted(set(t)))})' for l,t in d.items()) or 'NAV')
