# Spāņu audio (Spānija un Meksika)
Tvērums tāds pats kā vācu kursam: vārdi, daudzskaitļi, darbības vārdi, 796 teikumi un skaidrojošo kartīšu virsraksti. Nodarbībām, gramatikas lapām un kartīšu piemēriem audio nav (vācu kursā arī nav).

- `mp3/es/` 14 522 faili, balss es-ES-TrianaNeural; `mp3/mx/` 14 468 faili, balss es-MX-DaliaNeural. Azure AI Speech, 24 kHz/48k mono MP3, ierunāts 2026-12-24. Kopā 244 MB.
- `es.tsv`, `mx.tsv`: faila nosaukums ⇥ ierunātais teksts. Veido `tools/audio_saraksts.py`; nosaukums atkarīgs tikai no teksta.
- `ierunat.js`: ierunāšana lietotāja datorā (Azure atslēgu paņem no starpliktuves, nekur nesaglabā) → `public/audio-es/`. `parbaude.js` saskaita un iepako.
- `skana.py` izmēra skaņu, `griezt.py` nogriež klusumu beigās līdz 0,2 s bez pārkodēšanas (ceļi skriptos ir darba videi).
- Faili tīši nav mapē `public/`, lai tie nenonāktu lietotnē, kamēr nav izlemts, kā tos piegādāt.
- 2027-01-01: ierunāti 11 trūkstošie teksti (5 + 6), pielikti sarakstu beigās, lai skaņas gabalu secība nemainās; 15 vecie faili, ko kurss vairs nelieto, atstāti. `vel-jaierunat.txt` ir tukšs: trūkstošu nav.
