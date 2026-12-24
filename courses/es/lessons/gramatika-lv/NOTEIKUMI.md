# Gramatikas lapas spāņu kursam (latviešiem) — noteikumi rakstītājam
Paraugs: `01-pagatne.json` (tieši tāda uzbūve un tonis). Tēmu saraksts ar labiem teikumiem: `/home/claude/w/gram/index.html` (tēmu numuri ir tur) un sīkāk `/home/claude/w/gram/temas-1.md…8.md`. Kas jau ir Kursā: `/home/claude/w/gram/kurss-gramatika.txt` (gramatika) un `kurss-viss.txt` (visi teikumi un vārdiņi).
Fails: `/home/claude/w/lapas/NN-nosaukums.json`. Lauki: id, title, subtitle (spāniski), pec („Ieteicams pēc N. nodarbības” — nodarbība, pēc kuras skolēns zina vajadzīgo; ja vajag citu gramatikas lapu, piem., „pēc lapas Pagātne”), intro, sections[{title, b:[bloki]}].
Bloki: text {t,s}; list {t,rows:[[es, lv, (piezīme)]]}; ex {t,rows:[[es, lv]]}; forms {t,head,rows} (6 personas); cards {t,rows:[[lv, es]]}. Spāņu vārdus latviešu tekstā liek *zvaigznītēs*; ex un cards spāņu teikumos zvaigznīšu nav.
1. Sadaļas: 1. īss pārskats (galvenā doma + 2–3 teikumi); „Vārdiņi” (visi jaunie vārdi, ko lieto teikumos); 1–4 skaidrojuma sadaļas; vajadzības gadījumā „Uzmanies” (latviešiem raksturīgās kļūdas); pēdējā vienmēr „Pārtulko” (6–8 kartītes, LV → ES, citi teikumi nekā piemēros). Neliela tēma = īsa lapa, neko nestiep.
2. Teikumi īsi, dabiski, Spānijas spāņu valodā; vārdi pēc iespējas no 1.–21. nodarbības; pārējie „Vārdiņos”. Pagātni, nākotni, subjuntivo lieto tikai lapās, kur tā ir tēma vai kur lapa pēc `pec` to jau paredz.
3. Personvārdi kā Kursā: Pablo, María (Marija), Ana, Luis (Luiss), Elena, Carmen (Karmena) u. c. Seviļa raksta Sevilja, Goja — Goija.
4. Latviešu valoda vienkārša, pareiza, uzruna „tu”; pilni teikumi; terminus skaidro ar vienkāršiem vārdiem. Tulkojums dabisks un precīzi atbilst spāņu teikumam (laiks, persona).
5. Neraksti pārāk stingrus likumus („vienmēr”, „nekad”), ja ir izņēmumi. Meksikas atšķirību piemin tikai tad, ja tā ir būtiska, un droši zināma.
6. Nekopē vārdnīcu vai grāmatu tekstus. Tīmekli un git nelieto, citus palīgus nelaid, citus failus nemaini.
7. Beigās `python3 /home/claude/w/lapas/parbaude.py <faili>` — 0 kļūdu; nezināmos vārdus ieliek „Vārdiņos” vai maina teikumu (personvārdi un pilsētas drīkst palikt). Izlasi pats vēlreiz. Atbildi īsi: faili, teikumu skaits, šaubas.
8. LV tekstā vienmēr „nodarbība”, nekad „lekcija” (lietotāja lēmums 2026-12-24).
9. „Pārtulko” kartītei jābūt vienai skaidrai atbildei: ja der vairākas (dzimte, tu/Jūs, laiks, cits vārds), pievieno īsu norādi iekavās, piem., „(sieviete saka)”, „(draugiem)”, „(ar *ser*)”. Norāde nedrīkst būt divdomīga. Darītājam ar vīriešu/sieviešu formu, kas LV nav redzama, vajag norādi.
10. Tā lapa vēlāk tiks tulkota 31 valodā: salīdzinājumus ar latviešu valodu liec tikai tur, kur tie tiešām palīdz, un raksti tos īsi un patiesi.
