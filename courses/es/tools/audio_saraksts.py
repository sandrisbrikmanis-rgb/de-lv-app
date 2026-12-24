"""Audio saraksts abiem variantiem (tas pats tvērums kā vācu kursam: vārdi, daudzskaitļi, darbības vārdi, 796 teikumi, skaidrojošo kartīšu virsraksti).
python3 tools/audio_saraksts.py -> audio/es.tsv, audio/mx.tsv: fails ⇥ ko ierunā. Fails = sha1(runājamais teksts)[:12].mp3, tāpēc nemainīts teksts nav jāieraksta otrreiz."""
import csv,glob,re,json,hashlib,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
T=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
sp=lambda s:[x.strip() for x in (s or '').split('•') if x.strip()]
def runa(s):
    "el/la cura -> el cura, la cura; camarero/a u. tml. pārbauda atsevišķi"
    m=re.match(r'^(el|un|los)/(la|una|las) (.+)$',s)
    if m: return f'{m[1]} {m[3]}, {m[2]} {m[3]}'
    return re.sub(r'\s*\([^)]*\)','',s).replace('…','').strip()
def fails(t): return hashlib.sha1(t.encode()).hexdigest()[:12]+'.mp3'
def main():
    out={}
    for f in sorted(glob.glob('work/out/es-*.tsv')):
        for r in T(f): out[r['id']]=r
    voc=T('lang/lv/vardi.tsv'); teik=T('lang/lv/teikumi.tsv')
    mv={r['id']:r['mx'] for r in T('variants/mx/vardi.tsv')}; mf={r['id']:r['daudzskaitlis'] for r in T('variants/mx/vardi-formas.tsv')}; mt={r['idx']:r['mx'] for r in T('variants/mx/teikumi.tsv')}
    K=[k for f in sorted(glob.glob('cards/nozimes/lv/*.json')) for k in json.load(open(f))]
    M=json.load(open('variants/mx/nozimes/lv.json')); MK={f"{k['id']}|{k['es']}":k.get('mx') for k in M['kartites']}
    vb=lambda p:[x['infinitivo'] for x in (lambda d:d if isinstance(d,list) else d.get('verbs') or d.get('verbi') or list(d.values()))(json.load(open(p)))]
    for n in('es','mx'):
        L={}
        def add(k,s):
            for x in sp(s):
                t=runa(x)
                if t: L.setdefault(t,k)
        for r in voc:
            i=r['id']; m=n=='mx'
            add('vārds',mv.get(i,r['es']) if m else r['es']); add('daudzskaitlis',mf[i] if m and i in mf else out[i]['es_plural'])
        for r in teik: add('teikums',mt.get(r['idx'],r['es']) if n=='mx' else r['es'])
        for v in vb('variants/mx/verbi.json' if n=='mx' else 'verbs/verbs-es.json'): add('darbības vārds',v)
        for k in K:
            q=f"{k['id']}|{k['es']}"
            if n=='mx' and q in M['nerada']: continue
            add('kartīte',(MK.get(q) if n=='mx' else None) or k['es'])
        F={}
        for t in L: assert F.setdefault(fails(t),t)==t
        open(f'audio/{n}.tsv','w',encoding='utf-8').write(''.join(f'{fails(t)}\t{t}\n' for t in L))
        import collections; print(n,len(L),'ieraksti',sum(map(len,L)),'zīmes',dict(collections.Counter(L.values())),'jāpārskata:',[t for t in L if re.search(r'[/()\d*_=+]|\.\.',t)][:40])
if __name__=='__main__': main()
