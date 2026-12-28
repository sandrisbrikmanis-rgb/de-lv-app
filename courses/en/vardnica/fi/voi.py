"""Voikko: forma → [(pamatforma, vārdšķira, apraksts, salikteņa daļas)] labākais pirmais"""
import libvoikko,functools,re
V=libvoikko.Voikko('fi')
KL={'nimisana':'N','laatusana':'A','nimisana_laatusana':'NA','teonsana':'V','seikkasana':'R','asemosana':'P','lukusana':'M','sidesana':'C','suhdesana':'S','huudahdussana':'I','etunimi':'Np','sukunimi':'Np','paikannimi':'Np','nimi':'Np','lyhenne':'L','etuliite':'E','kieltosana':'V'}
@functools.lru_cache(None)
def parts(wb):
    return [m[1] for m in re.finditer(r'\(([^)]*)\)',wb or '') if m[1] and not m[1].startswith('+')]
@functools.lru_cache(None)
def an(w):
    R=[];seen=set()
    for a in V.analyze(w):
        l=a.get('BASEFORM');k=KL.get(a.get('CLASS'),'?')
        if not l:continue
        t=' '.join(str(a[x]) for x in('SIJAMUOTO','NUMBER','PERSON','MOOD','TENSE','PARTICIPLE','COMPARISON','POSSESSIVE','NEGATIVE','FOCUS') if a.get(x) and a[x]!='false')
        p=parts(a.get('WORDBASES'));key=(l,k,t)
        if key in seen:continue
        seen.add(key);R.append((l,k,t,p))
    R.sort(key=lambda x:(len(x[3])+(2 if x[1]=='Np' and w==w.lower() else 0)-(1 if x[0].lower()==w.lower() else 0)*0.5))
    return R
