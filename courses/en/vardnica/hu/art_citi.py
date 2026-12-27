import citi_hu,re,collections
out=collections.Counter();n=0
HV='aáeéiíoóöőuúüűäAÁEÉIÍOÓÖŐUÚÜŰÄ'
for f,i,s in citi_hu.lines():
    de=f.startswith('data/hu')
    t=s
    for m in re.finditer(r'(?<![\w-])([Aa]z?) ([*_„«»"]*)([A-Za-zÀ-ž¿¡][\w’\'-]*)',t):
        art=m[1].lower();w=m[3].lstrip('¿¡')
        l=w.lower().lstrip("'-’")
        if not l:continue
        if de:
            v=l[0] in 'aeiouäöüáéíóőúű'
        else:
            star='*' in m[2]
            v=l[0] in 'aeiouáéíóúöőüű'
            if star and re.match('h',l):v=not re.match(r'h(ue|ie|ué|ié)',l)
            if star and re.match(r'(y$|i[ao]|ue)',l):continue
        if art=='az' and not v and not m[2].strip('_„'):continue   # „az” kā vietniekvārds
        if art=='a' and v or art=='az' and not v:
            n+=1;print(f,i,m[0],'|',t[max(0,m.start()-40):m.end()+40].strip())
print(n)
