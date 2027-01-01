"""Angļu A1–C2, teikumu, darbības vārdu un kartīšu dati darba versijai: python3 dati.py <izvades mape>
v-gb.js, v-us.js = angļu puse; v-<l>.js = tulkojumi tajā pašā secībā; k-gb.js, k-us.js = kartīšu angļu puse; k-<l>.js, k-<l>-us.js = kartīšu tulkojumi ar zīmēm *zils* _violets_.
audio/<v>-NNN.mp3 = ap 2 MB gabali no courses/en/audio/mp3 (vai EN_MP3=<mape>); ix-<v>.js = atslēga -> gabals, sākums, garums; o = vārdi ar otru izrunu."""
import sys,os,csv,glob,json,re
OUT=os.path.abspath(sys.argv[1]);C=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');os.chdir(C);sys.path.insert(0,'tools')
T=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
F=['infinitive','present','continuous','past','perfect','future','participle']
def w(n,v,d):open(f'{OUT}/data/{n}.js','w',encoding='utf-8').write(f'window.{v}='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')
os.makedirs(OUT+'/data',exist_ok=True)
out={r['id']:r for f in sorted(glob.glob('work/out/en-*.tsv')) for r in T(f)}
W=T('lang/lv/vardi.tsv');S=T('lang/lv/teikumi.tsv');ids=[r['id'] for r in W];six=[r['idx'] for r in S]
US={r['id']:r for r in T('variants/us/vardi-formas.tsv')};UT={r['idx']:r['us'] for r in T('variants/us/teikumi.tsv')};assert set(UT)<=set(six) and set(US)<=set(ids),(set(US)-set(ids),set(UT)-set(six))
V=json.load(open('verbs/verbs-en.json'));UV={x['id']:x for x in json.load(open('variants/us/verbi.json'))}
vf=lambda x:[x['infinitive']]+[x['forms'][k] or '' for k in F[1:]]
D={'gb':{'w':[[r['id'],r['level'],r['en'],out[r['id']]['en_plural']] for r in W],'s':[[r['idx'],r['en']] for r in S],'v':[vf(x) for x in V]},
   'us':{'w':[[r['id'],r['level'],US[r['id']]['us'] if r['id'] in US else r['en'],US[r['id']]['daudzskaitlis'] if r['id'] in US else out[r['id']]['en_plural']] for r in W],'s':[[r['idx'],UT.get(r['idx'],r['en'])] for r in S],'v':[vf(UV.get(x['id'],x)) for x in V]}}
for n in D:w('v-'+n,'EN_V',D[n])
langs=sorted(d for d in os.listdir('lang') if re.fullmatch('[a-z]{2}',d));assert len(langs)==32
for l in langs:
    a=T(f'lang/{l}/vardi.tsv');b=T(f'lang/{l}/teikumi.tsv');g={r['id']:r['glosa'].strip() for r in a};h={r['idx']:r['teikums'].strip() for r in b}
    assert set(g)==set(ids) and set(h)==set(six) and all(g.values()) and all(h.values()),l
    X={r['id']:r['en'] for r in W};assert all(r['en']==X[r['id']] for r in a),(l,[(r['id'],r['en'],X[r['id']]) for r in a if r['en']!=X[r['id']]][:5])
    vb={x['id']:x for x in json.load(open(f'lang/{l}/verbi.json'))};assert set(vb)=={x['id'] for x in V},l
    v=[[(vb[x['id']][k] or {}).get(l,'') if isinstance(vb[x['id']][k],dict) else '' for k in F] for x in V]
    for x,y in zip(V,v):
        assert all(q for p,q in zip(vf(x),y) if p),(l,x['infinitive'],vf(x),y)
        for i,p in enumerate(vf(x)):
            if not p:y[i]=''   # hear, know …: ilgstošās formas nav
    w('v-'+l,'EN_G',{'w':[g[i] for i in ids],'s':[h[i] for i in six],'v':v})
# kartītes: teksts ar krāsu zīmēm no cards/tulk un variants/us/cards/build; salīdzina ar gatavajiem cards/<l>/kartites-*.json
import cards_i18n as K
strip=lambda s:re.sub(r'[*_]','',s);GR=list(K.groups());me={v:json.load(open(f'{K.BU}kartites-{v}.json')) for v in('gb','us')};key=lambda h:(h[0],h[1])
def salikt(l):
    def rd(n):
        if l=='lv' or not os.path.exists(f'{K.T}src/{n}.txt'):return {}
        a,b=K.parse(f'{K.T}src/{n}.txt'),K.parse(f'{K.T}{l}/{n}.txt');assert [x[0][0] for x in a]==[x[0][0].strip() for x in b],(l,n)
        return {key(x[0]):(x[1],y[0][1].strip(),[q[2:].strip() for q in y[1]]) for x,y in zip(a,b)}
    o={'gb':{},'us':{}}
    for b,G,U in GR:
        tg,tu=rd(b),rd('us-'+b)
        for v,H in(('gb',G),('us',U)):
            for h,L in H:
                k=key(h)
                if l=='lv':o[v][k]=(h,L,h[3],[K.lvp(x)[2:].strip() for x in L]);continue
                m={}
                if k in tg:m={K.lvp(x):t for x,t in zip(tg[k][0],tg[k][2])}
                if v=='us' and k in tu:m.update({K.lvp(x):t for x,t in zip(tu[k][0],tu[k][2])})
                o[v][k]=(h,L,(tu if v=='us' and k in tu else tg)[k][1],[m[K.lvp(x)] for x in L])
    return o
lvc={'gb':me['gb'],'us':me['us']}
for l in langs:
    o=salikt(l)
    for v in o:
        J=lvc[v] if l=='lv' else json.load(open(f'cards/{l}/kartites-{v}.json'));en=[];tr=[]
        for c in J:
            h,L,t,R=o[v][c['en'],c['id']];P={q:[(x,y) for x,y in zip(L,R) if x[0]==q] for q in 'XECTI'}
            cs=[(x[2:].split(' = '),y.split(' = ')) for x,y in P['C']]
            en.append([c['ids'],c['level'],c['en'],[x[2:].split(' = ')[0] for x,_ in P['E']],[[a[0],a[2].split(' – ',1)[0]] for a,_ in cs]])
            tr.append([t,[y for _,y in P['X']],[y for _,y in P['E']],[[z[0].strip(),z[1].strip()] for _,z in cs],[y for _,y in P['T']],[y for _,y in P['I']]])
            q=tr[-1];e=en[-1]
            assert t==c['translation'] and [strip(x) for x in q[1]]==c['explanation'] and [strip(x) for x in q[4]]==c['tip'] and [strip(x) for x in q[5]]==c['important'],(l,v,c['en'])
            assert [(strip(a),strip(b)) for a,b in zip(e[3],q[2])]==[(x['en'],x['lv']) for x in c['examples']] and [(a[0],b[0],a[1]+' – '+b[1]) for a,b in zip(e[4],q[3])]==[(x['word'],x['meaning'],x['example']) for x in c['comparison']],(l,v,c['en'])
        if l=='bg':D[v]['k']=en;w('k-'+v,'EN_KE',en)
        assert en==D[v]['k'],(l,v)
        w('k-'+l+('-us' if v=='us' else ''),'EN_K',tr)
# skaņa
from audio_saraksts import runa,sp
MP3=os.path.abspath(os.environ['EN_MP3']) if 'EN_MP3' in os.environ else 'audio/mp3'
os.makedirs(OUT+'/audio',exist_ok=True);OT=json.load(open('audio/otras.json'))
for n in D:
    IX={};buf=b'';c=1;tot=0
    for f,t,_ in (x.split('\t') for x in open(f'audio/{n}.tsv',encoding='utf-8').read().split('\n') if x):
        b=open(f'{MP3}/{n}/{f}','rb').read()
        if len(buf)+len(b)>2000000:open(f'{OUT}/audio/{n}-{c:03}.mp3','wb').write(buf);buf=b'';c+=1
        IX[t]=[c,len(buf),len(b)];buf+=b;tot+=len(b)
    open(f'{OUT}/audio/{n}-{c:03}.mp3','wb').write(buf)
    at=lambda i,x:runa(x)+'#2' if OT.get(i)==runa(x)+'#2' else runa(x)   # tāpat kā EnAudio.src ar tag
    miss={x for r in D[n]['w'] for k,t in(('v:',r[2]),('d:',r[3])) for x in sp(t) if at(k+r[0],x) not in IX}|{x for r in D[n]['s'] for x in sp(r[1]) if runa(x) not in IX}|{k for k in OT.values() if k not in IX and n=='gb'}
    assert not miss,(n,sorted(miss))
    w('ix-'+n,'EN_AUDIO',{'t':list(IX),'g':[' '.join(map(str,x)) for x in IX.values()],'o':{k:x for k,x in OT.items() if x in IX}});print(n,'audio',len(IX),'teksti',c,'gabali',round(tot/1e6,1),'MB; visiem vārdiem, daudzskaitļiem un teikumiem skaņa ir')
print('vārdi',len(W),'teikumi',len(S),'darbības vārdi',len(V),'kartītes',[len(D[v]['k']) for v in D],'valodas',len(langs))
