import json,re,html,difflib
from galigi import main
from liek import apply
from parb import C
G=main(); M,ch,Z=apply(G)
W={
('la manzana','e3'):'Attālumu Meksikā mēra ar vārdu „cuadra”, bet pats kvartāls ir „manzana”.',
('rellenar','c0'):'Meksikā veidlapu parasti aizpilda ar „llenar”.',
('la cara','x1'):'„Tener mucha cara” ir Spānijas izteiciens; Meksikā saka „cara dura”.',
('cargar','t0'):'Meksikā „nest” saka bez vārda „con”: „cargar las maletas”.',('cargar','i0'):'Meksikā „nest” saka bez vārda „con”: „cargar las maletas”.',
('liso','x1'):'Meksikā par taisniem matiem parasti saka „lacio”.',
('el volante','x2'):'Meksikā parastie vārdi ir „olán” (volāns drēbēm) un „gallito” (badmintona volāns).',
('la ilusión','t0'):'„Hacer ilusión” ir Spānijas izteiciens; Meksikā saka „dar ilusión”.',
('el hecho','t0'):'Vārds der ne tikai par ēdienu, bet arī, piemēram, par mājasdarbu.',
('ingresar','x2'):'Meksikā par gulēšanu slimnīcā parasti saka „estar internado”.',
('apuntar','x2'):'Meksikā kursā parasti piesakās ar „inscribirse”.',
('elástico','c0'):'Gumija kā materiāls Meksikā ir „el hule”.',
('complejo','c2'):'Par pilnu viesnīcu Meksikā saka „lleno”, nevis „completo”.',
('el suelo','t0'):'Padoms saskaņots ar kartītes piemēriem, kur par augiem teikts gan „zeme”, gan „augsne”.',
('el rollo','c1'):'Riepa Meksikā ir „la llanta”.',
('la vista','x2'):'Tiesas sēde Meksikā parasti ir „la audiencia”.',
('el depósito','c2'):'Īres drošības nauda Meksikā ir „el depósito”, bet „la fianza” maksā tiesā.',
('la cuota','e4'):'Uz nomaksu Meksikā pērk „en abonos”, nevis „en cuotas”.',
('el rendimiento','c0'):'Uzņēmuma peļņa Meksikā ir „las ganancias”.',
('el/la agente','t1'):'Meksikā policistu parasti uzrunā „oficial”.',
('la bota','t1'):'Nozīme „labi pieēsties vai nopelnīt” galvenokārt ir Spānijas sarunvaloda.',
('colar','i1'):'„Colarse por alguien” (ieskatīties kādā) ir Spānijas sarunvaloda.',
('colar','t1'):'„Eso no cuela” ir Spānijas sarunvaloda.',
('la fianza','e0'):'Meksikā īres drošības nauda ir „el depósito”, bet „la fianza” maksā, lai cilvēku atbrīvotu.',
('el gallinero','i1'):'Meksikā šīs vietas sauc „la galería”, sarunvalodā — „la gayola”.',
('la emergencia','e0'):'Meksikā palīdzības tālrunis ir 911.',
('recto','e0'):'Norādot ceļu, Meksikā saka „derecho”, tāpēc vārdam „recto” vajag citu piemēru.',
('untar','t0'):'Meksikā uzpirkt ir „untarle la mano a alguien”.',
('el/la teniente','-'):'„Estar teniente” (pakurls) ir Spānijas sarunvaloda; Meksikā paliek tikai „leitnants”.',
('jurar','-'):'Meksikā „jurar” parasti ir tikai zvērēt; lādēties ir „decir groserías”.',
('el juramento','-'):'Meksikā „juramento” parasti ir tikai zvērests; lamuvārds ir „la grosería”.'}
P={'como':'Nozīmē „ja” vārdu „como” lieto galvenokārt Spānijā; Meksikā saka „si”.','la reserva':'Rezervācija Meksikā ir „la reservación”.','la barra':'Bagete Meksikā ir „la baguette”; „barra” bieži ir šokolādes tāfelīte.','intervenir':'Par preču konfiscēšanu Meksikā saka „decomisar”; ar „intervenir” noklausās telefonu.','fino':'Par audumu un drēbēm „fino” Meksikā nozīmē „smalks, kvalitatīvs”, nevis „plāns”.'}
T=re.compile(r"\b(v\d\d|r-fail|p\d\d|[xtice][0-4]|UZD|\w+\.tsv|[abc][12]:\d+|virsrakst|ATCEL|lauks|jāpieņem|Jāizlemj)",re.I)
def why(r):
    e,l=r[2],r[3][:2] if r[3][0] in 'xetic' else r[3]
    if (e,l) in W: return W[(e,l)]
    if e in P and (r[6].startswith('sk.') or T.search(r[6]) or 'saskaņot' in r[6] or e in('fino','la reserva','la barra')): return P[e]
    w=r[6]; assert not T.search(w),(e,l,w)
    m=re.fullmatch(r'([^→;:]{1,45}) → ([^→;:]{1,45})',w)
    if m:
        def q(x):
            y=re.match(r'([^(]+?)(\s*\(.*)?$',x.strip().rstrip('.')); return f'„{y[1]}”'+(y[2] or '')
        return f'Spānijā: {q(m[1])}; Meksikā: {q(m[2])}.'
    return w[0].upper()+w[1:]+('' if w[-1] in '.!?' else '.')
