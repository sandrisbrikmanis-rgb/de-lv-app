import json,re,html,sys
l,name=sys.argv[1:3];B='courses/es/'
J=lambda p:json.load(open(B+p))
e=lambda s:re.sub(r'\*([^*]+)\*',r'<b>\1</b>',html.escape(s or '',quote=False))
fs=[f'lesson-{k:02d}' for k in range(1,22)]+['page-'+p for p in('articles','pronouns','pronunciation','consonants','verbs','sentences')]
nav=body=''
for f in fs:
    a,b,ma,mb=J(f'lessons/lv/{f}.json'),J(f'lessons/{l}/{f}.json'),J(f'variants/mx/lessons/lv/{f}.json'),J(f'variants/mx/lessons/{l}/{f}.json')
    nav+=f'<a href="#{f}">{e(a["title"])}</a>'
    r=lambda es,x,y,c='':f'<tr class="{c}"><td>{es}</td><td>{e(x)}</td><td>{e(y)}</td></tr>'
    body+=f'<h2 id="{f}">{e(a["title"])} / {e(b["title"])}</h2><table><tr><th>Spāniski</th><th>Latviski</th><th>{name}</th></tr>'+r('',a['intro'],b['intro'])
    for s,t in zip(a['sections'],b['sections']):
        body+=r('',s['title'],t['title'],'s')
        if s.get('intro'):body+=r('',s['intro'],t['intro'])
        for g,h in zip(s['groups'],t['groups']):
            if g.get('title'):body+=r('',g['title'],h['title'],'g')
            for i,j in zip(g['items'],h['items']):
                p=lambda q,m:(f'({q["ipa"]}) ' if q.get('ipa') else '')+(f'[{q["rule"]}] ' if q.get('rule') else '')+(q.get('lv') or '')
                body+=r(e(i.get('es','')),p(i,0),p(j,0))
                m,n=ma.get(i['id']),mb.get(i['id'])
                if m and any(k in m for k in('lv','ipa')):body+=r('Meksika: '+e(m.get('es',i.get('es',''))),p({k:v for k,v in m.items()},0),p(n,0),'m')
    body+='</table>'
open(sys.argv[3],'w').write(f'''<!DOCTYPE html><html lang="lv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Spāņu kurss: {name}</title><style>
:root{{color-scheme:light dark}}body{{font:16px/1.45 system-ui,sans-serif;max-width:1100px;margin:auto;padding:16px;background:light-dark(#fff,#1b1b1d);color:light-dark(#1c1c1e,#eee)}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}td,th{{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid light-dark(#ddd,#3a3a3d);overflow-wrap:anywhere}}td:first-child{{font-weight:600}}
.s td{{font-size:19px;font-weight:700;padding-top:18px}}.g td{{font-weight:700;background:light-dark(#f3f1ea,#2a2926)}}.m td{{background:light-dark(#e2f3e8,#1d3527)}}a{{display:inline-block;margin:0 12px 6px 0;color:light-dark(#0b57a4,#8ec1ff)}}</style>
<h1>Spāņu kurss: LV un {name}</h1><p>Zaļās rindas: teksts, kas Meksikas variantā ir citāds.</p><p>{nav}</p>{body}</html>''')
