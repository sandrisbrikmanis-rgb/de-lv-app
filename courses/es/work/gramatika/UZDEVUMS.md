# Uzdevums lasītājam
Spāņu kursā (latviešiem) 1 021 vecā kartīte tiks pārcelta uz arhīvu. Jānoskaidro, KĀDA GRAMATIKA pazustu, jo tās nav sadaļā Kurss.
1. Izlasi `kurss-gramatika.txt` (viss, kas Kursā izskaidrots). Ja vajag, meklē `kurss-viss.txt` (arī dialogi un vārdiņi).
2. Izlasi SAVU failu `old-N.txt` pilnībā, kartīti pēc kartītes (X skaidrojums, E piemērs, C salīdzinājums, T padoms, I svarīgi). Lasi pats, nevis ar skriptu vai atslēgvārdiem.
3. Katrai kartītei raksti vienu rindu failā `out-N.tsv` (TAB): `id<TAB>es vārds<TAB>kodi<TAB>īsa piezīme latviski`
   - kodi = gramatikas tēmas, ko kartīte IZSKAIDRO un kas Kursā NAV (atdalīti ar komatu); `KURSS` ja gramatika jau ir Kursā; `VARDS` ja kartīte ir tikai par vārda nozīmi, lietojumu vai līdzīgiem vārdiem, bez gramatikas likuma.
   - Kods jāliek tikai tad, ja likums ir pateikts, nevis vienkārši forma parādās piemērā.
4. Katrai tēmai failā `temas-N.md`: kods, ko tieši māca (1–3 teikumi latviski), kāpēc Kursā nav (vai ir tikai daļēji – kurā lekcijā), un 2–4 LABĀKIE pilnie piemēri no kartītēm, burts burtā: `spāņu teikums = latviešu teikums (id)`.
5. Ja kartītē pamani kļūdu, `kludas-N.txt`: id, teksts, kas nav pareizi. Neko citu nemaini.
## Tēmu kodi (lieto šos; jaunu liec tikai, ja neder neviens, ar īsu nosaukumu)
SUBJ_GRIBA (quiero que, es importante que…), SUBJ_KAD (cuando/hasta que/en cuanto + nākotne), SUBJ_PARA (para que, sin que, antes de que, a menos que…), SUBJ_SAUBAS (no creo que, dudo, ojalá, quizá), SUBJ_CITS (aunque u. c.), SUBJ_FORMAS,
SI_NOSAC (si + tagadne; si tuviera…), KONDIC (me gustaría, podría),
PAG_INDEF (pretérito indefinido: fui, hice), PAG_PERF (he hecho), PAG_IMPF (era, tenía), PAG_IZVELE (indefinido vai imperfecto; nozīmes maiņa supe/sabía), DIVDABIS (hecho, roto, abierto), PLUSKV (había hecho),
NAKOTNE (haré; ir a + infinitīvs), GERUND (estoy haciendo; seguir/llevar + -ndo), TAG_NEREG (neregulāra tagadne, kuras Kursā nav: conozco, sé, oigo…), PAVELE_NO (no hagas), PAVELE_NEREG (pon, di, sé…, ja Kursā nav),
PRIEV_DARB (darbības vārds + prievārds: pensar en, soñar con…), PRIEV_IPAS (īpašības vārds + prievārds: harto de), PRIEV_LAIKS (desde hace, dentro de, a las…), PORPARA, 
REFL_NOZIME (ir/irse, dormir/dormirse: nozīmes maiņa), REFL_BEZPERS (se vende, se dice), REFL_NEJAUSI (se me ha olvidado), REFL_SAVST, REFL_CITS (Kursā nav),
GUSTAR_TIPS (me duele, me falta, me importa…), VIETN_DUBULT (se lo doy, dámelo), LE_LO,
SERESTAR (ser/estar ar īpašības vārdu; nozīmes maiņa; notikumi ar ser), HAY_ESTAR,
DZIMTE_IZN (el problema, la mano; el agua), DZIMTE_NOZ (el capital/la capital), DSK (neregulārs, tikai daudzskaitlis: las gafas), ARTIK (artikula lietojums),
IPAS_VIETA (gran/grande, buen; vieta maina nozīmi), IPAS_FORMA, APST_MENTE, SALIDZ, SKAITLI, NOLIEG (nada, nadie, nunca, tampoco), RELAT (que, quien, lo que, cuyo), SAIKLI (sino/pero, y→e, o→u), PER_INF (acabar de, dejar de, soler, tener que…), PASIVS, UZSVARS (sí/si, uzsvara zīmes), VILTUS (viltus draugi), DARB_KAM (preguntar/pedir a; netiešais papildinātājs)
Raksta failus tikai šajā mapē. Tīmekli nelieto. Git neaiztiec. Beigās atbildi īsi: cik kartīšu izlasīts, cik kodu, cik kļūdu.
