"""Claude 1. kārta: atrasts ar vārdnīcu un skriptiem"""
K='Norsk ordbank un Bokmålsordboka (Språkrådet, UiB): kāršu nosaukums ir viens salikts vārds ({}); šķirti rakstīt ir kļūda. Atrada Claude'
H='Bokmålsordboka: raksta šķirti „hvor hen”; „hvorhen” bokmål vārdnīcā nav, tas ir dāņu vārds (Dansk Sprognævn COR). Atrada Claude'
P=[('k-01',14,[('hvorhen','hvor hen')],H),('k-03',47,[('hvorhen','hvor hen')],H),
('k-04',56,[('_pepperet_','_pepperen_')],'Norsk ordbank, Bokmålsordboka: pepper ir tikai vīriešu dzimte (en pepper – pepperen); „pepperet” nav. Atrada Claude'),
('k-19',632,[('_spar_ ess','_sparess_')],K.format('sparess')),('k-19',635,[('_spar_ dame','_spardame_')],K.format('spardame')),('k-19',640,[('Hjerter konge','Hjerterkongen')],K.format('hjerterkonge')+'; angliski *the king*, tāpēc noteiktā forma'),
('k-25',139,[('_ruter_ konge','_ruterkonge_')],K.format('ruterkonge')),('k-25',144,[('_ruter_ dame','_ruterdame_')],K.format('ruterdame')),('k-25',147,[('hjerter ess','hjerteress')],K.format('hjerteress')),
('k-20',265,[('kurér','kurer')],'Bokmålsordboka: kurer (bez akcenta) = cilvēks, kas nogādā sūtījumu; „kurér” ir dāņu rakstība (COR), bokmål vārdnīcā tās nav. Atrada Claude')]
N={1365:('Hvem er frisk, og hvem får lov til å arbeide?','Angliski „… and who …”: izlaists „og”. Divus patstāvīgus jautājumus savieno „og” ar komatu pirms tā (Språkrådet kommaregler). Atrada Claude')}
R=[]
