"""MorphoDiTa: katrs teksts → vārdi ar pamatformu un SNK birku; sk/tag.json"""
import json,re,sktok
from ufal.morphodita import *
t=Tagger.load('sk/slovak-morfflex-pdt-170914/slovak-morfflex-pdt-170914.tagger');tk=t.newTokenizer()
def tag(s):
    f=Forms();l=TaggedLemmas();r=TokenRanges();tk.setText(s);o=[]
    while tk.nextSentence(f,r):
        t.tag(f,l);o.append([[f[i],l[i].lemma,l[i].tag,r[i].start] for i in range(len(f))])
    return o
if __name__=='__main__':
    U={}
    for x in list(sktok.cards())+list(sktok.lessons()):
        s=re.sub(r'\*[^*]*\*','to',re.sub(r'\{[^}]*\}',' ',x[4])).replace('_','')
        for part in ([s] if x[2]!='C' else s.split(' = ',1)):
            for q in ([part] if x[2]!='@' else part.split(' • ')):
                q=re.sub(r'\s+',' ',q).strip()
                if q:U.setdefault(q,[]).append(f'{x[0]}:{x[1]}')
    O={k:[v,tag(k)] for k,v in U.items()}
    json.dump(O,open('sk/tag.json','w'),ensure_ascii=False);print(len(O))
if __name__!='__main__':pass
