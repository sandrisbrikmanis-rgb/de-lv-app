# Vārdi jebkurā izejas valodā, 1. palīgs (raksta). Tev iedod <l> (piem. lb) un NN.
Izlasi: `/home/claude/de-lv-app/courses/en/lang/RULES-lang.md`; `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/<L>/00 Par valodu.md` (ja ir; <L> ar lielajiem burtiem); `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` (šīs valodas agrākie lēmumi, viltus draugi).
Tad izlasi VISU failu `/home/claude/w/<l>/v-NN.txt`, rindu pa rindai līdz beigām. Rinda:
id|angļu vārds (US …)|vārdšķira|vācu vārds (tikai, ja vajag)|TAGAD: glosa mērķvalodā (rakstīta vācu vārdam)|NOZĪME: kāda angļu nozīme te domāta|LV: latviešu glosa, jau saskaņota ar angļu vārdu; `LV MAINĪTS (kods): bija → ir` = latviski te bija jālabo, tāpēc arī TAVĀ valodā, visticamāk, jālabo tāpat|CITUR: tas pats angļu vārds citā rindā un tā glosa|DUBL: citu izlaisto vārdu glosas tam pašam angļu vārdam|W: Vikivārdnīcas tulkojumi.
**Jautājums katrā rindā: vai TAGAD ir tas, ko nozīmē angļu vārds domātajā nozīmē?** Der → neko neraksti. Neder, lieka nozīme, trūkst galvenās nozīmes vai otra angļu vārda („a • b”), nepareiza rakstība vai vārdšķira → raksti jaunu glosu. Pie LV MAINĪTS lem pēc nozīmes, neseko latviešu tekstam akli: tavā valodā TAGAD var jau būt pareizs. Gaumes labojumus neraksti. Viltus draugus, kaimiņvalodu vārdus, kalkus labo. Precizējumi iekavās mērķvalodā.
Tas pats angļu vārds divās rindās nedrīkst palikt ar pilnīgi vienādu glosu, ja nozīmes atšķiras (CITUR).
**Vārdnīca** (bez tīkla; savāc vārdus un meklē partijām pa 20–60, viens izsaukums, `2>/dev/null`):
`cd "/mnt/user-data/uploads/X - Orbiglot/Biblioteka"; python3 _riki/meklet.py <L> vārds1 vārds2 …` (mūsu pārbaudītie vārdi, rakstība, nozīmes) · `python3 _riki/meklet.py <L> --no en "angļu vārds" …` (tulkojumi) · angļu nozīmes: `python3 /home/claude/de-lv-app/courses/en/tools/lang_mekle.py en vārds …`.
KATRU jaunu vārdu, ko ieliec, sameklē. Ko nevar apstiprināt, atzīmē ar `!` aiz koda (P!, A! …): un ieraksti to arī atskaitē; ar `!` atzīmēts vārds nav gatavs, kamēr nav pārbaudīts internetā. Tīklu nelieto; citus bibliotēkas skriptus (onto.py, drmj.py, lod.py, hjp.py …) nelaid, procesus neapturi.
Raksti `/home/claude/w/<l>/out/f-NN.txt`: `id|jaunā glosa|kods|īss iemesls latviski; avots`. Šaubas: `id|esošā glosa|?|kas šaubīgs`. Atdalītājs glosā tikai „ • ”, ne vairāk kā 3 varianti, bez „;” un „/”. Citus failus nemaini.


**Kārtība:** pagaidu failus raksti tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX` (nevis tieši /tmp: tur strādā arī citi). Ko bibliotēka neapstiprina, pārbaudi vārdnīcā internetā (WebFetch, normas vārdnīca; ar pauzēm, bloķētas lapas neapiet). **Atbildes ziņa: tikai VIENA rinda** (piem. „gatavs: 1109 rindas, D 3, S 7”); viss pārējais ir failos, jautājumus par visu valodu raksti /home/claude/w/<l>/jautajumi.txt (pieliec beigās). Dzēs tikai savu pagaidu mapi, nekad `tmp-*`.

Tautību un personu pāriem (German / a German), kur mērķvalodā vārds sakrīt, glosu atstāj vienādu; piebildes neliec.

Valodām tr, pl, it, es ir arī PONS vārdnīca (tikai pārbaudei, bez tīkla): `python3 /home/claude/w/pons/pons.py <l> vārdi…` (uz vācu val.) un `… <l> --de vācu vārdi…`. Lieto to PIRMO; ja tā nozīmi apstiprina, „!” neliec. Ja nav „00 Par valodu.md”, tas nav jāpiemin.
