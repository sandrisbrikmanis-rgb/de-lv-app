"""Katrai partijai: kuras rindas satur britu vārdu/rakstību (variants/us/cards/zimes/k-NN.txt)."""
import re,glob,os
from spylls.hunspell import Dictionary as D
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
us=D.from_files('/home/claude/w/hs/en_US' if os.path.exists('/home/claude/w/hs/en_US.dic') else glob.glob('/home/claude/w/hs/**/en_US.dic',recursive=True)[0][:-4])
gb=D.from_files(glob.glob('/home/claude/w/hs/**/en_GB.dic',recursive=True)[0][:-4])
base={}
for f in glob.glob('work/out/en-*.tsv'):
    for l in list(open(f))[1:]:
        x=l.split('\t');base[x[0]]=x[2]
P={}
for l in list(open('variants/us/vardi.tsv'))[0:]:
    x=l.rstrip('\n').split('\t')
    if len(x)<3 or x[0]=='id':continue
    g=x[1].split(' • ');u=x[2].split(' • ')
    for a in g:
        if a not in u and len(a)>2:P[a]=x[2]
EX={'at the weekend':'on the weekend','at weekends':'on weekends','mum':'mom','shop':'store','flat':'apartment','holiday':'vacation','film':'movie','lift':'elevator','autumn':'fall','trousers':'pants','lorry':'truck','motorway':'highway','petrol':'gas','rubbish':'trash','bin':'trash can','queue':'line','biscuit':'cookie','sweets':'candy','tin':'can','jumper':'sweater','trainers':'sneakers','cooker':'stove','garden':'yard (pie mājas)','pavement':'sidewalk','car park':'parking lot','football':'soccer','post':'mail','postman':'mailman','chemist':'pharmacy','headmaster':'principal','maths':'math','timetable':'schedule','tap':'faucet','torch':'flashlight','cinema':'movie theater','fortnight':'two weeks','grandad':'grandpa','granny':'grandma','pound':'dollar','pounds':'dollars','mobile':'cell phone','have got':'have','has got':'has','ill':'sick','cupboard':'cabinet/closet','wardrobe':'closet','railway':'railroad','bank holiday':'public holiday','carriage':'car','nappy':'diaper','crisps':'chips','chips':'fries','aubergine':'eggplant','courgette':'zucchini','mince':'ground beef','barrister':'lawyer','marks':'grades','term':'semester','head teacher':'principal','ground floor':'first floor','first floor':'second floor','second floor':'third floor','third floor':'fourth floor','fourth floor':'fifth floor','fifth floor':'sixth floor','luggage':'baggage','taxi':'cab/taxi','parcel':'package','towards':'toward','shan\'t':'will not'}
P.update(EX);keys=sorted(P,key=len,reverse=True)
rx=re.compile(r"(?<![\w'])("+'|'.join(map(re.escape,keys))+r")(s|es)?(?![\w])",re.I)
tot=0
for f in sorted(glob.glob('cards/txt/*.txt')):
    o=[];w=''
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if l.startswith('@ '):
            w=l[2:].split(' | ')[0]
            if '(GB)' in l or '(ASV)' in l:o.append(f'{n}\t{w}\tVIRSRAKSTS\t{l}')
            continue
        t=l.replace('*','').replace('_','')
        en=''
        if l[:1]=='E':en=t[2:].split(' = ')[0]
        elif l[:1]=='C':p=t[2:].split(' = ');en=p[0]+' . '+p[2].split(' – ')[0]
        elif l[:1] in 'XTI':en=' . '.join(re.findall(r'\*([^*]+)\*',l))
        h=set(m[0].lower()+' → '+P.get(m[0].lower(),P.get(m[1].lower(),'?')) for m in rx.finditer(en))
        h|={x+' (rakstība)' for x in re.findall(r"[A-Za-z]+",en) if len(x)>3 and not us.lookup(x) and gb.lookup(x)}
        if re.search(r'[Bb]rit|Lielbrit|[Aa]merik|ASV|\(GB\)',t):h.add('GB/ASV piezīme')
        if h:o.append(f'{n}\t{w}\t{"; ".join(sorted(h))}\t{l}');tot+=1
    open('variants/us/cards/zimes/'+os.path.basename(f),'w').write('\n'.join(o)+'\n')
print(tot)
