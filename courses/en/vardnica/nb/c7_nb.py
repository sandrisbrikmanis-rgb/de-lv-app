"""Claude 7. kārta: izvērtētie 1. palīga ieteikumi"""
import re,sys;sys.path.insert(0,'.')
import nbtok
A=' Ieteica 1. palīgs'
KA='Norsk ordbank un Bokmålsordboka: normā ir „kaps” (dsk. kapser) = cepure ar nagu; „caps” kā norvēģu vārds nav vārdnīcā.'+A
KR='Norsk ordbank un Bokmålsordboka: peldēšanas veids ir „krål” („krål og brystsvømming”); „crawl” kā norvēģu vārds nav vārdnīcā.'+A
TV='Norsk ordbank un Bokmålsordboka: tvīts = „tvitring” („publisere en tvitring”); „tweet” kā norvēģu vārds nav vārdnīcā.'+A
J=[(r'k-11|us-papildus',r'\bcapser\b','kapser',KA),(r'k-11|us-papildus',r'capsen\b','kapsen',KA),(r'k-11|us-papildus',r'\bcaps\b','kaps',KA),(r'k-11|us-papildus',r'\bCaps\b','Kaps',KA),
('k-17|us-k-17',r'\bcrawl\b','krål',KR),('k-17|us-k-17',r'\bCrawl\b','Krål',KR),('k-21',r'\btweeten\b','tvitringen',TV),('k-21',r'\btweet\b','tvitring',TV),('k-21',r'\bTweet\b','Tvitring',TV),
('k-03',r'\bWi-Fi\b','wifi','Norsk ordbank un Bokmålsordboka: raksta „wifi”; tā jau k-20:636.'+A),
('k-04',r'\bskinnleggen\b','skinnebeinet','„skinnlegg” vārdnīcā nav; shin = skinnebein (Norsk ordbank, Bokmålsordboka, trīs Vikivārdnīcas).'+A),
('k-09',r'\bgangovergang\b','fotgjengerovergang','„gangovergang” vārdnīcā nav; gājēju pāreja = fotgjengerovergang (Bokmålsordboka, piecas Vikivārdnīcas); tā jau k-20:273.'+A),
('k-17',r'\bjuss\b','jus','Abas formas ir normā; kursā visur citur ir „jus” (viens vārds visā kursā).'+A)]
P=[];N={};sg={}
for f,n,k,h,t in nbtok.cards():
    r=[];b=t.replace('_','\0')
    # nemaina *zilo*
    parts=re.split(r'(\*[^*]*\*)',t);o=[];w=None
    for p in parts:
        if not p.startswith('*'):
            for ff,a,c,why in J:
                if re.fullmatch(ff,f):
                    q=re.sub(a.replace(r'\b',r'(?<![A-Za-zæøå])',1) if a.startswith(r'\b') else a,c,p) if 0 else re.sub(r'(?<![A-Za-zæøå])'+a[2:].replace(r'\b','')+r'(?![A-Za-zæøå])' if a.startswith(r'\b') else a.replace(r'\b','')+r'(?![A-Za-zæøå])',c,p)
                    if q!=p:w=why;p=q
        o.append(p)
    u=''.join(o)
    if u!=t:P.append((f,n,[(t,u)],w))
R=[('k-18',579,'Framstikkende','Framspringende','salikteņa daļas ir vārdnīcā, kļūda nav pierādīta (Bokmålsordboka pati skaidro: „som står, stikker fram”); tas pats k-18:580–592'),
('k-08',586,'monteringslinja','samlebåndet','saprotams saliktenis, kļūda nav pierādīta; vajag kartītes vārdu „montering”'),
('k-07',564,'_lengdeøvelsen_','_øvelsen_ lengdehopp','saprotams saliktenis, kļūda nav pierādīta')]
