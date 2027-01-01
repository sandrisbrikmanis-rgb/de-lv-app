# Pieliek darba versijai dažus jaunus skaņas failus, nemainot esošos gabalus: no artefakta paņem data/ix-<v>.js (mape px), izveido jaunu gabalu un rādītāju (mape pub). Gabalu numuri jāielabo pašam.
import json,gzip,base64,os
os.makedirs('pub',exist_ok=True)
for v,c in(('es',119),('mx',112)):
    s=open(f'px/ix-{v}.js').read();a=json.loads(s[s.index('['):].rstrip().rstrip(';'));assert a[0]=='ES_AUDIO' and len(a)==2,len(a)
    d=json.loads(gzip.decompress(base64.b64decode(a[1])));n0=len(d['t']);mc=max(int(g.split()[0]) for g in d['g']);assert mc==c-1,mc
    buf=b''
    for l in open(f't/{v}.tsv').read().split('\n'):
        if not l:continue
        f,t=l.split('\t')[:2];assert t not in d['t'];b=open(f'cut01/{v}/{f}','rb').read();d['t'].append(t);d['g'].append(f'{c} {len(buf)} {len(b)}');buf+=b
    open(f'pub/{v}-{c}.mp3','wb').write(buf)
    a[1]=base64.b64encode(gzip.compress(json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(),9,mtime=0)).decode()
    open(f'pub/ix-{v}.js','w').write('window.ES_Z='+json.dumps(a,separators=(',',':'))+';\n');print(v,n0,len(d['t']),len(buf))
