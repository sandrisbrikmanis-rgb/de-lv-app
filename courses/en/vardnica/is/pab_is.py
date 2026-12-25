import glob,os,re
D='2026-12-25';o=['vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums'];n=0
def d(a,b):
    W=lambda s:re.findall(r"[\w-]+",re.sub(r'\*[^*]*\*','',s).replace('_',''))
    x,y=W(a),W(b);import difflib
    r=[(' '.join(x[i:j]),' '.join(y[k:l])) for t,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal'];r=list(dict.fromkeys(r))
    return '; '.join(p for p,_ in r),'; '.join(q for _,q in r)
for v in('vard1f','vard2f'):
    for p in sorted(glob.glob(f'kt/is/{v}/*.tsv')):
        for s in open(p):
            x=s.rstrip('\n').split('\t');a,b=d(x[2],x[3]);n+=1;o.append(f"{a}\t\tEN kartītes (IS) {os.path.basename(p)[:-4]} {x[0]}\tlabots\t{b}\t{x[4]}\t{D}")
for s in open('kt/is/vard1f-nod.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>3:a,b=d(x[1],x[2]);n+=1;o.append(f"{a}\t{x[0]}\tEN nodarbības (IS) lesson-07\tlabots\t{b}\t{x[3]}\t{D}")
o.append(f"tengiskaut\t\tEN kartītes (IS) k-17 terminal\tatstāts\t\tieteikts „póll”; skaut = Pol (IS–DE), tengi+skaut caurskatāms saliktenis, kļūda nav pierādīta\t{D}")
for s in open('kt/is/vard1-nav.tsv'):
    x=s.rstrip('\n').split('\t')
    if len(x)>2 and not x[0].startswith(('sólarkrem','jardi (')):o.append(f"{x[0]}\t\tEN kartītes (IS) {x[1]}\tneapstiprināts, atstāts\t\t{x[2]}\t{D}")
open('bib/IS/parbauditie.tsv','w').write('\n'.join(o)+'\n');print(n,len(o)-1)
