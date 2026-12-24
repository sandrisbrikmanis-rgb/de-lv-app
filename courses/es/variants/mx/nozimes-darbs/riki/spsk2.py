import sys,os,re; L=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/home/claude/sv/courses/es/tools')
import mx_nozimes_buve as B
LV,_=B.salikt('lv'); LB=B.X.load('lv'); ZZ={(r[1],r[2]) for r in B.G if r[0]=='Z'}
W=re.compile(r"(?<!\w)(móvil(?:es)?|pisos|bloque|judías?|pañuelo de papel|cog\w+|cojo|coja|conduc\w+|carné|papeletas?|billetes?|entradas?|gafas|zumos?|patatas?|ordenador\w*|grifos?|neveras?|frigorífico|tartas?|aparc\w+|enfad\w+|bolígrafos?|jersey|vaqueros?|cerillas?|sellos?|vídeos?|fontanero|melocotón|bocadillos?|autocar|metro|zapatillas|chaquetas?|cazadora|camisetas?|bañador|piscina|suelo|planta|alquil\w+|habitaci\w+|salón|billar|matrícula|instituto|deberes|suspend\w+|catear|fregar|lavabo|servicios?|aseos?|váter|manzanas?|acera|atasco|gasolinera|rotonda|arcén|maletero|volante|taquillas?|consigna|andén|pendientes?|cremallera|cordón|cordones|lazo|sartén|cazo|olla|bandeja|cubo|goma|cola|celo|tiritas?|escayola|esparadrapo|consulta|nata|gamba|guisantes?|tomates?|cacahuetes?|pimientos?|maíz|plátano|fresa|aguacate|vosotros|os|[a-z]+(?:áis|éis)|echar de menos|tío|tía|guay|vale|majo|chulo|pasta|parado|dependiente|contable|camarer[oa]|azafat[oa]|canguro|alcalde|correos|fiesta|comisaría|DNI|la radio|el pijama|el mayor|marrón|rubio|estropead\w+|estrope\w+|averiad\w+|quitar|ducha\w*|fiambre|escaparate|rebajas|tique|factura|propina|cuarto de baño|dormitorio|ático|portal|trastero|farola|buzón|persiana|enchufe|bombilla|mechero|cristal|hoja de reclamaciones|reclamaciones)(?!\w)")
# vārdi, kas Meksikā der tajā nozīmē, tiek skatīti ar roku: rāda tikai rindas, kur vārda NAV LV tās pašas kartītes tekstā
for l in L:
    R,_=B.salikt(l); base=B.X.load(l); 
    ks=set(R)
    for k in base:
        if k in R: q={n:R[k][n] for n in 'xti'}; lv={n:LV[k][n] for n in 'xti'}; h=R[k]['es']
        elif k in ZZ: continue
        else: q={n:base[k][1][n.upper()] for n in 'xti'}; lv={n:LB[k][1][n.upper()] for n in 'xti'}; h=k[1]
        t=' '.join(sum(lv.values(),[])+LB[k][1]['E']+LB[k][1]['C']+[h]).replace('*','')
        for n in 'xti':
            for j,s in enumerate(q[n]):
                for z in re.findall(r'\*([^*]+)\*|[„“"«‘]([^”“"»’]+)',s):
                    z0=z[0]
                    for m in W.finditer(z0):
                        if not re.search(r'(?<!\w)'+re.escape(m[0])+r'(?!\w)',t): k in R or print(f'NEMAIN {l} {k[0]}|{k[1]} {n}{j} «{m[0]}» {s}')
