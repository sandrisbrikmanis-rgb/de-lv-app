import sys,re;sys.path.insert(0,'.')
import gram_da as G
seen=set()
for v,en,s in G.T:
    if v.split()[1] not in 'ECL@':continue
    s=s.split(' = ',1)[-1]
    s=re.sub(r'\{[^}]*\}',' ',s);s=re.sub(r'\*[^*]*\*',' § ',s).replace('_','')
    # tikai teikuma sākums: [det] [adj]* N er [adv]* A
    for m in re.finditer(r"(?:^|[.!?—:] |, (?:men|og|når|fordi|hvis)? ?)([A-ZÆØÅa-zæøå]+(?: her| der)?(?: [a-zæøå]+){0,3}) (er|var|bliver|blev|virker|smager|lugter|føles|lyder|ser) (?:(?:ikke|meget|så|for|ret|helt|altid|også|lidt|ofte|stadig|virkelig|ganske|nu|næsten|alt|mere|allerede|igen|særlig|særligt|frygteligt|utroligt|al) )*([a-zæøåé]+)(?: ud)?(?=[ .,!?;:»)]|$)",s):
        w=m[1].split();a=m[3].lower();k=G.Ad(a)
        if not k or 'x' in k or not G.P(a)<={'A','V','R'} or any('præs' in g for g in G.Vb(a)):continue
        # subjekts: pirmais lietvārds
        ns=[(i,G.Nn(t.lower())) for i,t in enumerate(w) if G.Nn(t.lower()) and G.P(t.lower())<={'N','V'}]
        if not ns:continue
        i,n=ns[0]
        if any(t in('i','på','fra','til','af','om','med','for') for t in w[:i]):continue
        need={'pl' if x[1]=='pl' else x[0] for x in n}
        rest=s[m.end():].strip().split(' ')[0].lower()
        if not need&k and G.P(rest)!={'N'}:print(v,'|',s[m.start():m.end()+25],need,k)
