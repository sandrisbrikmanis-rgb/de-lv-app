import json,re,html,os,sys
sys.argv=['x']
src=open('/home/claude/goethe_scripts/duden_fetch.py').read().split('res={}')[0]
exec(src)
def plural2(s):
    t=txt(s)
    m=re.search(r'Grammatik\s*ⓘ\s*(.{0,300}?)(?:→|Anzeige|Wussten|Bedeutung|Synonym|Herkunft)',t)
    if not m: return None,''
    g=m.group(1)
    if re.search(r'ohne Plural|Plural selten',g) and not re.search(r'Plural:\s*die',g): return '(ohne Plural)',g
    m2=re.search(r'Plural:\s*(die\s+[^\s,;→]+(?:/[^\s,;→]+)?)',g)
    if m2: return m2.group(1),g
    m4=re.search(r',\s*die\s+([A-ZÄÖÜ][^\s,;/→]+)/zwei',g)
    if m4: return 'die '+m4.group(1),g
    m3=re.search(r'Genitiv:\s*[^,;]+,\s*([A-ZÄÖÜ][^\s,;→]+)',g)
    if m3: return 'die '+m3.group(1),g
    if re.search(r'Genitiv',g): return '(ohne Plural)',g
    return None,g
res=json.load(open('/tmp/duden/res.json'))
for w,r in res.items():
    url=r.get('url','')
    if not url: continue
    fn=url.rsplit('/',1)[1]
    p=os.path.join(C,urllib.parse.unquote(fn)+'.html')
    if not os.path.exists(p): continue
    s=open(p,encoding='utf-8',errors='ignore').read()
    pl,g=plural2(s)
    if pl: r['plural']=pl
    r['grammatik']=g[:200]
json.dump(res,open('/tmp/duden/res.json','w'),ensure_ascii=False)
print('ok')
