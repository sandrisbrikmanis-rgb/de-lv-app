import subprocess,re,collections
exec(open('/home/claude/w/skaits.py').read().split('import sys')[0])
ref='origin/spanu-valoda'
L=[f for f in subprocess.run(['git','-C',R,'ls-tree','-r','--name-only',ref],capture_output=True,text=True).stdout.split('\n') if re.search(r'^courses/es/lang/is/|^courses/es/cards/nozimes/tulk/is/|^courses/es/cards/is/|^courses/es/variants/mx/.*is(/|\.json)|^data/is/|^languages/is|^courses/es/lessons/(is|gramatika/is|i18n/is)|^cards?/.*/is/',f)]
T=collections.Counter();seen=set()
for f in L:
    kurss='VĀCU' if f.startswith(('data','lang')) else 'MX' if '/mx/' in f else 'SPĀŅU'
    for i,s in enumerate(subprocess.run(['git','-C',R,'show',f'{ref}:{f}'],capture_output=True).stdout.decode('utf8','ignore').split('\n'),1):
        if re.match(r'\s*"(es|de)":',s):continue
        t=s.split('\t')
        if f.endswith('vardi.tsv') and len(t)>4:s=' | '.join(t[4:])
        q=re.sub(r'\*[^*]*\*','',s).replace('_','');q=re.sub(r'"example": ".*? – ','"example": "',q)
        for k,p in P.items():
            for m in re.finditer(p,q):
                c=q[max(0,m.start()-70):m.end()+40].strip()
                if k.startswith(('int','sen')) and re.search(r'conexión|acceso a|aparición|por internet|en internet|centímetro|sin internet|el servicio|"internet"',q[max(0,m.start()-25):m.end()+9]):continue
                T[k,kurss]+=1;print(kurss,k.split('→')[0],'|',f.replace('courses/es/',''),i,'|',c)
print(T)
