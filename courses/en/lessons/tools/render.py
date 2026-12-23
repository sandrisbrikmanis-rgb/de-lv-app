import json,html,re,glob
PAGES=[('articles','Artikuli'),('pronouns','Vietniekvārdi'),('pronunciation','Izruna'),('consonants','Līdzskaņi'),('verbs','Darbības vārdu pamati'),('sentences','Teikuma uzbūve')]
LAST=len(glob.glob('/home/claude/de-lv-app/courses/en/lessons/lv/lesson-*.json'))
B='/home/claude/de-lv-app/courses/en/'
L=lambda p:json.load(open(B+p,encoding='utf8'))
e=lambda s:re.sub(r'\*([^*]+)\*',r'<b lang=en>\1</b>',html.escape(s or '',quote=False))
def cell(i):
    o=''
    if i.get('rule'): o+=f'<b class=rule>{e(i["rule"])}</b>'
    if i.get('type')=='fill':
        q=e(i['en']).replace('...','<u>&emsp;&emsp;</u>')
        return f'<p class=en lang=en>{q}</p><p class=ans>Atbilde: <span lang=en>{e(i["answer"])}</span></p>'
    if i.get('type')=='translate':
        al=''.join(f'<p class=ans>Der arī: <span lang=en>{e(a)}</span></p>' for a in i.get('also',[]))
        return f'<p class=lvq>{e(i["lv"])}</p><p class=ans>Atbilde: <span lang=en>{e(i["en"])}</span></p>{al}'
    if 'en' in i:
        ip=f' <span class=ipa>({e(i["ipa"])})</span>' if i.get('ipa') else ''
        o+=f'<p class=en lang=en>{e(i["en"])}{ip}</p>'+(f'<p class=lv>{e(i["lv"])}</p>' if i.get('lv') else '')
    else: o+=f'<p class=note>{e(i["lv"])}</p>'
    return o
def render(f,anchor,head):
    d=L('lessons/lv/'+f); mx=L('variants/us/lessons/lv/'+f); n=0
    o=f'<section class=band id={anchor}><h2>{e(head)}</h2><p class=intro>{e(d["intro"])}</p>'
    for s in d['sections']:
        o+=f'<section class=part><h3>{e(s["title"])}</h3>'
        if s.get('intro'): o+=f'<p class=intro>{e(s["intro"])}</p>'
        o+='<div class=groups>'
        for g in s['groups']:
            o+='<div class=group>'
            gm=mx.get(g.get('id')) if g.get('id') else None
            if gm: n+=1; o+=f'<h4><span class=sp>{e(g["title"])}</span> <span class=mx>{e(gm["title"])}</span></h4>'
            elif g.get('title'): o+=f'<h4>{e(g["title"])}</h4>'
            for i in g['items']:
                if i['id'] in mx:
                    n+=1; m=mx[i['id']]
                    r=cell({**i,**m}) if m is not None else '<p class=note>USA variantā šīs rindas nav.</p>'
                    o+=f'<div class="row diff"><div class=gb><i>GB</i>{cell(i)}</div><div class=us><i>USA</i>{r}</div></div>'
                else: o+=f'<div class=row>{cell(i)}</div>'
            o+='</div>'
        o+='</div></section>'
    return o+'</section>',n
parts=[render(f'lesson-{k:02d}.json',f'lekcija{k}',f'Lekcija {k}') for k in range(1,LAST+1)]+[render(f'page-{p}.json',p,'Gramatikas lapa: '+t) for p,t in PAGES]
a=''.join(x for x,_ in parts); na=sum(n for _,n in parts); b='';nb=0;c='';nc=0
nav='<nav class=lnav aria-label=Lekcijas>'+''.join(f'<a href=#lekcija{k}>{k}. lekcija</a>' for k in range(1,LAST+1))+''.join(f'<a href=#{p}>{t}</a>' for p,t in PAGES)+'<a href=#plans>Plāns</a></nav>'
a=nav+a
md=open(B+'lessons/TEMAS.md',encoding='utf8').read()
rows=[l.strip('|').split('|') for l in md.splitlines() if re.match(r'\| \d+ \|',l)]
t='<section class=band id=plans><h2>Kā vācu lekcijas pārtop angļu lekcijās</h2><p class=intro>Saturs un secība paliek kā vācu kursā. Gramatikā tā pati tēma, bet skaidrojums atbilst angļu valodai. Pārtulko kartīšu latviešu teikumi ir tādi paši kā vācu kursā, tikai cilvēku vārdi ir angļu (Hans → Džeks, Marie → Mērija).</p><div class=scroll><table class=stack><thead><tr><th>Nr.</th><th>Vācu lekcija</th><th>Angļu lekcija</th></tr></thead><tbody>'+''.join(f'<tr><td>{e(x[0].strip())}</td><td>{e(x[1].strip())}</td><td>{e(x[2].strip())}</td></tr>' for x in rows)+'</tbody></table></div></section>'
T=open('/home/claude/de-lv-app/courses/en/lessons/tools/tpl.html',encoding='utf8').read()
open('/home/claude/w/les/page/index.html','w',encoding='utf8').write(T.replace('@@A',a+b+c+t).replace('@@B','').replace('@@N',str(na+nb+nc)))
print(na,nb,nc,len(rows))
