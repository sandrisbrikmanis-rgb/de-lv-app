import pdfplumber,collections,re,json,sys
CFG={'A1':('/tmp/goethe/A1_SD1_Wortliste_02.pdf',[(138,232)]),
     'A2':('/tmp/goethe/Goethe-Zertifikat_A2_Wortliste.pdf',[(28,102),(298,372)]),
     'B1':('/tmp/goethe/Goethe-Zertifikat_B1_Wortliste.pdf',[(28,128),(303,405)])}
out={}
for lvl,(f,bands) in CFG.items():
    heads=[]
    with pdfplumber.open(f) as p:
        for pi,pg in enumerate(p.pages):
            txt=pg.extract_text() or ''
            ws=pg.extract_words()
            for (a,b) in bands:
                lines=collections.defaultdict(list)
                for w in ws:
                    if a<=w['x0']<b and w['top']>60 and w['top']<pg.height-50: lines[round(w['top']/2)].append(w)
                seq=[' '.join(x['text'] for x in sorted(L,key=lambda w:w['x0'])) for t,L in sorted(lines.items())]
                cont=False
                for s in seq:
                    if not cont: heads.append((pi+1,s))
                    else: heads[-1]=(heads[-1][0],heads[-1][1]+' '+s)
                    cont=s.rstrip().endswith((',','-','/'))
    out[lvl]=heads
    print(lvl,len(heads))
json.dump(out,open('/home/claude/goethe_raw.json','w'),ensure_ascii=False)
