"""classla: katrs teksts → vārdi ar pamatformu, MSD, atkarību; hr/tag.json {vieta:[[teksts,lemma,xpos,head,deprel,feats],..]}"""
import json,hrtok,classla,logging,re,sys,torch
torch.set_num_threads(2)
P=['tokenize','pos','lemma','depparse']
nlp=classla.Pipeline('hr',processors=','.join(P),verbose=False,use_gpu=False)
X=list(hrtok.cards())+list(hrtok.lessons());U={}
for x in X:
    t=re.sub(r'\*[^*]*\*','to',re.sub(r'\{[^}]*\}',' ',x[4])).replace('_','')
    for part in ([t] if x[2]!='C' else t.split(' = ',1)):
        for q in ([part] if x[2]!='@' else part.split(' • ')):U.setdefault(q.strip(),[]).append(f'{x[0]}:{x[1]}')
K=[k for k in U if k];O={}
print(len(K),flush=True)
B=150
for i in range(0,len(K),B):
    ch=K[i:i+B]
    d=nlp('\n\n'.join(re.sub(r'\s+',' ',c) for c in ch))
    o=[]
    for s in d.sentences:
        o.append([[w.text,w.lemma,w.xpos,w.head,w.deprel,w.feats] for w in s.words])
    O[i]={'k':ch,'s':o}
    if i%3000==0:print(i,flush=True)
json.dump({'U':U,'O':O},open('hr/tag.json','w'),ensure_ascii=False);print('gatavs')
