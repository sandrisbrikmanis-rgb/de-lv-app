import json,glob,re,html
src=open('/home/claude/w/pag/mk.py').read(); css=src.split("css='''")[1].split("'''")[0]
def m(s): return re.sub(r'\*(.+?)\*',r'<b lang="es">\1</b>',html.escape(s))
G=[('Pamati',1,9),('Teikuma daļu saistīšana',10,17),('Vēlējuma forma',18,21),('Vārdi ar se',22,25),('Sīkāk par vārdiem un formām',26,35),('Papildu lapas',36,41)]
P=[json.load(open(f)) for f in sorted(glob.glob('[0-9]*.json'))]; assert len(P)==41
cards={};views=[];n=0
for i,d in enumerate(P,1):
  o=[]
  for k,s in enumerate(d['sections']):
    q=[]
    for b in s['b']:
      if b['t']=='text': q.append(f'<p>{m(b["s"])}</p>')
      elif b['t']=='forms': q.append('<div class="w"><table><tr>'+''.join(f'<th>{m(h)}</th>' for h in b['head'])+'</tr>'+''.join('<tr>'+''.join(f'<td lang="es">{m(c)}</td>' for c in r)+'</tr>' for r in b['rows'])+'</table></div>')
      elif b['t'] in('list','ex'):
        if b['t']=='ex': n+=len(b['rows'])
        q.append(f'<div class="{"g" if b["t"]=="list" else "x"}">'+''.join(f'<div class="c"><span class="e" lang="es">{m(r[0])}</span><span>{m(r[1])}</span>'+(f'<small>{m(r[2])}</small>' if len(r)>2 else '')+'</div>' for r in b['rows'])+'</div>')
      else: n+=len(b['rows']); cards[i]=[[m(r[0]),m(r[1])] for r in b['rows']]; q.append(f'<button class="f" type="button" data-p="{i}"></button><p class="h">Pieskaries kartītei, lai redzētu atbildi. Vēl viens pieskāriens — nākamā.</p>')
    o.append(f'<details{" open" if k==0 else ""}><summary><i class="n{k%6}">{k+1}.</i><span>{m(s["title"])}</span></summary><div class="b">{"".join(q)}</div></details>')
  nx=f'<a class="nx" href="#l{i+1}">Nākamā: {html.escape(P[i]["title"])} ›</a>' if i<41 else ''
  views.append(f'<section id="l{i}" hidden><a class="bk" href="#">‹ Visas lapas</a><h1>{i}. {m(d["title"])}</h1><p class="sub" lang="es">{html.escape(d["subtitle"])}</p><p class="pec">{html.escape(d["pec"])}</p><p>{m(d["intro"])}</p>{"".join(o)}{nx}</section>')
menu=''.join(f'<h2>{t}</h2>'+''.join(f'<a class="it" href="#l{i}"><i class="n{(i-1)%6}">{i}</i><span><strong>{html.escape(P[i-1]["title"])}</strong><small lang="es">{html.escape(P[i-1]["subtitle"])}</small></span></a>' for i in range(a,b+1)) for t,a,b in G)
css+='''h2{font-size:1.1rem;color:#fff;margin:26px 0 10px}.it{display:flex;gap:12px;align-items:center;padding:12px 14px;margin:0 0 8px;border:1px solid #33485c;border-radius:12px;background:#0b1a26;color:#f3f6fb;text-decoration:none}.it small{display:block;color:#a9bac9}.pec{color:#ffd34d;font-size:.95rem;margin:4px 0}.bk,.nx{display:inline-block;color:#8cc8ff;text-decoration:none;padding:10px 0;font-weight:700}a:focus-visible{outline:3px solid #ffd34d}section h1{margin-top:4px}[hidden]{display:none!important}'''
js='const C='+json.dumps(cards,ensure_ascii=False)+''';document.querySelectorAll(".f").forEach(f=>{const c=C[f.dataset.p];let i=0,a=0;const r=()=>{f.className=a?"f a":"f";f.lang=a?"es":"lv";f.innerHTML="<small>"+(i+1)+" / "+c.length+"</small><span>"+c[i][a]+"</span>"};f.onclick=()=>{if(a){a=0;i=(i+1)%c.length}else a=1;r()};r()});function go(){const h=location.hash.slice(1);let ok=0;document.querySelectorAll("main>section").forEach(s=>{s.hidden=s.id!==h;if(s.id===h)ok=1});document.getElementById("menu").hidden=!!ok;scrollTo(0,0)}addEventListener("hashchange",go);document.addEventListener("click",e=>{const a=e.target.closest('a[href^="#"]');if(a){e.preventDefault();try{location.hash=a.getAttribute("href").slice(1)}catch(x){}go()}});go();'''
open('index.html','w').write(f'<!DOCTYPE html><html lang="lv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Spāņu gramatikas lapas</title><style>{css}</style></head><body><main><div id="menu"><h1>Gramatika</h1><p>41 lapa sadaļai Kurss. Jaunas ir 36.–41. lapa (beigās). Paraugs pārbaudei: lietotnē tās vēl nav.</p>{menu}</div>{"".join(views)}</main><script>{js}</script></body></html>')
print('teikumi',n)
