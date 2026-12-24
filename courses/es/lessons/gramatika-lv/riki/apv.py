"""python3 apv.py <l> — pievieno <l>-n.txt (1628–2444) failam <l>.txt, pārbauda un izveido <l>-view2.txt"""
import re,sys,subprocess,json
l=sys.argv[1];W='/home/claude/w/gt/';R='/home/claude/sv/courses/es/lessons/gramatika-lv/riki/tulk.py'
old=[x for x in open(W+l+'.txt').read().split('\n') if x.strip() and int(x.split('|')[0])<=1627]
assert len(old)==1627,len(old)
new={}
for x in open(W+l+'-n.txt').read().split('\n'):
    if not x.strip(): continue
    m=re.match(r'\s*(\d+)\s*\|\s?(.*?)\s*$',x)
    if not m: sys.exit('slikta rinda: '+x[:80])
    n=int(m[1])
    if not 1628<=n<=2444 or n in new: sys.exit(f'numurs {n} lieks vai divreiz')
    new[n]=m[2]
for i,x in enumerate(json.load(open(W+'ekstra.json'))[l]): new[2445+i]=x  # 34. lapas četri vārdi
open(W+l+'.txt','w').write('\n'.join(old+[f'{n}|{new[n]}' for n in sorted(new)]))
o=subprocess.run(['python3',R,'check',l],capture_output=True,text=True).stdout.split('\n')
print('\n'.join(x for x in o if not re.match(r'\d+ ',x) or int(x.split()[0])>1627))
subprocess.run(['python3',R,'view',l]);v=open(f'{W}{l}-view.txt').read();open(f'{W}{l}-view2.txt','w').write(v[v.index('## 26\n'):])
