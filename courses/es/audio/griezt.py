# Nogriez klusumu MP3 beigas bez parkodesanas: atmet veselus kadrus (24 ms), atstaj 0,2 s pec runas.
import csv,os,math  # skana.csv: variants, fails, teksts, hz, ilgums, runas ilgums, maks., pauze, klusums beigas, dB
S='/home/claude/spa-audio';D='/home/claude/spa-cut'
def frames(b):
    i=0;o=[]
    BR=[0,8,16,24,32,40,48,56,64,80,96,112,128,144,160]
    while i+4<=len(b):
        assert b[i]==0xff and b[i+1]&0xfe==0xf2,(i,b[i:i+4].hex())   # MPEG-2 Layer III
        br=BR[b[i+2]>>4];assert (b[i+2]>>2)&3==1                     # 24 kHz
        n=72*br*1000//24000+((b[i+2]>>1)&1);o.append((i,n));i+=n
    assert i==len(b);return o
tot=[0,0]
for z in csv.reader(open('/home/claude/darbs/skana.csv')):
    v,n=z[:2];b=open(f'{S}/{v}/{n}','rb').read();f=frames(b)
    keep=min(len(f),len(f)-math.floor((float(z[8])-.2)/.024))
    os.makedirs(f'{D}/{v}',exist_ok=True);c=b[:sum(f[keep-1])];open(f'{D}/{v}/{n}','wb').write(c);tot[0]+=len(b);tot[1]+=len(c)
print(tot)
