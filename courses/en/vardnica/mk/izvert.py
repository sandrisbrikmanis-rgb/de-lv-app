"""Claude vērtējums: 1. palīga ieteikumi -> vard1f (ieliekamie); pārrakstītie ar piezīmi"""
import glob,os,re
S='/home/claude/w/kt/mk/vard1/';O='/home/claude/w/kt/mk/vard1f/';n=dict(piem=0,par=0,nor=0);P=[]
for p in sorted(glob.glob(S+'*.tsv')):
    o=[]
    for s in open(p):
        x=s.rstrip('\n').split('\t');new=x[3];why=x[4];c=None
        if 'вежбална' in new.lower():
            new=re.sub(r'([Вв])ежбална',r'\1ежбалница',new);c='Claude: „вежбалница“ (DRMJ: telpa vingrošanai [exercise room]); „теретана“ un „вежбална“ DRMJ nav, Vikivārdnīcā nonstandard'
        if x[0]=='clasp':
            t={'Копча •':'Затворач •','_копча_':'_затворач_','_Копчата_ на мојот ѓердан е скршена':'_Затворачот_ на мојот ѓердан е скршен','има златна _копча_':'има златен _затворач_','ја отворам _копчата_':'го отворам _затворачот_','_Копчата_ е мал метален _затворач_':'_Затворачот_ е мала метална направа за закопчување'}
            t={k:v for k,v in sorted(t.items(),key=lambda z:-len(z[0]))}
            for k,v in t.items():new=new.replace(k,v)
            new=new.replace('златен _затворач_','златен _затворач_').replace('златна _затворач_','златен _затворач_')
            c='Claude: „затворач“ (DRMJ 2. = tas, ar ko kaut ko aizver; recnik clasp; tarifas poz. 8308); lietvārda „копча“ DRMJ nav'
        if 'испупчен' in new.lower():
            new=new.replace('испупченост','испакнатост').replace('Испупченост','Испакнатост').replace('испупчености','испакнатости');c='Claude: „испакнатост“ (DRMJ „испакнат“ = kas izvirzīts, izceļas [protruding]; Vikivārdnīca „испакнатост“ = protuberance)'
        if c:n['par']+=1;why=c;P.append((os.path.basename(p),x[0],x[2],new))
        else:n['piem']+=1
        o.append('\t'.join([x[0],x[1],x[2],new,why]))
    open(O+os.path.basename(p),'w').write('\n'.join(o)+'\n')
print(n)
for q in P:print(*q[:2],'|',q[3])
