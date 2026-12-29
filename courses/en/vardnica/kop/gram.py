"""python3 kop/gram.py <l>: saskaņa (dzimte, skaitlis, locījums, noteiktība) starp lietvārdu un tā artikulu/īpašības vārdu pēc spaCy; tikai norādes, katru izlasīt. → <l>/gram.txt"""
import sys;from pamats import *;import spacy
l=sys.argv[1];M={'gr':'el'}.get(l,l)+'_core_news_md';nlp=spacy.load(M,exclude=['ner'])
S=[]
for x in list(cards(l))+list(lessons(l)):
    t=x[4] if x[2]!='C' else x[4].split(' = ')[-1]
    if x[2]=='@':t=t.replace(' • ','. ')
    t=re.sub(r'\*[^*]*\*','X',re.sub(r'\{[^}]*\}','X',t)).replace('_','')
    if len(t.split())>1:S.append((f'{x[0]}:{x[1]} {x[2]} [{x[3][:18]}]',t))
F=dict(sv=('Gender','Number'),ro=('Gender','Number'),nl=('Gender','Number')).get(l,('Gender','Number','Case'))
O=[]
for d,(v,_) in nlp.pipe(((t,(v,t)) for v,t in S),as_tuples=True,batch_size=200):
    for t in d:
        if t.dep_ in('det','amod','nmod:poss','det:poss','ag','nk','poss') and t.head.pos_ in('NOUN',) and t.pos_ in('DET','ADJ','PRON') and t.text!='X':
            for f in F:
                a,b=set(t.morph.get(f)),set(t.head.morph.get(f))
                if a and b and not a&b and not('Com' in a|b and a|b&{'Masc','Fem'}):O.append((f,v,f'{t.text} … {t.head.text} ({"/".join(a)}≠{"/".join(b)})',d.text[max(0,t.idx-40):t.head.idx+50]));break
open(f'{l}/gram.txt','w').write('\n'.join('\t'.join(o) for o in O)+'\n');print(l,len(S),collections.Counter(o[0] for o in O))
