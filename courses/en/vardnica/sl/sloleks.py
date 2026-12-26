#!/usr/bin/env python3
"""Sloleks 3.0 (CJVT, CC BY-SA 4.0): visi slovēņu locījumi bez tīkla.
  python3 sloleks.py taisi <Sloleks.3.0.zip>   -> $S/sloleks.sqlite (tabula f: forma, lemma, skira, dzimte, msd, statuss)
  python3 sloleks.py <formas>                  forma -> pamatforma, vārdšķira, locījums (JOS kods)
  python3 sloleks.py --p <lemma>               visa paradigma
Zip (251 MB): https://www.clarin.si/repository/xmlui/bitstream/handle/11356/1745/Sloleks.3.0.zip  (atveras ar curl; atspiests 13 GB, tāpēc lasa plūsmā)
Statuss AUTOMATIC = locījumi izveidoti automātiski: normu nepierāda. „NAV” vēl nav kļūda. Nozīmi nedod."""
import sys,re,os,io,html,sqlite3,zipfile
S=os.environ.get('SLOLEKS','/home/claude/w/sl');B=S+'/sloleks.sqlite'
def taisi(z):
    if os.path.exists(B):os.remove(B)
    c=sqlite3.connect(B);c.execute('create table f(forma,lemma,skira,dzimte,msd,statuss)')
    Z=zipfile.ZipFile(z);n=0
    for x in sorted(Z.namelist()):
        if not re.search(r'sloleks_3\.0_\d+\.xml$',x):continue
        R=set();l=k=g=st=m='';orto=False
        for r in io.TextIOWrapper(Z.open(x),encoding='utf-8'):
            r=r.strip()
            if r.startswith('<status>'):st=r[8:-9];g=''
            elif r.startswith('<lemma>'):l=html.unescape(r[7:-8])
            elif r.startswith('<category>'):k=r[10:-11]
            elif r.startswith('<grammarFeature name="gender">') and not g:g=r[30:-17]
            elif r.startswith('<msd '):m=r[r.find('>')+1:-6]
            elif r.startswith('<orthography '):orto=True
            elif r=='<orthography>':orto=True
            elif r.startswith('</orthography>'):orto=False
            elif orto and r.startswith('<form>'):R.add((html.unescape(r[6:-7]).lower(),l,k,g,m,st))
        c.executemany('insert into f values(?,?,?,?,?,?)',R);n+=len(R)
    c.execute('create index i on f(forma)');c.execute('create index j on f(lemma)');c.commit();print(n,'formas')
if __name__=='__main__':
    a=sys.argv[1:]
    if not a:sys.exit(__doc__)
    if a[0]=='taisi':taisi(a[1]);sys.exit()
    c=sqlite3.connect(B)
    if a[0]=='--p':
        for r in c.execute('select msd,forma,skira,dzimte,statuss from f where lemma=? order by msd',(a[1],)):print(*r,sep='\t')
    else:
        for w in a:
            D={}
            for l,k,g,m,s in c.execute('select lemma,skira,dzimte,msd,statuss from f where forma=?',(w.lower(),)):D.setdefault((l,k,g,s),[]).append(m)
            print(w,'->','; '.join(f'{l} ({k} {g}, {s}): {",".join(sorted(m))}' for (l,k,g,s),m in D.items()) or 'NAV')
