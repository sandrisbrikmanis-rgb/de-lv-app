import re,glob
n=0
for f in glob.glob('/home/claude/de-lv-app/courses/en/cards/tulk/is/*.txt'):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        c=re.sub(r'(^[XTI] |[.!?] )Um ((?:(?! (?:þýðir|merkir|er) )[^.*_:;!?]){2,60}) (þýðir|merkir|er) (\*)',r'\1Þegar talað er um \2 \3 \4',l)
        if c!=l:n+=1;L[i]=c;print(c[:150]) if n%6==0 else 0
    open(f,'w').write('\n'.join(L))
print(n)
