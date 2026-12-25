import glob,os,re,difflib
D='2026-12-25';o=['vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums'];n=0
def d(a,b):
    W=lambda s:re.findall(r"[\w-]+",re.sub(r'\*[^*]*\*','',s).replace('_',''))
    x,y=W(a),W(b)
    r=[(' '.join(x[i:j]),' '.join(y[k:l])) for t,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal'];r=list(dict.fromkeys(r))
    return '; '.join(p for p,_ in r),'; '.join(q for _,q in r)
for v in('vard1f','vard2f'):
    for p in sorted(glob.glob(f'kt/lt/{v}/*.tsv')):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)<5:continue
            a,b=d(x[2],x[3]);n+=1;o.append(f"{a}\t\tEN kartītes (LT) {os.path.basename(p)[:-4]} {x[0]}\tlabots\t{b}\t{x[4]}\t{D}")
for s in open('kt/lt/vard1f-nod.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>3:a,b=d(x[1],x[2]);n+=1;o.append(f"{a}\t{x[0]}\tEN nodarbības (LT)\tlabots\t{b}\t{x[3]}\t{D}")
for x in (l.rstrip('\n').split('\t') for l in open('kt/lt/noraiditi-nod.tsv')):o.append(f"{x[1]}\t{x[0]}\tEN nodarbības (LT)\tatstāts\t{x[2]}\t{x[-1]}\t{D}")
AP={l.split('\t')[0] for l in open('kt/lt/claude-avoti.tsv')}|{'tūbelė','skiepas','rezervacija (vietos užsakymas)','įžeidus'}
for s in open('kt/lt/vard1-nav.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>2 and x[0] not in AP:o.append(f"{x[0]}\t\tEN kartītes (LT) {x[1]}\tneapstiprināts, atstāts\t\t{x[2]}\t{D}")
open('bib/LT/parbauditie.tsv','w').write('\n'.join(o)+'\n');print(n,len(o)-1)
