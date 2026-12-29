"""python3 riki/lapa.py <izvade.html>: tēmu saraksts (TEMAS.md) un visas NN-*.json lapas vienā pārbaudes lapā"""
import json,glob,re,html,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
e=html.escape
m=lambda s:re.sub(r'\*(.+?)\*',r'<b lang="en">\1</b>',e(s))
G=[]
for x in open('TEMAS.md',encoding='utf-8'):
    c=[y.strip() for y in x.strip().strip('|').split('|')]
    if x.startswith('| **'):G.append((c[0].strip('*'),[]))
    elif x.startswith('| ') and c[0].isdigit():G[-1][1].append(c)
VAL=dict(bg="Български",bs="Bosanski",cs="Čeština",da="Dansk",de="Deutsch",es="Español",et="Eesti",fi="Suomi",fr="Français",gr="Ελληνικά",hr="Hrvatski",hu="Magyar",**{"is":"Íslenska"},it="Italiano",lb="Lëtzebuergesch",lt="Lietuvių",lv="Latviešu",mk="Македонски",nb="Norsk (bokmål)",nl="Nederlands",nn="Norsk (nynorsk)",pl="Polski",pt="Português",ro="Română",ru="Русский",sk="Slovenčina",sl="Slovenščina",sq="Shqip",sr="Srpski",sv="Svenska",tr="Türkçe",uk="Українська")
pec=lambda d:f'<p class="pec">{e(d["pec"])}</p>' if d.get('pec') else ''
def lapas(D):
    P={int(os.path.basename(f)[:2]):json.load(open(f,encoding='utf-8')) for f in sorted(glob.glob(D+'/[0-9]*.json'))}
    cards={};V=[];n=0
    for i,d in P.items():
        o=[]
        for k,s in enumerate(d['sections']):
            q=[]
            for b in s['b']:
                t=b['t']
                if t=='text':q.append(f'<p>{m(b["s"])}</p>')
                elif t=='forms':q.append('<div class="w"><table><tr>'+''.join(f'<th>{m(h)}</th>' for h in b['head'])+'</tr>'+''.join('<tr>'+''.join(f'<td lang="en">{m(c)}</td>' for c in r)+'</tr>' for r in b['rows'])+'</table></div>')
                elif t in('list','ex'):
                    n+=len(b['rows'])*(t=='ex');q.append(f'<div class="{"g" if t=="list" else "x"}">'+''.join(f'<div class="c"><span class="e" lang="en">{m(r[0])}</span><span>{m(r[1])}</span>'+(f'<small>{m(r[2])}</small>' if len(r)>2 else '')+'</div>' for r in b['rows'])+'</div>')
                else:
                    n+=len(b['rows']);cards[i]=[[m(r[0]),m(r[1])] for r in b['rows']];q.append(f'<button class="f" type="button" data-p="{i}"></button><p class="h">Pieskaries kartītei, lai redzētu atbildi. Vēl viens pieskāriens: nākamā.</p>')
            o.append(f'<details{" open" if k==0 else ""}><summary><i class="n{k%6}">{k+1}.</i><span>{m(s["title"])}</span></summary><div class="b">{"".join(q)}</div></details>')
        V.append(f'<section id="l{i}" hidden><a class="bk" href="#menu">‹ Tēmu saraksts</a><h1>{e(d["title"])}</h1><p class="sub" lang="en">{e(d["subtitle"])}</p>{pec(d)}<p>{m(d["intro"])}</p>{"".join(o)}<a class="bk" href="#menu">‹ Tēmu saraksts</a></section>')
    return P,V,cards,n
P,V,cards,n=lapas('.')
import gzip,base64
Z={}
for l in VAL:
    if l=='lv' or not os.path.isdir('../gramatika/'+l):continue
    p,v,c,_=lapas('../gramatika/'+l)
    assert len(p)==len(P),l
    Z[l]=base64.b64encode(gzip.compress(json.dumps(dict(v=''.join(v),c=c,t={i:d['title'] for i,d in p.items()}),ensure_ascii=False).encode(),mtime=0)).decode()
sel='<label class="vl">Valoda <select id="vl"><option value="lv">Latviešu</option>'+''.join(f'<option value="{l}">{VAL[l]}</option>' for l in Z)+'</select></label>'
def it(c):
    i=int(c[0]);z=f'<i class="n{(i-1)%6}">{i}</i><span><strong data-t="{i}">{e(c[1])}</strong><small lang="en">{e(c[2])}</small><small class="lv">{m(c[3])}</small></span>'
    return f'<a class="it" href="#l{i}">{z}<em>Atvērt</em></a>' if i in P else f'<div class="it no">{z}</div>'
menu=''.join(f'<h2>{e(t)}</h2>'+''.join(map(it,r)) for t,r in G)
css=open('riki/lapa.css',encoding='utf-8').read()
js='let C='+json.dumps(cards,ensure_ascii=False)+',L="lv";const Z='+json.dumps(Z)+''';const S=document.getElementById("saturs"),K={lv:{v:S.innerHTML,c:C,t:{}}};document.querySelectorAll("[data-t]").forEach(x=>K.lv.t[x.dataset.t]=x.textContent);function kart(){S.querySelectorAll(".f").forEach(f=>{const c=C[f.dataset.p];let i=0,a=0;const r=()=>{f.className=a?"f a":"f";f.lang=a?"en":L;f.innerHTML="<small>"+(i+1)+" / "+c.length+"</small><span>"+c[i][a]+"</span>"};f.onclick=()=>{if(a){a=0;i=(i+1)%c.length}else a=1;r()};r()})}kart();document.getElementById("vl").onchange=async ev=>{const l=ev.target.value;try{if(!K[l]){const b=Uint8Array.from(atob(Z[l]),c=>c.charCodeAt(0));K[l]=JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text())}}catch(x){ev.target.value=L;return}if(ev.target.value!==l)return;L=l;C=K[l].c;S.lang=l==="gr"?"el":l;S.innerHTML=K[l].v;document.querySelectorAll("[data-t]").forEach(x=>x.textContent=K[l].t[x.dataset.t]||x.textContent);kart();go()};function go(){const h=location.hash.slice(1);let ok=0;document.querySelectorAll("#saturs>section").forEach(s=>{s.hidden=s.id!==h;if(s.id===h)ok=1});document.getElementById("menu").hidden=!!ok;scrollTo(0,0)}addEventListener("hashchange",go);go();'''
T=sum(len(r) for _,r in G)
open(sys.argv[1],'w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Angļu gramatikas lapas</title><meta name="claude:search" content="Angļu valodas gramatikas lapas latviski un vēl 31 valodā: {T} tēmu saraksts un gatavas lapas ar skaidrojumiem, piemēriem, formu tabulām un tulkošanas kartītēm. Tumšs lietotnes izskats."><style>{css}</style></head><body><main>{sel}<div id="menu"><h1>Angļu gramatika</h1><p>{T} tēmas sadaļai Kurss. Augšā var izvēlēties valodu. Lapas ir pārbaudei; lietotnē to vēl nav.</p>{menu}</div><div id="saturs">{"".join(V)}</div></main><script>{js}</script></body></html>')
print('tēmas',T,'lapas',len(P),'teikumi',n)
