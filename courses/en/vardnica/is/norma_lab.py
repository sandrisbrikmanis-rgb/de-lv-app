"""BÍN atzīme 4 -> pareizā rakstība (kt/is/norma/*.tsv)"""
import re,glob,os
D='/home/claude/de-lv-app/courses/en/cards/tulk/is/'
M=[(r'([Kk])ótilett',r'\1ótelett','kótiletta → kóteletta (BÍN 14208)'),(r'([Pp])ýramíd',r'\1íramíd','pýramídi → píramídi (BÍN 7758)'),(r'([Pp])íts',r'\1its','pítsa → pitsa (BÍN 14422)'),(r'([Rr])únnstykk',r'\1únstykk','rúnnstykki → rúnstykki (BÍN 64353)'),(r'sentímet','sentimet','sentímetri → sentimetri (BÍN 109775)'),(r'maríjúana','marijúana','maríjúana → marijúana (BÍN 4288)'),(r'eða kúrena\b','eða kúrenna','kúrena → kúrenna (BÍN 14228)'),(r'\binternet','Internet','internet → Internet (BÍN 396763)'),(r'([Cc])hilipipar',r'\1hili-pipar','chilipipar → chili-pipar (BÍN 479953)')]
n=0
for f in sorted(glob.glob(D+'*.txt')):
    en='';o=[]
    for s in open(f):
        s=s.rstrip('\n')
        if s[:2]=='@ ':en=s[2:].split(' | ')[0]
        if not re.match('[@XECTI] ',s):continue
        P=re.split(r'(\*[^*]*\*)',s);w=[]
        for a,b,c in M:
            for i in range(0,len(P),2):
                q=re.sub(a,b,P[i])
                if q!=P[i]:P[i]=q;w.append(c)
        if w:o.append('\t'.join([en,'A',s,''.join(P),'; '.join(dict.fromkeys(w))+': BÍN veco rakstību atzīmē kā nepareizu (atzīme 4) un norāda uz jauno']));n+=1
    if o:open(f'kt/is/norma/{os.path.basename(f)[:-4]}.tsv','w').write('\n'.join(o)+'\n')
print(n)
