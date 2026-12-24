"""Meksikas spāņu frāzes skaidrojumos (frazes.json) ielikt valodas l tekstā ar krāsu zīmēm. apply(l) -> ({(id,es,lauks):teksts}, neizdevās[])"""
import re,json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mx_nozimes as X
F=json.load(open(X.D+'frazes.json'))
CON=r'(?:\s*[,،;]?\s*(?:[^\W\d_]{1,6}\s+)?)'
B={'el coraje':{'estar enfadado':'estar enojado','Estoy enfadado contigo':'Estoy enojado contigo'},'la media':{'de media':'en promedio','Duermo siete horas de media':'Duermo siete horas en promedio'},
'animado':{'dibujos':'video'},'la cervecería':{'quedar':'verse','tapas':'botanas','camarero':'mesero'},'la renta':{'piso':'departamento','pagar un piso':'pagar un departamento'},
'citar':{'quedar con':'verse con','He quedado con Ana':'Voy a verme con Ana'},'ingresar':{'en':'a','ingresar en el ejército':'ingresar al ejército'},'la escayola':{'escayolar':'enyesar','Me escayolaron la pierna':'Me enyesaron la pierna'},
'grabar':{'vídeo':'video','móvil':'celular'},'perezoso':{'pereza':'flojera','Me da pereza salir':'Me da flojera salir'},'la tensión':{'el suspense':'el suspenso','una película de suspense':'una película de suspenso','suspense':'suspenso'},
'practicar':{'jugar a':'jugar','Juego al fútbol':'Juego futbol'},'la luz':{'factura':'recibo','una factura':'un recibo','pagar una factura':'pagar un recibo'},'presentar':{'conducir':'manejar'},'la apuesta':{'el tipo de interés':'la tasa de interés','tipo de interés':'tasa de interés'}}
DEL={'se':'os laváis','mudarse':'os','el futuro':'-éis'}
VR=re.compile(r'(?<!\w)[^\W\d_]*(?:áis|éis|dais|vais|veis|sois|disteis|ís)(?!\w)')
def blues(s,m): return re.sub(r'\*([^*]+)\*',lambda q:'*'+swap(q[1],m)+'*',s)
def swap(b,m):
    p=re.match(r'^(.*?)([.!?…]*)$',b); k=p[1]
    for a,c in m.items():
        if k==a: return c+p[2]
        if k==a[0].upper()+a[1:]: return c[0].upper()+c[1:]+p[2]
    return b
def apply(l):
    T=X.load(l);S={};bad=[]
    for f in F:
        k=(f['id'],f['es'],f['lauks']); s=S.get(k) or T[k[:2]][1][{'x':'X','t':'T','i':'I'}[k[2][0]]][int(k[2][1])]
        a,b=f['bija'],f['ir']
        if f['es']=='la valla' and 'žogs' in a: continue   # tulkojama vienība
        n=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',lambda m:b,s)
        if n==s and a[0].isalpha():   # sākumburts citā reģistrā
            n=re.sub(r'(?<!\w)'+re.escape(a[0].swapcase()+a[1:])+r'(?!\w)',lambda m:(b[0].upper() if m[0][0].isupper() else b[0].lower())+b[1:],s)
        if n==s:
            a=f['bija']; e=f['es']
            if e in('la lata','la amonestación'):
                x,y,z=('el bote','el tarro','el frasco') if e=='la lata' else ('una bronca','una regañina','un regaño')
                n=re.sub(r'\*'+x+r'\*[^*]{1,14}\*'+y+r'\*','*'+z+'*',s)
            elif e in B and (n:=blues(s,B[e]))!=s: pass
            else:
                d=DEL.get(e) or (VR.search(a) and VR.search(a)[0])
                if d and VR.search(a) or e=='mudarse':
                    q=re.escape('*'+d+'*'); n=re.sub(r',\s*'+q+r'(?=\s*[,،])','',s)
                    if n==s:   # pēdējais sarakstā: „*a*, *b* un *áis*”
                        n=re.sub(CON+q,'',s)
        if n==s: bad.append((k,f['bija'],f['ir'],s))
        S[k]=n
    return S,bad
if __name__=='__main__':
    for l in sys.argv[1:]:
        S,b=apply(l); print('##',l,len(S),len(b))
        for x in b: print('  ',*x[0],'|',x[1],'→',x[2],'|',x[3])
