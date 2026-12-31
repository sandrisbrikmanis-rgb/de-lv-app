"""Spāņu A1–C2, teikumu un darbības vārdu dati un audio pilnajai darba versijai: python3 dati.py <izvades mape>
data/v-es.js, v-mx.js = spāņu puse; data/v-<l>.js = tulkojumi tajā pašā secībā; audio/<v>-NNN.mp3 = ap 1 MB gabali, data/ix-<v>.js = teksts -> [gabals, sākums, garums]."""
import sys,os,csv,glob,json,re
OUT=os.path.abspath(sys.argv[1]); C=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..'); os.chdir(C)
sys.path.insert(0,'tools'); from audio_saraksts import runa,sp
T=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
MP3=os.path.abspath(os.environ['ES_MP3']) if 'ES_MP3' in os.environ else 'audio/mp3'
F=['infinitivo','presente','indefinido','imperfecto','futuro','subjuntivo','participio']
def w(n,v,d): open(f'{OUT}/{n}.js','w',encoding='utf-8').write(f'window.{v}='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')
os.makedirs(OUT+'/data',exist_ok=True); os.makedirs(OUT+'/audio',exist_ok=True)
out={r['id']:r for f in sorted(glob.glob('work/out/es-*.tsv')) for r in T(f)}
W=T('lang/lv/vardi.tsv'); S=T('lang/lv/teikumi.tsv'); ids=[r['id'] for r in W]; six=[r['idx'] for r in S]
mv={r['id']:r['mx'] for r in T('variants/mx/vardi.tsv')}; mf={r['id']:r['daudzskaitlis'] for r in T('variants/mx/vardi-formas.tsv')}; mt={r['idx']:r['mx'] for r in T('variants/mx/teikumi.tsv')}
V=json.load(open('verbs/verbs-es.json')); VM=json.load(open('variants/mx/verbi.json'))['verbi']
vf=lambda x:[x['infinitivo']]+[x['forms'][k] or '' for k in F[1:]]
D={'es':{'w':[[r['id'],r['level'],r['es'],out[r['id']]['es_plural']] for r in W],'s':[[r['idx'],r['es']] for r in S],'v':[vf(x) for x in V]},
   'mx':{'w':[[r['id'],r['level'],mv.get(r['id'],r['es']),mf.get(r['id'],out[r['id']]['es_plural'])] for r in W],'s':[[r['idx'],mt.get(r['idx'],r['es'])] for r in S],'v':[vf(x) for x in VM]}}
for n in D: w('data/v-'+n,'ES_V',D[n])
langs=sorted(d for d in os.listdir('lang') if re.fullmatch('[a-z]{2}',d)); assert len(langs)==32
for l in langs:
    a=T(f'lang/{l}/vardi.tsv'); b=T(f'lang/{l}/teikumi.tsv'); g={r['id']:r['glosa'].strip() for r in a}; h={r['idx']:r['teikums'].strip() for r in b}
    assert set(g)==set(ids) and set(h)==set(six) and all(g.values()) and all(h.values()),l
    assert all(r['es']==q['es'] for r,q in zip(sorted(a,key=lambda r:r['id']),sorted(W,key=lambda r:r['id']))),l
    vb=json.load(open(f'lang/{l}/verbi.json')); L={x['infinitivo']['es']:[next((v for q,v in (x[k] or {}).items() if q!='es'),'') for k in F] for x in vb}
    assert [x['infinitivo']['es'] for x in vb]==[x['infinitivo'] for x in V],l
    for r in T(f'variants/mx/verbi-lang/{l}.tsv'): L[r['es']]=[r[k] for k in F]
    for x in V+VM: assert all(bool(a)==bool(b) for a,b in zip(vf(x),L[x['infinitivo']])),(l,x['infinitivo'],vf(x),L[x['infinitivo']])
    w('data/v-'+l,'ES_G',{'w':[g[i] for i in ids],'s':[h[i] for i in six],'v':[L[x['infinitivo']] for x in V],'vm':[L[x['infinitivo']] for x in VM],'wm':{str(ids.index(r['id'])):r['glosa'] for r in T('variants/mx/glosas.tsv') if r['valoda']==l}})   # wm: Meksikas vārdam cita glosa
for n in D:
    IX={}; buf=b''; c=1; tot=0; miss=[]
    L=[x.split('\t') for x in open(f'audio/{n}.tsv',encoding='utf-8').read().split('\n') if x]
    for f,t in L:
        b=open(f'{MP3}/{n}/{f}','rb').read()
        if len(buf)+len(b)>1000000: open(f'{OUT}/audio/{n}-{c:03}.mp3','wb').write(buf); buf=b''; c+=1
        IX[t]=[c,len(buf),len(b)]; buf+=b; tot+=len(b)
    open(f'{OUT}/audio/{n}-{c:03}.mp3','wb').write(buf)
    for r in D[n]['w']:
        for x in sp(r[2])+sp(r[3]):
            if runa(x) not in IX: miss.append(x)
    for r in D[n]['s']:
        for x in sp(r[1]):
            if runa(x) not in IX: miss.append(x)
    gaida=set(open('audio/vel-jaierunat.txt',encoding='utf-8').read().split('\n'))   # vēl neierunātie: kartītei nav skaņas pogas
    assert not set(miss)-gaida,(n,sorted(set(miss)-gaida)); print(n,'vēl jāierunā',sorted(set(miss)))
    w('data/ix-'+n,'ES_AUDIO',{'t':list(IX),'g':[' '.join(map(str,x)) for x in IX.values()]}); print(n,'audio',len(IX),'teksti',c,'gabali',round(tot/1e6,1),'MB; visiem vārdiem, daudzskaitļiem un teikumiem skaņa ir')
