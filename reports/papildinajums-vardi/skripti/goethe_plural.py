import json,re
raw=json.load(open('/home/claude/goethe_raw.json'))
def uml(w):
    m=list(re.finditer(r'(au|a|o|u|A|O|U)',w))
    if not m: return w
    x=m[-1]; rep={'au':'äu','a':'ä','o':'ö','u':'ü','A':'Ä','O':'Ö','U':'Ü'}[x.group(1)]
    return w[:x.start()]+rep+w[x.end():]
out={}
for lvl in ['A1','A2','B1']:
    for pg,s in raw[lvl]:
        m=re.match(r'^(der|die|das)\s+([A-ZÄÖÜ][A-Za-zäöüß-]+)\s*(?:,\s*([^\s/]+))?(.*)$',s.strip())
        if not m: continue
        art,w,mk,rest=m.groups()
        info={'art':art,'raw':s[:60],'lvl':lvl}
        rs=(mk or '')+rest
        if re.search(r'\(Sg\.?\)|\(Sing',rs): info['pl']='(nur Sg.)'
        elif re.search(r'\(Pl\.?\)',rs): info['pl']='(nur Pl.)'
        elif mk and mk[:1] in '-¨“"–':
            mk=mk.replace('“','¨').replace('"','¨').replace('–','-')
            u='¨' in mk; suf=mk.replace('¨','').lstrip('-')
            if re.fullmatch(r'[a-zäöü]*',suf):
                base=uml(w) if u else w
                info['pl']=base+suf
        out.setdefault(w,info)
json.dump(out,open('/home/claude/goethe_plural.json','w'),ensure_ascii=False)
print(len(out)); print({k:out[k] for k in ['Wohnung','Zahn','Wort','Zelt','Ampel','Woche','Wunsch'] if k in out})