N={'x':'Skaidrojums','e':'Piemērs','c':'Salīdzinājums','t':'Padoms','i':'Svarīgi'}
def txt(c,l):
    if l=='virsraksts': return c['translation']
    n=int(l[1])
    if l[0]=='e': return c['examples'][n]['es']+' = '+c['examples'][n]['lv']
    if l[0]=='c': y=c['comparison'][n]; return f"{y['word']} = {y['meaning']}. {y['example']}"
    return c[{'x':'explanation','t':'tip','i':'important'}[l[0]]][n]
O=['virsraksts','x','e','c','t','i']
D=[];seen={}
for r in G:
    if r[0] not in 'TNV': continue
    l=r[3] if r[3]=='virsraksts' else r[3][:2]; seen.setdefault((r[1],r[2]),{})[l]=why(r)
lv='A1 A2 B1 B2 C1 C2'.split()
for k in C:
    if k in seen:
        F=[[('Nozīmes' if l=='virsraksts' else N[l[0]]),txt(C[k],l),txt(M[k],l),w] for l,w in sorted(seen[k].items(),key=lambda x:(O.index(x[0] if x[0]=='virsraksts' else x[0][0]),x[0]))]
        D.append([k[0][:2].upper(),k[1],M[k]['es'],M[k]['translation'],F])
D.sort(key=lambda d:lv.index(d[0]))
ZZ=[]
for r in G:
    if r[0]=='Z': ZZ.append([r[1][:2].upper(),r[2],C[(r[1],r[2])]['translation'],why(r)])
