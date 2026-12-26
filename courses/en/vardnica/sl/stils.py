from slan import *
import saraksti_sl as Z
BAD=r'(pog\.|nižje pog\.|nar\.|zastar\.|star\.|zastarelo|neustalj\.|nepravilno|ekspr\.|slabš\.|vulg\.|knjiž\.|žarg\.|pesn\.|raba peša|publ\.|gl\. )'
def ctx(v):
    a,b=v.split(':')
    return Z.SL[a][int(b)-1][:150] if a!='nod' else v
if __name__=='__main__':
    o=[]
    for l,(k,f) in sorted(LEM.items()):
        e=ent(l)
        if not e:continue
        # visi homonīmi ar atzīmi pirmajā nozīmē
        z=[]
        for h,t in e:
            b=re.sub(r'\([^)]*\)','',t[:170]);m=re.search(BAD,b.split(':')[0][:110])
            z.append(m[0].strip() if m and not re.search(r'\b1\. ',b[:m.start()]) else '')
        if all(z) and not set(z)<={'ekspr.','knjiž.'} or any('gl.' in x for x in z):
            v=sum(f.values(),[]);o.append(f"{l}\t{'+'.join(z)}\t×{len(v)}\t{e[0][1][:170]}\t{v[0]} {ctx(v[0])}")
    open(D+'L6-stils.txt','w').write('\n'.join(o));print(len(o))
