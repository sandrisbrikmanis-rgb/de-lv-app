"""Claude 2. kārta: izvērtētie palīgu ieteikumi un paša atradumi"""
import collections,json,sys,os,glob
from c1_fi import K,T
A2=' Atrada 2. palīgs';KJ='kursa noteikums: kirjakieli, ne sarunvaloda'
Y='KTS: „kirjoittaa ylös” ir sarunvaloda (ark.), rakstu valodā „kirjoittaa muistiin”; Atrada Claude'.replace('; A','. A')
M='KTS: sammas, sammaksen; „sampaan” ir reta forma (harv.). Atrada Claude'
P=[('k-13',291,[('_outo_, epätavallinen','_outoa_, epätavallista')],K.replace(' Atrada Claude',A2)),
('k-15',53,[('_eloisa_','_eloisaa_'),('_animoitu_','_animoitua_')],K.replace(' Atrada Claude',A2)),
('k-25',168,[('_varattu_','_varattua_')],K),('k-26',135,[('_varattu_','_varattua_')],K),
('k-25',367,[('Poikani tykkää piirtää hevosia','Poikani piirtää mielellään hevosia')],'KTS: tykätä ir sarunvaloda (ark.); '+KJ+'.'+A2),
('k-23',605,[('kokkaamaan','laittamaan ruokaa')],'KTS: kokata ir sarunvaloda (ark.); '+KJ+'.'+A2),
('k-23',298,[('netistä','internetistä')],'KTS: netti ir sarunvaloda (ark.); citur kursā „internetistä”.'+A2),
('k-25',657,[('netistä','internetistä')],'KTS: netti ir sarunvaloda (ark.); citur kursā „internetistä”.'+A2),
('k-13',81,[('netissä','internetissä')],'KTS: netti ir sarunvaloda (ark.); citur kursā „internetissä”.'+A2),
('k-11',732,[('Kirjoittaa ylös','Kirjoittaa muistiin')],Y),('k-11',733,[('_kirjoittaa ylös_','_kirjoittaa muistiin_')],Y),
('k-11',738,[('_Kirjoita_ nimesi _ylös_ tähän luetteloon','_Kirjoita_ nimesi tähän luetteloon')],Y),('k-11',744,[('_kirjoittaa ylös_','_kirjoittaa muistiin_')],Y),
('k-22',229,[('_sampaaseen_','_sammakseen_')],M),('us-k-22',41,[('_sampaaseen_','_sammakseen_')],M),
('k-18',368,[('pitää huolta, katsoa perään','pitää huolta, huolehtia')],'KTS: „katsoa jkn perään” — paremmin: huolehtia. Atrada Claude'),
('k-21',89,[('paljonko työ tulee maksamaan','paljonko työ maksaa')],'„tulla tekemään” nākotnes kalks; KTS: „Tulen käsittelemään” — paremmin: „Käsittelen”. Atrada Claude'),
('k-04',740,[('on suljettu tiistaihin','on kiinni tiistaihin')],'KTS: „Liike on suljettu [paremmin: kiinni t. suljettuna] heinäkuun” (stāvoklis ar laika norādi). Atrada Claude'),
('k-15',400,[('on suljettu maanantaisin','on kiinni maanantaisin')],'KTS: „Liike on suljettu [paremmin: kiinni t. suljettuna] heinäkuun” (stāvoklis ar laika norādi). Atrada Claude')]
N={}
R=[('k-25',20,'Rahayksikön _punta_ merkki on £.','_Punnan_ merkki on £.','teikums ir pareizs: aiz „rahayksikön” nosaukums drīkst stāvēt nominatīvā; avota kļūdai nav. Ieteica 2. palīgs'),
('k-07',22,'Ei _ole tärkeää_, vaikka myöhästyisit.','Ei _haittaa_, vaikka myöhästyisit.','teikums ir pareizs un rāda virsraksta nozīmi „olla tärkeää”. Ieteica 2. palīgs'),
('k-14',536,'roikkuivat kuumuudessa ulkona','roikkuivat kuumuudessa ulkona suusta','teikums ir pareizs, avota kļūdai nav. Ieteica 2. palīgs'),
('k-23',529,'väriä _laivastonsininen_','väriä ’_laivastonsininen_’','krāsas nosaukums aiz sugas vārda „väriä” drīkst stāvēt nominatīvā; avota kļūdai nav. Ieteica 2. palīgs'),
('nod',2053,'Sanojen *my*, *your* ja *\'s*-päätteisen sanan jälkeen','Sanojen *my* ja *your* sekä *\'s*-loppuisen sanan jälkeen','tikai stils, kļūdas nav. Ieteica 2. palīgs')]
