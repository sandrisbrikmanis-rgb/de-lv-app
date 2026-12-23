# Uzdevums: angļu skaidrojošo kartīšu pielāgošana ASV variantam
Mape `/home/claude/de-lv-app/courses/en/`. Pamatkartītes `cards/txt/k-NN.txt` ir britu (GB) angļu; tās NEMAINI. Lietotājs lietotnē redzēs tikai izvēlētā varianta kartīti.
Lasi: `cards/RULES-kartites.md`, katrai partijai `cards/txt/k-NN.txt` PILNĪBĀ (pa ~200 rindām) un `variants/us/cards/zimes/k-NN.txt` (automātiski atrastas aizdomīgas rindas: rindas nr., vārds, britu → ASV; ne visas ir jāmaina, un visas nav atrastas). ASV atbilsmes: `variants/us/vardi.tsv` (id, en, us), darbības vārdi `variants/us/verbi.tsv`.

## 1. fails: `variants/us/cards/labojumi/k-NN.tsv` (ASV)
Tabulatori, 4 lauki: `vārds⇥esošā rinda burtiski (ar marķējumu)⇥jaunā rinda⇥īss iemesls`. Tikai mainītās rindas.
Ja ASV angļu valodā vārdam paliek tikai VIENA nozīme: `vārds⇥NAV⇥-⇥iemesls` (citas rindas tad nevajag).
Maini, ja:
- virsrakstā ir (GB) nozīme → izņem to; (ASV) atzīmi noņem, nozīmi atstāj. Izkārto biežāko ASV nozīmi pirmo. Ja nozīmi izņem, jāaizstāj arī tās X/E/T rindas; vietā jauns piemērs palikušai nozīmei (nedrīkst atkārtot citu piemēru). „Svarīgi” drīkst palikt „Britu angļu valodā … nozīmē arī …”.
- angļu teikumā vai paraugā ir britu rakstība (colour, centre, travelled, practise), britu vārds (flat, lorry, shop kā parasts veikals, holiday = atvaļinājums, at the weekend, mum, car park, maths, film kinoteātrī → movie, ill → sick, tin → can u. c.), britu gramatika (have got, I've just…, spelt, shan't), nauda pounds/pence → dollars/cents, ja teikums nav par Lielbritāniju.
- stāvi: ASV first floor = pirmais stāvs, second floor = otrais (parasti maina tikai latviešu tulkojumu: „trešajā stāvā” → „otrajā stāvā”).
- izrunas vai lietojuma apgalvojums ASV nav patiess (piem., britu izruna, „nesaki …”), vai rinda māca britu formu kā galveno. Uzraksti no ASV skatpunkta: „Amerikāņi saka …; briti — …”.
Nemaini neitrālas rindas, arī piezīmes „Briti saka X, amerikāņi — Y”, ja tās ir pareizas abiem. Teikumi par Londonu, mārciņām Anglijā u. tml. drīkst palikt, ja tie paši ir par Lielbritāniju un valoda der ASV. Latviešu tulkojumu maini tikai, ja mainās jēga. Izcēlums `*…*` un `_…_` jāsaglabā, zilais ir kartītes vārds.
Neko neizdomāt; šaubīgu ASV lietojumu pārbaudi (WebSearch, līdz 10 vaicājumiem).

## 2. fails: `variants/us/cards/gb-labojumi/k-NN.tsv` (GB tīrīšana, tas pats formāts)
Tikai kartītēm, kuru VIRSRAKSTĀ ir (GB) vai (ASV): GB virsrakstā (GB) atzīmi noņem; (ASV) nozīmi izņem un tās X/E/T rindas aizstāj (par ASV drīkst palikt piezīme „Svarīgi”). Ja GB paliek viena nozīme → NAV.

## Pārbaude
`python3 tools/build_us_cards.py k-NN` → KĻŪDAS 0. Tad pārlasi savus labojumus: angļu dabiskums ASV, latviešu locījumi, vai katrai virsraksta nozīmei ir piemērs.
Raksti TIKAI savus 2 failus katrai partijai (rīks būvē `build/`). Nekādu git komandu, nelieto citus aģentus. Atbildē (līdz 20 rindām): katrai partijai mainīto kartīšu skaits, NAV vārdi (ASV un GB atsevišķi), šaubīgās vietas, kas nav pārbaudīts.
