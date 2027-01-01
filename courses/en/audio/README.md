# Angļu audio (Lielbritānija un ASV) — IERUNĀTS 2027-01-01, mp3 vēl nav šajā zarā
Balsis (lietotājs 2027-01-01): en-GB-SoniaNeural, en-US-JennyNeural. Tvērums kā spāņu kursam: vārdi, daudzskaitļi, nenoteiksmes, teikumi, kartīšu virsraksti.
- `gb.tsv`, `us.tsv`: fails ⇥ atslēga ⇥ ko ierunā (SSML). Veido `tools/audio_saraksts.py`. Pēc angļu teksta labojumiem palaist no jauna.
- `otras.json`: vārdi ar divām izrunām. Atslēga `v:<id>` vārds, `d:<id>` daudzskaitlis, `k:<id>` kartīte → `lead#2`. Lietotnei šiem ierakstiem jāņem „#2” fails, pārējiem parastais teksts.
- Izrunas: `tools/izrunas.py` (salīdzinātas ar Britfone, ipa-dict, CMUdict un g2p homogrāfu sarakstu).
- `ierunat.js`: palaiž lietotāja datorā.
