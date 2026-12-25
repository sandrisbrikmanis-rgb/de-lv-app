import subprocess,re,collections
R='/home/claude/de-lv-app'
P={'kótilett→kóteletta':r'ótilett','pýramíd→píramídi':r'ýramíd','píts→pitsa':r'\b[Pp]íts','rúnnstykki→rúnstykki':r'únnstykk','sentímetri→sentimetri':r'entímet','maríjúana→marijúana':r'aríj?úana','kúrena→kúrenna':r'\b[Kk]úren(a|u|ur|um|ur)?\b(?!n)','internet→Internet':r'\binternet(i|ið|inu|s|sins)?\b','chilipipar→chili-pipar':r'hilip[ia]pr?','miðavörður→vagnvörður':r'iðav[öe]r[ðz]|iðavarð','hjarðflauta→hjarðpípa':r'jarðflaut','klukkustundavísir→stundavísir':r'lukkustundavís','þeytivinding→þeytivinda':r'eytivinding','rúgbí→ruðningur':r'\b[Rr]úgbí','riflaður→rifflaður':r'\b[Rr]ifl(að|uð)','tveir+ gráðu hiti':r'(tíu|tuttugu|þrjátíu|fjörutíu|\d+) gráðu\b','neitaður (noliegts)':r'eitað(ur|a|ri|an) (boðh|setn|sögn|skip)|neitaða\b','gegnumferðaráritun':r'gegnumferðarárit'}
import sys
for ref in sys.argv[1:]:
    L=subprocess.run(['git','-C',R,'ls-tree','-r','--name-only',ref],capture_output=True,text=True).stdout.split('\n')
    F=[f for f in L if re.search(r'(^|/)is(/|\.json|\.js|\.txt|\.tsv)',f) and not re.search(r'arhiv|parbaude|^www/|courses/en/|labojum|\.md$|rakstiba|tools/',f)]
    print('==',ref,len(F));C=collections.defaultdict(list)
    for f in F:
        t=subprocess.run(['git','-C',R,'show',f'{ref}:{f}'],capture_output=True).stdout.decode('utf8','ignore')
        for i,s in enumerate(t.split('\n'),1):
            for k,p in P.items():
                for m in re.finditer(p,s):C[k].append((f,i,s[max(0,m.start()-60):m.end()+50]))
    for k,v in C.items():
        print('##',k,len(v),dict(collections.Counter(re.sub(r'/[^/]*$','',x[0]) for x in v)))
        for x in v[:40]:print('   ',x[0],x[1],'|',x[2].strip())
