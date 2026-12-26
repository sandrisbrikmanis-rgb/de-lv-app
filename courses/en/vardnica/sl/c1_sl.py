import os,collections
T='/home/claude/de-lv-app/courses/en/cards/tulk/sl/';W='„pomeni” prasa akuzatīvu (SSKJ² pomeniti kaj; NOTEIKUMI.md); kursā citur jau tā: „pomeni _gledalca_”, „_zaljubljenca_”. Dzīvai būtnei vīriešu dzimtē akuzatīvs beidzas ar -a (Sloleks). Atrada Claude'
Q='Vietniekvārds vai izsauciens aiz „pomeni” ir citēts vārds, tāpēc pēdiņās (nominatīvs bez pēdiņām te ir locījuma kļūda); tā jau ir citās kartītēs. Atrada Claude'
P=[('k-10',2,[('pomeni _državljan_','pomeni _državljana_')],W),('k-10',13,[('pomeni _državljan_','pomeni _državljana_')],W),('k-10',412,[('pomeni _partner_','pomeni _partnerja_')],W),('k-10',421,[('pomeni _prijatelj_','pomeni _prijatelja_')],W),
('k-10',648,[('pomeni _kdo_','pomeni »_kdo_«'),('stavku _nihče_','stavku »_nihče_«'),('trdilnem _kdorkoli_','trdilnem »_kdorkoli_«')],Q),('k-10',660,[('_kdorkoli_','»_kdorkoli_«')],Q),
('k-12',700,[('_mladina_','_mladino_')],'„pomeni” prasa akuzatīvu (SSKJ²; NOTEIKUMI.md): mladino, nevis mladina. Atrada Claude'),('k-21',2,[('_nobeden_','»_nobeden_«'),('_tudi ne_','»_tudi ne_«')],Q),
('k-21',319,[('_na zdravje_','»_na zdravje_«'),('_hvala_','»_hvala_«')],Q),('k-21',321,[('_hvala_','»_hvala_«')],Q),('k-23',30,[('_ljubitelj_','_ljubitelja_')],W),
('us-k-10',38,[('pomeni _partner_','pomeni _partnerja_')],W),('us-k-10',42,[('pomeni _partner_','pomeni _partnerja_')],W),('k-06',580,[('pa _napadalec_','pa je _napadalec_')],W+' (te ielikts „je” + nominatīvs, kā 591. rindā)'),('k-18',427,[('pa _uradnik_','pa je _uradnik_')],W+' (te ielikts „je” + nominatīvs, kā citās kartītēs)'),('k-05',558,[('_tekma s časom_','_tekmo s časom_')],'„pomeni” prasa akuzatīvu (SSKJ²: „hiša pomeni stavbo”): tekmo. Atrada Claude'),('k-09',149,[('pomeni _škoda_','pomeni »_škoda_«')],Q)]
o=collections.defaultdict(list)
for f,n,r,w in P:
    L=open(T+f+'.txt').read().split('\n');a=b=L[n-1]
    for x,y in r:assert x in b,(f,n,x);b=b.replace(x,y)
    h=next(L[k][2:].split(' | ')[0] for k in range(n-1,-1,-1) if L[k][:2]=='@ ');o[f].append('\t'.join([h,'B' if w is Q else 'A',a,b,w]));print(f,n,b[:200])
for f,v in o.items():open(f'kt/sl/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
