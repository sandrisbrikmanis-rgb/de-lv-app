"""Claude 1. kārta: likumu pārbaudes"""
KM='Kartītes rakstītas bez „startkomma” (kursa noteikums). Dansk Sprognævn (Kommaregler): princips visā tekstā vienāds; komats pirms palīgteikuma lieks. Atrada Claude'
P=[(f,n,[(a,b)],KM) for f,n,a,b in [
('k-04',202,'cold«, når','cold« når'),('k-04',253,'*fun*, når','*fun* når'),('k-05',458,'*in the square*, når','*in the square* når'),('k-05',546,'_race_, når','_race_ når'),
('k-06',287,'toasts«, når','toasts« når'),('k-06',390,'teared«, når','teared« når'),('k-06',797,'experiences«, når','experiences« når'),('us-k-04',46,'*felt*, når','*felt* når'),
('k-06',50,'street«, hvis','street« hvis'),('us-k-06',5,'street«, hvis','street« hvis'),('k-05',662,'*dorm*, mens','*dorm* mens'),('k-19',713,'*badge*, mens','*badge* mens'),('us-k-05',73,'amerikanerne, mens','amerikanerne mens'),('k-04',747,'steder, selvom','steder selvom')]]
P+=[('k-15',351,[('på et spa','på et kursted')],'COR (Dansk Sprognævn, Retskrivningsordbogen 5.1): spa ir tikai fælleskøn (en spa), ne „et spa”, un DanNet „en spa” ir burbuļvanna; kursted (et) ir otrā nozīme tajā pašā rindā. Atrada Claude')]
N={}
R=[]
