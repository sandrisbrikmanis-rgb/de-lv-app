import sys,re,json
sys.argv=['x'];sys.path.insert(0,'/home/claude/sv/courses/es/tools')
import mx_nozimes_buve as B, glob,collections
src=open('/home/claude/w/mxt/spsk.py').read(); W=eval('re.compile('+re.search(r'W=re\.compile\((r".*?")\)\n',src,re.S)[1]+')')
X=re.compile(r"(?<!\w)(tiza|notas?|habitación|ordenador\w*|coches?|billetes?|móvil|alquil\w+|papeleta|camarer\w+|zumo|piso|gafas|tarta|coger|conducir|aparcar|enfad\w+|patata|judías?|melocotón|sello|sellos|carné|carnet|deberes|instituto|cuadro|matrícula|bañador|jersey|ascensor|grifo|cubo|chaval|maleta|falda|echar|ratón|vídeo|césped|albornoz|baraja|bote|caña|chándal|nevera|manta|mando|abrigo|autobús|metro|plancha|a gusto|aseos?)(?!\w)")
LV,_=B.salikt('lv'); LB=B.X.load('lv'); ZZ={(r[1],r[2]) for r in B.G if r[0]=='Z'}
out=collections.defaultdict(list)
for l in 'de en ru tr uk pl hr sk sr cs bs mk bg sv fi sl da gr nb nl nn lt is et hu ro pt it fr sq lb'.split():
    R,_=B.salikt(l); base=B.X.load(l)
    for k in base:
        if k in ZZ: continue
        if k in R:
            q={n:R[k][n] for n in 'xti'}; v=LV[k]; t=' '.join(sum((v[n] for n in 'xti'),[])+[a for a,_ in v['e']]+[c[0]+' '+c[2] for c in v['c']]+[v['es'],R[k]['es']])
        else:
            q={n:base[k][1][n.upper()] for n in 'xti'}; v=LB[k][1]; t=' '.join(sum((v[n] for n in 'XTI'),[])+v['E']+v['C']+[k[1]])
        t=t.replace('*','')
        for n in 'xti':
            for j,s in enumerate(q[n]):
                for z in re.findall(r'\*([^*]+)\*',s):
                    for P in (W,X):
                        for m in P.finditer(z):
                            if not re.search(r'(?<!\w)'+re.escape(m[0])+r'(?!\w)',t): out[(k[0]+'|'+k[1],n+str(j),m[0])].append((l,s,k in R))
for k,v in sorted(out.items()): print(k,' '.join(a[0] for a in v),'' if v[0][2] else 'NEMAIN','|',v[0][1][:200])
