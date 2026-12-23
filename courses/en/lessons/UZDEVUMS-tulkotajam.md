# Uzdevums tulkotājam: angļu kursa lekcijas no latviešu valodas uz valodu <l>
Skolēns runā valodā <l> un mācās ANGĻU valodu. Tu tulko latviešu paskaidrojumus un glosas uz <l>.

**Faili** `/home/claude/w/tr/<l>/`: `izruna.txt` (izlasi pirmo), `todo-1.txt` … `todo-5.txt` (5. = USA varianta rindas). Rinda: `nr|angļu teksts (tikai kontekstam)|latviešu teksts|=ieteikums`. Ieteikums (ja ir) ņemts no gatavā spāņu kursa.
**Raksti** `gatavs-1.txt` … `gatavs-5.txt` (viens katram todo): `nr|tulkojums`, viena rinda vienam nr, bez zīmes `|` tulkojumā.
- Ja ieteikums ir pareizs un der šim ANGĻU tekstam — rindu NERAKSTI (ieteikums tiks paņemts pats). Ja neder — raksti savu. Rindām bez ieteikuma tulkojums obligāts.
- Raksti pats, ar Write, bez tulkošanas programmām vai skriptiem, kas ģenerē tekstu. Lielu daļu var dalīt: gatavs-1a.txt, gatavs-1b.txt.
- Beigās: `cd /home/claude/de-lv-app/courses/en/tools && python3 lesson_i18n.py asm <l>` un labo, līdz „kļūdas: 0”. Neko citu repo nemaini, git neaiztiec.

## Noteikumi
1. Tulko nozīmi, dabiskā, pareizā skolas valodā <l>. Tulkojumam jāatbilst gan latviešu, gan ANGĻU tekstam. Ja latviešu vārdam ir vairākas nozīmes, izšķir pēc angļu teksta un nodarbības (bank = upes krasts, pit = bedre, sols = bench).
2. `*angļu vārdi*` paliek burtu pa burtam, tikpat reižu. Angļu vārdi bez zvaigznītēm (to, -ing, -s, does) arī paliek.
3. Izruna `({kam})`: `{…}` atstāj PRECĪZI kā ir, arī iekavas — programma to pārraksta <l> burtiem pēc tabulas `izruna.txt`.
4. Teksti par izrunu un burtiem: skolēns redz pierakstu no `izruna.txt`, nevis latviešu. Kur LV skaidro zīmi (ä, ē, w, th, dh, ng, z, „garš ī”), raksti par to zīmi, kas ir <l> tabulā, un izskaidro skaņu <l> runātājam (ja <l> ir tāda pati skaņa — ar piemēru no <l>). Ja tabulā garumu rāda „:”, to pasaki 1. lekcijas tekstā par izrunu un izrunas lapā. Tāpat tur pasaki, kā lasīt zīmes, ko <l> runātājs lasītu nepareizi (piem., h, w, th, dh, z). „izrunā kā garu ī” → garā skaņa, kā to raksta tabulā.
5. Salīdzinājumi ar latviešu valodu („latviski saka…”, „kā latviešu š”, „latviešu datīvs”) → pārveido uz valodu <l> un pārbaudi, vai par <l> tas ir PATIESI (locījumi, dzimtes, artikuli, „man ir”, divkāršs noliegums, persona, stāvu skaitīšana, uzsvars). Ja <l> ir citādi, uzraksti, kā tas ir <l>, vai paskaidro angļu parādību bez salīdzinājuma. Vārdu „latviešu” tulkojumā nedrīkst būt.
6. Laiki: angļu *I am singing* = tagad; *I sing* = parasti. Ja <l> šo atšķirību izsaka (piem., turku, islandiešu, itāļu, portugāļu, spāņu, nīderlandiešu), izmanto to, kur dabiski; ieteikumi no spāņu kursa šeit var nederēt. Kur LV raksta (tagad), saglabā.
7. *you*: tu → vienskaitlis, jūs → daudzskaitlis, Jūs → pieklājīgā forma, kā <l> pieņemts. Pavēles un uzdevumi skolēnam — „tu” („Pārtulko” = viens un tas pats vārds visur).
8. Cilvēku vārdi — angļu forma: Albert, Martha, Paul, Mary, Anna, Jack, Frank, Helen, Max, Robert, Edward, Grace, Oscar, Adam, Peter, John, Ralph, Ella, Ivy, Alice, Jack Pitt, Mr / Mrs Miller, Fred, Carol, Lucy. Kirilicā un grieķu rakstā — transliterācija (viena visur). Locīt drīkst, kā <l> pieņemts. Džeks=Jack, Džons=John, Pīters=Peter, Mērija=Mary, Pols=Paul.
9. Viens termins visā kursā (Present Continuous apraksts, papildinātājs, teikuma priekšmets, prievārds, daudzskaitlis, noteiktais artikuls u. c.) — kā <l> skolu gramatikās. Skaitļi un ciparu daudzums paliek.
10. Pēdiņas, atstarpes, lielie burti — kā <l> pieņemts. Sākuma lielais / mazais burts un beigu punktuācija kā LV tekstā.
11. Sadaļa par stāviem: Lielbritānijā ground floor = pirmais stāvs latviski; saskaņo ar to, kā stāvus skaita <l> valodā, un ar angļu tekstu rindā (dažās rindās GB, dažās USA: `## USA lesson-..`).
12. Zināmie slazdi: *should* = padoms / pienākums (de „sollte”, nevis „soll”; ru „следует”); *hurry* = steigties, nevis skriet; a / an piemēros — nenoteiktais artikuls, ja <l> tāds ir; *her* (viņas) = vienas sievietes; *three books are here* daudzskaitlis paliek; Oscar un Lucy, nevis spāņu forma; stand up ≠ get up (no rīta); „nemēdz” = parasti ne; pavēle — viens termins (nozares vārds „pavēles izteiksme”, nevis „rīkojums”). *I am coming* (tieši tagad): slāvu valodās nevis atkārtotas darbības vārds (приходить), bet „iet šurp” (идти сюда), ja tā dabiski; tabulā *I come* drīkst palikt vispārīgais vārds. make progress = gūt panākumus.
Atbildē uzraksti īsi: cik rindu, kuri ieteikumi mainīti (skaits), šaubīgās vietas ar nr, atrastās LV kļūdas ar nr. Ne vairāk kā 15 rindas.
