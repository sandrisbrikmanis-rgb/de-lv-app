"""Sõnaveeb keša lapas → et/sv.json {vārds:{ir,form_of,pos,h:[(vārds,nr,atbilsmes,def)],m:[{nr,d,reg,syn,en,ex,rek,gr}],term:[(avots,def,en)],selg}}"""
import gzip,glob,json,os,re,urllib.parse as U,lxml.html as H
T=lambda e:re.sub(r'\s+([,.;:!?])',r'\1',' '.join((e.text_content() or '').replace('\xad','').split()))
def X(e,q):return e.xpath(q)
c=lambda k:f'contains(concat(" ",@class," ")," {k} ")'
def parse(t):
    d=H.fromstring(t);o={'ir':0,'h':[],'m':[],'term':[]}
    n=X(d,f'//*[{c("no-results__wrapper")}]')
    if n:o['nav']=T(n[0])[:300]
    for li in X(d,f'//li[{c("homonym-list-item")}]'):
        w=X(li,f'.//span[{c("text-body-two")}]');b=X(li,f'.//*[{c("homonym__matches")}]');p=X(li,'.//p');lg=X(li,f'.//span[{c("lang-code")}]');nr=X(li,f'.//*[{c("homonym-nr")}]')
        name=T(X(w[0],'./span[1]')[0]) if w and X(w[0],'./span[1]') else ''
        o['h'].append([T(lg[0]) if lg else '',name,T(nr[0]) if nr else '',T(b[0]) if b else '',T(p[0]) if p else ''])
    r=d.get_element_by_id('word-details',None)
    if r is None:return o
    h=X(r,f'.//h1[{c("search__lex-title")}]')
    if not h:return o
    o['vards']=T(h[0]);lang=X(r,'.//input[@id="selected-word-lang"]/@value');o['lang']=str(lang[0]) if lang else ''
    o['ir']=1;top=h[0].getparent().getparent();o['pos']=[T(x) for x in X(top,f'.//*[{c("lang-code--unrestricted")}]')]
    o['reg0']=[T(x) for x in X(top,f'.//*[{c("search__helper-text")}]')]
    for s in X(r,f'.//section[{c("recommendation__block")}]'):o['selg']=T(s)[:900]
    o['eki']=0
    for s in X(r,f'.//div[{c("search__block--unified")}]//section[{c("meaning-panel")}]'):
        for z in X(s,f'.//*[{c("collocations-section")}]'):
            z.getparent().remove(z)
        own=lambda q:[e for e in X(s,q) if next(a for a in e.iterancestors('section')) is s]
        nr=own(f'.//strong[{c("lexeme-level")}]')
        m={'nr':T(nr[0]) if nr else '','d':[T(e) for e in own(f'.//span[{c("definition-value")}]')],'reg':[T(e) for e in own(f'.//*[{c("register")}]')],
           'gr':[T(e) for e in own(f'.//*[{c("grammars")}]')],'syn':[T(e) for e in own(f'.//a[{c("synonym")}]')],'en':[T(e) for e in own('.//ul[@lang="en"]/li//a')],
           'ex':[T(e) for e in own(f'.//li[{c("usage-item")}]')][:8],'rek':[T(e).replace('Rektsioon ','') for e in own(f'.//div[{c("rekts-est")}]')]}
        for k in m:
            if isinstance(m[k],list):m[k]=list(dict.fromkeys(m[k]))
        o['m'].append(m);o['eki']=1
    for b in X(r,f'.//div[{c("search__block")} and not({c("search__block--unified")})]'):
        q=X(b,f'.//h3[{c("search__block-title")}]')
        if not q:continue
        df=[T(e) for e in X(b,f'.//span[{c("definition-value")}]')];en=[T(e) for e in X(b,f'.//button[normalize-space()="en"]/following::span[{c("word-options")} or {c("text-body-two")}][1]')]
        o['term'].append([T(q[0]),' / '.join(df)[:300],re.sub(r'content_copy.*?\(\d\d\.\d\d\.\d{4}\)','',T(b))[:500]])
    o['forms']=[T(e) for e in X(r,f'.//span[{c("form-value-field")}]')][:12]
    o['yh']=[]
    for s in X(r,f'.//*[{c("search__sidebar-block")}]'):
        q=X(s,f'.//h2[{c("search__sidebar-block-title")}]')
        if q and T(q[0]).startswith('Ühendid'):o['yh']=[T(e) for e in X(s,f'.//li[{c("word-options")}]')][:150]
    return o
F='/home/claude/w/et/sv.json'
if __name__=='__main__':
    D=json.load(open(F)) if os.path.exists(F) else {}
    import gc
    for i,p in enumerate(glob.glob('/home/claude/w/et/sv/*.gz')):
        if i%500==0:gc.collect()
        w=U.unquote(os.path.basename(p)[:-8])
        if w in D:continue
        try:D[w]=parse(gzip.open(p,'rt').read())
        except EOFError:pass
    json.dump(D,open(F,'w'),ensure_ascii=False)
    print(len(D),'ir',sum(x['ir'] for x in D.values()),'eki',sum(x.get('eki',0) for x in D.values()))
