"""vācu data/da: violetie/zilie vārdi, kuru nav savas sadaļas tekstā"""
import sys,json,re,glob,os
sys.argv=['x'];sys.path.insert(0,'/home/claude/w')
import subprocess
def js(p):return json.loads(subprocess.run(['node','-e','const fs=require("fs"),vm=require("vm");let s=fs.readFileSync(process.argv[1],"utf8");const n=s.match(/(?:const|let|var)\\s+(\\w+)\\s*=/)[1];const c={window:{}};vm.createContext(c);vm.runInContext(s+";globalThis.__r="+n,c);process.stdout.write(JSON.stringify(c.__r))',p],capture_output=True,text=True,check=True).stdout)
def S(x):
    if isinstance(x,dict):return ' ¦ '.join(S(v) for v in x.values())
    if isinstance(x,list):return ' ¦ '.join(map(S,x))
    return str(x)
def miss(root):
    o=set()
    for q in('a1','a2','b1','b2','c1','c2'):
        for k,w in enumerate(js(f'{root}/data/da/{q}.js')):
            def walk(c,path):
                if isinstance(c,dict):
                    if 'sectionAccents' in c:
                        for sec,d in c['sectionAccents'].items():
                            t=c.get(sec);
                            for col,ts in (d.items() if isinstance(d,dict) else []):
                                for z in ts if isinstance(ts,list) else []:
                                    if isinstance(z,str) and not re.search(r'(?<!\w)'+re.escape(z)+r'(?!\w)',S(t)):o.add((q,k,sec,col,z))
                            if isinstance(d,list) and isinstance(t,list):
                                for j,(e,u) in enumerate(zip(d,t)):
                                    def ww(e,u,pp):
                                        for kk,vv in e.items():
                                            if isinstance(vv,dict):ww(vv,u.get(kk,'') if isinstance(u,dict) else u,pp+(kk,))
                                            elif isinstance(vv,list):
                                                for z in vv:
                                                    if not re.search(r'(?<!\w)'+re.escape(z)+r'(?!\w)',S(u)):o.add((q,k,sec,j)+pp+(kk,z))
                                    if isinstance(e,dict):ww(e,u,())
                    for a,b in c.items():
                        if a!='sectionAccents':walk(b,path)
                elif isinstance(c,list):[walk(b,path) for b in c]
            walk(w,())
    return o
if __name__=='__main__':
    import pickle
    print()