ZZ.sort(key=lambda d:lv.index(d[0]))
nf=sum(len(d[4]) for d in D); print(len(D),nf,len(ZZ))
H='''<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Meksikas kartītes: latviešu teksti</title><style>
:root{--bg:#f7f6f3;--p:#fff;--t:#22252b;--m:#666c76;--l:#dedcd5;--a:#0b6b57;--del:#fbe3df;--ins:#d9f0e4}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#16181c;--p:#1f2227;--t:#e8e8e6;--m:#a0a6b0;--l:#363a42;--a:#6fd0b4;--del:#54302c;--ins:#1f4a3a}}
:root[data-theme=dark]{--bg:#16181c;--p:#1f2227;--t:#e8e8e6;--m:#a0a6b0;--l:#363a42;--a:#6fd0b4;--del:#54302c;--ins:#1f4a3a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--t);font:17px/1.5 system-ui,sans-serif}main{max-width:820px;margin:auto;padding:24px 16px 60px}
h1{font-size:1.6rem;margin:0 0 8px;line-height:1.2}h2{font-size:1.2rem;margin:0}p{margin:0 0 12px}.m{color:var(--m)}
nav{position:sticky;top:0;background:var(--bg);padding:10px 0;display:flex;gap:8px;flex-wrap:wrap;border-bottom:1px solid var(--l);margin-bottom:16px;z-index:2}
button,input{font:inherit;min-height:44px;border:1px solid var(--l);border-radius:8px;background:var(--p);color:var(--t);padding:6px 14px}button{cursor:pointer}button[aria-pressed=true]{background:var(--a);color:var(--bg);border-color:var(--a)}input{flex:1 1 180px;min-width:0}
button:focus-visible,input:focus-visible{outline:2px solid var(--a);outline-offset:2px}
article{background:var(--p);border:1px solid var(--l);border-radius:10px;padding:16px;margin-bottom:14px;overflow-wrap:anywhere}.f{border-top:1px solid var(--l);margin-top:12px;padding-top:12px}.f p{margin:0 0 6px}.n{font-weight:600}
.k{color:var(--m);display:inline-block;min-width:4.2em}del{background:var(--del);text-decoration:none;border-radius:3px}ins{background:var(--ins);text-decoration:none;border-radius:3px}.pg{display:flex;gap:10px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:18px}
</style></head><body><main><h1>Meksikas kartītes: latviešu teksti pārbaudei</h1>
<p>Te ir tikai tās vietas, kur Meksikas variantā mainās latviešu teksts vai viss piemērs. Spānijas kartītes paliek, kā bija.</p>
<nav><button id="b0" aria-pressed="true">Mainītie teksti (%d)</button><button id="b1" aria-pressed="false">Nerādīt Meksikā (%d)</button><input id="q" type="search" placeholder="Meklēt vārdu" aria-label="Meklēt vārdu"></nav>
<div id="o"></div><div class="pg"><button id="pr">Iepriekšējās</button><span id="s"></span><button id="nx">Nākamās</button></div></main>
<script>const D=%s,Z=%s;let v=0,p=0;const S=25,$=i=>document.getElementById(i),E=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function df(a,b){const x=a.split(/(\\s+)/),y=b.split(/(\\s+)/),n=x.length,m=y.length,L=Array.from({length:n+1},()=>new Uint16Array(m+1));for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=x[i]===y[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);let i=0,j=0,A='',B='';while(i<n||j<m){if(i<n&&j<m&&x[i]===y[j]){A+=E(x[i]);B+=E(y[j]);i++;j++}else if(j>=m||(i<n&&L[i+1][j]>=L[i][j+1])){A+=x[i].trim()?'<del>'+E(x[i])+'</del>':x[i];i++}else{B+=y[j].trim()?'<ins>'+E(y[j])+'</ins>':y[j];j++}}return[A,B]}
function r(){const q=$('q').value.trim().toLowerCase(),L=(v?Z:D).filter(d=>!q||JSON.stringify(d).toLowerCase().includes(q)),n=Math.max(1,Math.ceil(L.length/S));p=Math.min(p,n-1);
$('o').innerHTML=(v?'<p class="m">Šīs kartītes māca vārdus ar vairākām nozīmēm, bet Meksikā paliek tikai viena vai vārdu tur nelieto. Spānijas variantā tās paliek.</p>':'')+(L.slice(p*S,p*S+S).map(d=>v?`<article><h2 lang="es">${E(d[1])}</h2><p>${E(d[2])} <span class="m">· ${d[0]}</span></p><p style="margin:0"><span class="k">Iemesls</span> ${E(d[3])}</p></article>`:`<article><h2><span lang="es">${E(d[1])}${d[2]!==d[1]?' → '+E(d[2]):''}</span></h2><p class="m" style="margin:0">${E(d[3])} · ${d[0]}</p>${d[4].map(f=>{const[a,b]=df(f[1],f[2]);return`<div class="f"><p class="n">${f[0]}</p><p><span class="k">Bija</span> ${a}</p><p><span class="k">Ir</span> ${b}</p><p class="m"><span class="k">Iemesls</span> ${E(f[3])}</p></div>`}).join('')}</article>`).join('')||'<p>Nekas nav atrasts.</p>');
$('s').textContent=(p+1)+'. lapa no '+n;$('pr').disabled=!p;$('nx').disabled=p>=n-1;$('b0').setAttribute('aria-pressed',!v);$('b1').setAttribute('aria-pressed',!!v)}
$('b0').onclick=()=>{v=0;p=0;r()};$('b1').onclick=()=>{v=1;p=0;r()};$('q').oninput=()=>{p=0;r()};$('pr').onclick=()=>{p--;r();scrollTo(0,0)};$('nx').onclick=()=>{p++;r();scrollTo(0,0)};r()</script></body></html>'''
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
import os; os.makedirs('lapa',exist_ok=True)
a,b=H.split('<script>const D=%s,Z=%s;'); open('lapa/index.html','w',encoding='utf-8').write(a%(len(D),len(ZZ))+f'<script>const D={js(D)},Z={js(ZZ)};'+b)
