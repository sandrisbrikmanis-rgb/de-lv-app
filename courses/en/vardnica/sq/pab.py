import glob,os
o=['vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums'];D='2026-12-25';import re
M=[('çorape','çorap',r'[çÇ]orap'),('arush','arushkë (lodër); prej pelushi','arush'),('komik (libër / vizatim komik)','komiks','komik'),('dopio','dysh','dopio'),('lejla, e purpurt (violets)','vjollcë','lejla'),('libëror','libror','libërore'),('bjond','biond','bjond'),('laragë','pullë','laragë'),('tavëll','tavllë','tavëll'),('zmerile','smerile','zmerile'),('trampë','trambë','trampë'),('kukafshehti','kukafshehthi','kukafshehti'),('Britani e Madhe (iekavās)','Britania e Madhe','Britani e Madhe'),('banjo','banja','banjo'),('poterë','potere','[Pp]oter'),('zgarë','skarë','[Zz]gar'),('tiranta','tiranda','tiranta'),('njëqind vjeçare','njëqindvjeçare','njëqind vjeçar'),('strikt','i rreptë','strikt'),('pagure','pagur','[Pp]agur'),('pion (šahs)','ushtar','[Pp]ion'),('mumje','mumie','[Mm]umj'),('skaner (izmeklējums)','skanim','skaner'),('torre (šahs)','kala','_torre_'),('korrent ajri','rrymë ajri','[Kk]orrent')]
n=0
for d in('vard1f','vard2f'):
    for p in sorted(glob.glob(f'kt/sq/{d}/*.tsv')):
        for s in open(p):
            x=s.rstrip('\n').split('\t');m=next((q for q in M if re.search(q[2],x[2])),None)
            if not m:print('?',x[:3]);continue
            n+=1;o.append(f"{m[0]}\t\tEN kartītes (SQ) {os.path.basename(p)[:-4]} {x[0]}\tlabots\t{m[1]}\t{x[4]}\t{D}")
o.append(f"orë (muri ose tavoline)\t1947\tEN nodarbības (SQ) lesson-21 watch, page-pronunciation clock\tlabots\torë (dore, xhepi ose muri)\tfjalorthi orë 4: „orë dore (xhepi, muri, tryeze)”; viena atslēga diviem angļu vārdiem\t{D}")
for s in open('kt/sq/noraiditi.tsv'):
    x=s.rstrip('\n').split('\t')
    if x[1] in('single','ash'):continue
    o.append(f"{x[4].split(' ')[0].rstrip(':')}\t\tEN kartītes (SQ) {x[0]} {x[1]}\tatstāts\t\t{x[4]}\t{D}")
o.append(f"shputë\t1071\tEN nodarbības (SQ) lesson-13 foot\tatstāts\t\tfjalorthi: shputë = pēdas apakša, bet nodarbība šķir leg (këmbë) un foot (shputë) arī teikumos; „këmbë” abus sajauktu\t{D}")
open('bib/SQ/parbauditie.tsv','w').write('\n'.join(o)+'\n');print(n,len(o)-1)
