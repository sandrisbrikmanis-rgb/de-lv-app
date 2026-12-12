/*
 * ai-tutor-core.js — X Orbiglot AI skolotāja kodols (1. posms, izmēģinājums)
 *
 * Vācu valodas sarunu skolotājs latviešu skolēnam.
 * Šeit ir TIKAI loģika: instrukcija (sistēmas uzvedne), 4 situācijas ar vārdu
 * sarakstiem no lietotnes kartītēm (data/a1.js, a2.js, b1.js), ziņu veidošana
 * un atbildes JSON parsēšana/validācija. Nav lapas, nav lietotnes koda, nav
 * savienojuma ar Claude — to dod izsaucējs (izmēģinājuma lapa vai vēlāk
 * lietotnes starpserveris).
 *
 * Lietošana:
 *   const core = AITutorCore;
 *   const conv = core.startConversation("veikals", "A1", { mode: "teksts" });
 *   // conv.history[0] = skolotāja sākuma replika (role "assistant", JSON teksts)
 *   const req = core.buildRequest(conv, "Ich möchte ein Brot.");
 *   // req.messages -> sūtīt Claude (masīvs {role, content}, beidzas ar "user")
 *   const parsed = core.parseReply(claudeText, { studentText: "Ich möchte ein Brot." });
 *   if (!parsed.ok) { const retry = core.buildRepairRequest(req, claudeText, parsed.errors); ... }
 *   core.commitTurn(conv, "Ich möchte ein Brot.", parsed.value);
 *
 * Darbojas pārlūkā (window.AITutorCore) un Node (module.exports).
 */
(function (root) {
  "use strict";

  var VERSION = "0.1.0-izmeginajums";

  /* ---------- Kļūdu veidi (lauks labojumi[].veids) ---------- */
  var ERROR_TYPES = [
    "locījums",
    "dzimte",
    "vārdu secība",
    "darbības vārda forma",
    "vārda izvēle",
    "pareizrakstība",
    "cits"
  ];

  /* ---------- Līmeņu noteikumi skolotāja valodai ---------- */
  var LEVEL_RULES = {
    A1: {
      words: 8,
      sentences: "1–2 īsi teikumi",
      grammar: "Präsens; vienkārši jautājumi (W-Fragen, ja/nē); modālie darbības vārdi möchten/können; bez palīgteikumiem; Perfekt tikai ļoti bieži lietotiem darbības vārdiem.",
      explain: "ļoti vienkārši, viens teikums, bez sarežģītiem terminiem (drīkst: nominatīvs, akuzatīvs, datīvs, vīriešu/sieviešu/nekatrā dzimte)."
    },
    A2: {
      words: 12,
      sentences: "2–3 teikumi",
      grammar: "Präsens, Perfekt, modālie darbības vārdi, imperatīvs (Sie), palīgteikumi ar weil/dass/wenn retumis; datīvs un akuzatīvs ar prievārdiem.",
      explain: "īsi, 1–2 teikumi, ar likumu un piemēru, ja vajag."
    },
    B1: {
      words: 18,
      sentences: "2–4 teikumi",
      grammar: "visi bieži lietotie laiki (Präteritum no sein/haben/modālajiem), palīgteikumi, Konjunktiv II pieklājīgos lūgumos (könnten, hätte gern), relatīvie teikumi retumis.",
      explain: "1–2 teikumi, drīkst lietot gramatikas terminus."
    }
  };

  /* ---------- Situāciju vārdi no lietotnes kartītēm ----------
   * Formāts: [vācu (ar artikulu), latviešu, līmenis, avots?]
   * avots "papildu" = vārds nav A1–B1 kartītēs (data/a1.js, a2.js, b1.js), pievienots situācijai.
   * Ģenerēts no repo datiem 2026-12-12 (work/mkwords.py).
   */
  var SITUATION_WORDS = {
    iepazisanas: [
      ["heißen", "saukties • nozīmēt", "A1"],
      ["kommen", "nākt", "A1"],
      ["aus", "no", "A1"],
      ["das Land", "valsts • zeme", "A1"],
      ["die Stadt", "pilsēta", "A1"],
      ["das Jahr", "gads", "A1"],
      ["alt", "vecs", "A1"],
      ["der Beruf", "profesija", "B1"],
      ["arbeiten", "strādāt", "A1"],
      ["studieren", "studēt", "A2"],
      ["der Student", "students", "A1"],
      ["die Familie", "ģimene", "A1"],
      ["der Bruder", "brālis", "A1"],
      ["die Schwester", "māsa", "A1"],
      ["verheiratet", "precējies", "A1"],
      ["ledig", "neprecējies", "A2"],
      ["das Kind", "bērns", "A1"],
      ["die Eltern", "vecāki", "A1"],
      ["die Sprache", "valoda", "A1"],
      ["sprechen", "runāt", "A1"],
      ["lernen", "mācīties", "A1"],
      ["deutsch", "vācu", "A1"],
      ["der Freund", "draugs", "A1"],
      ["die Freundin", "draudzene", "A1"],
      ["schön", "skaists", "A1"],
      ["bitte", "lūdzu", "A1"],
      ["gut", "labs", "A1"],
      ["morgen", "rīt", "A1"],
      ["der Abend", "vakars", "A1"],
      ["die Adresse", "adrese", "A1"],
      ["die Straße", "iela", "A1"],
      ["der Vorname", "vārds", "A1"],
      ["der Nachname", "uzvārds", "A1"],
      ["lesen", "lasīt", "A1"],
      ["die Musik", "mūzika", "A1"],
      ["hören", "dzirdēt • klausīties", "A1"],
      ["der Sport", "sports", "A2"],
      ["spielen", "spēlēt", "A1"],
      ["kochen", "gatavot", "A1"],
      ["reisen", "ceļot", "A2"],
      ["gern", "labprāt", "A1"],
      ["der Lehrer", "skolotājs", "A1"],
      ["der Arzt", "ārsts", "A2"],
      ["der Mann", "vīrietis • vīrs", "A1"],
      ["die Frau", "sieviete • sieva", "A1"],
      ["das Wochenende", "nedēļas nogale", "A1"],
      ["danken", "pateikties", "A1"],
      ["die Herkunft", "izcelšanās", "B1"],
      ["wohnen", "dzīvot", "A1", "papildu"],
      ["der Name", "vārds", "A1", "papildu"],
      ["Lettland", "Latvija", "A1", "papildu"],
      ["das Hobby", "hobijs", "A1", "papildu"],
      ["Hallo!", "Sveiki!", "A1", "papildu"],
      ["Tschüss!", "Atā!", "A1", "papildu"],
      ["danke", "paldies", "A1", "papildu"]
    ],
    veikals: [
      ["kaufen", "pirkt", "A1"],
      ["kosten", "maksāt", "A1"],
      ["der Preis", "cena", "A1"],
      ["billig", "lēts", "A1"],
      ["teuer", "dārgs", "A1"],
      ["das Geld", "nauda", "A1"],
      ["bezahlen", "samaksāt", "A2"],
      ["die Kasse", "kase", "A2"],
      ["die Tüte", "tūta", "A2"],
      ["das Brot", "maize", "A1"],
      ["das Brötchen", "maizīte", "A1"],
      ["die Milch", "piens", "A1"],
      ["der Käse", "siers", "A1"],
      ["die Butter", "sviests", "A1"],
      ["das Ei", "ola", "A1"],
      ["der Apfel", "ābols", "A1"],
      ["die Banane", "banāns", "A1"],
      ["die Tomate", "tomāts", "A1"],
      ["die Kartoffel", "kartupelis", "A1"],
      ["das Fleisch", "gaļa", "A1"],
      ["der Fisch", "zivs", "A1"],
      ["das Wasser", "ūdens", "A1"],
      ["der Saft", "sula", "A1"],
      ["der Kaffee", "kafija", "A1"],
      ["der Tee", "tēja", "A1"],
      ["der Zucker", "cukurs", "A1"],
      ["das Salz", "sāls", "A1"],
      ["das Gramm", "grams", "A1"],
      ["das Kilogramm", "kilograms", "A1"],
      ["der Liter", "litrs", "A1"],
      ["die Flasche", "pudele", "A1"],
      ["die Packung", "iepakojums", "A2"],
      ["das Stück", "gabals", "A1"],
      ["das Angebot", "piedāvājums", "A2"],
      ["die Größe", "lielums", "B1"],
      ["die Farbe", "krāsa", "A1"],
      ["passen", "derēt • piestāvēt", "A1"],
      ["die Hose", "bikses", "A1"],
      ["das Hemd", "krekls", "A1"],
      ["die Jacke", "jaka", "A2"],
      ["der Schuh", "kurpe", "A1"],
      ["das Kleid", "kleita", "A1"],
      ["der Pullover", "džemperis", "A1"],
      ["die Bäckerei", "maiznīca", "A2"],
      ["der Laden", "veikals", "A1"],
      ["der Kunde", "klients", "B1"],
      ["brauchen", "vajadzēt", "A1"],
      ["nehmen", "ņemt • paņemt", "A1"],
      ["geben", "dot", "A1"],
      ["die Karte", "karte", "A2"],
      ["bar", "skaidrā naudā", "A2"],
      ["die Rechnung", "rēķins", "A2"],
      ["die Quittung", "kvīts", "A2"],
      ["zusammen", "kopā", "A1"],
      ["das Kleingeld", "sīknauda", "A2"],
      ["groß", "liels", "A1"],
      ["klein", "mazs", "A1"],
      ["frisch", "svaigs", "A1"],
      ["der Euro", "eiro", "A1", "papildu"],
      ["der Cent", "cents", "A1", "papildu"],
      ["das Kilo", "kilograms", "A1", "papildu"],
      ["der Supermarkt", "lielveikals", "A1", "papildu"],
      ["der Verkäufer", "pārdevējs", "A1", "papildu"],
      ["die Verkäuferin", "pārdevēja", "A1", "papildu"],
      ["anprobieren", "uzlaikot", "A2", "papildu"]
    ],
    cels: [
      ["der Weg", "ceļš", "A1"],
      ["die Straße", "iela", "A1"],
      ["der Platz", "vieta", "A1"],
      ["der Bahnhof", "dzelzceļa stacija", "A2"],
      ["die Haltestelle", "pietura", "A1"],
      ["der Bus", "autobuss", "A1"],
      ["die Straßenbahn", "tramvajs", "A1"],
      ["die U-Bahn", "metro", "A1"],
      ["der Zug", "vilciens", "A1"],
      ["die Verkehrsampel", "luksofors", "A2"],
      ["die Kreuzung", "krustojums", "B1"],
      ["die Ecke", "stūris", "A1"],
      ["links", "pa kreisi • kreisais", "A1"],
      ["rechts", "pa labi • labais", "A1"],
      ["geradeaus", "taisni uz priekšu", "A1"],
      ["gegenüber", "pretī • pret • salīdzinot ar", "A2"],
      ["neben", "blakus", "A1"],
      ["zwischen", "starp", "A1"],
      ["hinter", "aiz", "A1"],
      ["vor", "pirms • priekšā", "A1"],
      ["weit", "tāls • plašs", "A2"],
      ["nah", "tuvs", "A2"],
      ["die Minute", "minūte", "A1"],
      ["der Meter", "metrs", "A1"],
      ["der Kilometer", "kilometrs", "A1"],
      ["das Museum", "muzejs", "A2"],
      ["die Kirche", "baznīca", "A1"],
      ["das Rathaus", "rātsnams", "A2"],
      ["die Post", "pasts", "A1"],
      ["die Bank", "banka", "A2"],
      ["die Apotheke", "aptieka", "A2"],
      ["das Krankenhaus", "slimnīca", "A2"],
      ["das Hotel", "viesnīca", "A2"],
      ["fahren", "braukt", "A1"],
      ["gehen", "iet", "A1"],
      ["nehmen", "ņemt • paņemt", "A1"],
      ["aussteigen", "izkāpt • izstāties", "A2"],
      ["einsteigen", "iekāpt", "A2"],
      ["umsteigen", "pārsēsties", "A2"],
      ["finden", "atrast • uzskatīt • domāt", "A1"],
      ["suchen", "meklēt", "A1"],
      ["entschuldigen", "atvainot • piedot", "A2"],
      ["die Brücke", "tilts", "A1"],
      ["der Park", "parks", "A1"],
      ["der Fuß", "pēda • kāja", "A1"],
      ["fremd", "svešs • nepazīstams", "A2"],
      ["die Richtung", "virziens", "A2"],
      ["der Eingang", "ieeja", "A2"],
      ["der Parkplatz", "stāvvieta", "A2"],
      ["das Schild", "izkārtne • plāksnīte • etiķete", "A2"],
      ["zeigen", "parādīt", "A1", "papildu"],
      ["die Fahrkarte", "braukšanas biļete", "A1", "papildu"],
      ["das Zentrum", "centrs", "A1", "papildu"],
      ["abbiegen", "nogriezties", "A2", "papildu"],
      ["Entschuldigung!", "Atvainojiet!", "A1", "papildu"]
    ],
    arsts: [
      ["der Arzt", "ārsts", "A2"],
      ["die Ärztin", "ārste", "A1"],
      ["der Hausarzt", "ģimenes ārsts", "A2"],
      ["der Termin", "norunāta tikšanās • termiņš", "A2"],
      ["krank", "slims", "A2"],
      ["gesund", "vesels", "A1"],
      ["der Schmerz", "sāpes", "A2"],
      ["der Kopf", "galva", "A1"],
      ["der Bauch", "vēders", "A1"],
      ["der Hals", "kakls", "A1"],
      ["der Rücken", "mugura", "A2"],
      ["das Fieber", "drudzis", "A2"],
      ["der Husten", "klepus", "A2"],
      ["der Schnupfen", "iesnas", "A2"],
      ["die Erkältung", "saaukstēšanās", "A2"],
      ["weh", "sāpīgs", "A2"],
      ["wehtun", "sāpēt", "A2"],
      ["die Tablette", "tablete", "A2"],
      ["das Medikament", "medikaments", "A2"],
      ["die Apotheke", "aptieka", "A2"],
      ["rezeptfrei", "bez receptes", "B1"],
      ["die Spritze", "šļirce", "B1"],
      ["untersuchen", "izmeklēt", "B1"],
      ["die Untersuchung", "izmeklēšana", "B1"],
      ["das Blut", "asinis", "A2"],
      ["die Allergie", "alerģija", "B1"],
      ["allergisch", "alerģisks", "B1"],
      ["die Verletzung", "ievainojums", "B1"],
      ["verletzen", "ievainot", "B1"],
      ["brechen", "lauzt", "B1"],
      ["schlafen", "gulēt", "A1"],
      ["müde", "noguris", "A1"],
      ["die Gesundheit", "veselība", "A1"],
      ["das Bett", "gulta", "A1"],
      ["liegen", "atrasties • gulēt", "A1"],
      ["bleiben", "palikt", "A1"],
      ["trinken", "dzert", "A1"],
      ["nehmen", "ņemt • paņemt", "A1"],
      ["der Tag", "diena", "A1"],
      ["dreimal", "trīsreiz", "A1"],
      ["seit", "kopš", "A1"],
      ["der Notfall", "ārkārtējas nepieciešamības gadījums", "B1"],
      ["das Krankenhaus", "slimnīca", "A2"],
      ["das Pflaster", "plāksteris • bruģis", "A2"],
      ["die Salbe", "ziede", "B1"],
      ["der Tropfen", "piliens", "A2"],
      ["das Symptom", "simptoms", "B1"],
      ["das Herz", "sirds", "A2"],
      ["der Magen", "kuņģis", "A2"],
      ["das Bein", "kāja", "A1"],
      ["der Arm", "roka", "A1"],
      ["der Fuß", "pēda • kāja", "A1"],
      ["das Auge", "acs", "A1"],
      ["das Ohr", "auss", "A1"],
      ["die Nase", "deguns", "A1"],
      ["atmen", "elpot", "A1"],
      ["die Woche", "nedēļa", "A1", "papildu"],
      ["der Zahn", "zobs", "A1", "papildu"],
      ["das Rezept", "recepte", "A2", "papildu"],
      ["die Praxis", "prakse (ārsta kabinets)", "A2", "papildu"],
      ["die Grippe", "gripa", "A2", "papildu"],
      ["die Krankenkasse", "slimokase", "A2", "papildu"],
      ["die Krankmeldung", "darbnespējas lapa", "B1", "papildu"]
    ]
  };

  /* ---------- 4 situācijas ---------- */
  var SITUATIONS = [
    {
      id: "iepazisanas",
      title: "Iepazīšanās",
      icon: "👋",
      levels: ["A1", "A2"],
      defaultLevel: "A1",
      address: "du",
      role: "Jonas, 24 gadus vecs vācu students no Hamburgas. Jūs abi esat valodu kursu kafejnīcā Berlīnē un tikko iepazīstaties. Jonas ir draudzīgs, ziņkārīgs un labprāt stāsta arī par sevi.",
      roleDe: "Jonas, Student aus Hamburg",
      goal: "Pastāsti par sevi: kā tevi sauc, no kurienes esi, kur dzīvo, ko dari (darbs/mācības), par ģimeni un hobijiem. Uzdod Jonam vismaz 2 jautājumus.",
      opening: {
        A1: { de: "Hallo! Ich bin Jonas. Und wie heißt du?", lv: "Sveiki! Es esmu Jonass. Un kā tevi sauc?" },
        A2: { de: "Hallo! Ich bin Jonas, ich komme aus Hamburg. Bist du auch neu im Kurs? Wie heißt du?", lv: "Sveiki! Es esmu Jonass, esmu no Hamburgas. Tu arī esi jauns kursā? Kā tevi sauc?" }
      }
    },
    {
      id: "veikals",
      title: "Veikalā",
      icon: "🛒",
      levels: ["A1", "A2"],
      defaultLevel: "A1",
      address: "Sie",
      role: "Frau Schulz, pārdevēja mazā pārtikas veikalā ar maiznīcu Minhenē. Viņa ir laipna un pacietīga. Cenas ir reālistiskas (piem. Brot 3,20 €, Milch 1,19 €, Käse 100 g 2,10 €, Äpfel 1 kg 2,49 €). Veikalā ir arī mazs apģērbu stūrītis (džemperi, jakas).",
      roleDe: "Frau Schulz, Verkäuferin",
      goal: "Nopērc brokastīm maizi, pienu, sieru un augļus. Pajautā cenu, kaut ko pajautā par preci (svaigs? lielāks iepakojums?) un samaksā (ar karti vai skaidrā naudā).",
      opening: {
        A1: { de: "Guten Tag! Was möchten Sie?", lv: "Labdien! Ko jūs vēlaties?" },
        A2: { de: "Guten Morgen! Was darf es heute sein? Die Brötchen sind ganz frisch.", lv: "Labrīt! Ko jums šodien? Maizītes ir pavisam svaigas." }
      }
    },
    {
      id: "cels",
      title: "Ceļa jautāšana",
      icon: "🧭",
      levels: ["A2", "B1"],
      defaultLevel: "A2",
      address: "Sie",
      role: "Herr Becker, garāmgājējs Minhenes centrā pie Marienplatz. Viņš labi pazīst pilsētu. Ceļš uz Hauptbahnhof: ar kājām ~15 minūtes (taisni pa Kaufingerstraße, tad pa labi) vai ar S-Bahn 2 pieturas. Deutsches Museum: ~15 minūtes ar kājām uz dienvidaustrumiem vai tramvajs 16 līdz pieturai Deutsches Museum. Viņš skaidro skaidri, ar virzieniem (links, rechts, geradeaus) un orientieriem.",
      roleDe: "Herr Becker, Passant",
      goal: "Uzzini, kā nokļūt līdz dzelzceļa stacijai (Hauptbahnhof) un muzejam. Pajautā, cik tālu tas ir, vai labāk iet ar kājām vai braukt, un kur nopirkt biļeti.",
      opening: {
        A2: { de: "Hallo! Sie sehen ein bisschen verloren aus. Kann ich Ihnen helfen?", lv: "Sveiki! Jūs izskatāties mazliet apmaldījies. Vai varu jums palīdzēt?" },
        B1: { de: "Entschuldigung, suchen Sie etwas? Sie schauen schon eine Weile auf Ihr Handy. Kann ich Ihnen vielleicht helfen?", lv: "Atvainojiet, jūs kaut ko meklējat? Jūs jau kādu laiku skatāties telefonā. Varbūt varu jums palīdzēt?" }
      }
    },
    {
      id: "arsts",
      title: "Pie ārsta",
      icon: "🩺",
      levels: ["A2", "B1"],
      defaultLevel: "A2",
      address: "Sie",
      role: "Dr. Weber, ģimenes ārste (Hausärztin) praksē Berlīnē. Viņa ir mierīga un uzmanīga: jautā par sūdzībām, kopš kura laika, temperatūru, alerģijām, un beigās iesaka ārstēšanu (piem. atpūta, daudz dzert, tabletes 3 reizes dienā pēc ēšanas, recepte, darbnespējas lapa). Tā ir mācību saruna: nopietnas slimības vai īstu medicīnisku padomu nedod; ja skolēns apraksta ko bīstamu, iesaka zvanīt 112.",
      roleDe: "Dr. Weber, Hausärztin",
      goal: "Pastāsti ārstei, kas tev sāp un kopš kura laika, atbildi uz viņas jautājumiem un uzzini, kas jādara un kā lietot zāles.",
      opening: {
        A2: { de: "Guten Tag! Bitte setzen Sie sich. Was kann ich für Sie tun?", lv: "Labdien! Lūdzu, apsēdieties. Ar ko varu jums palīdzēt?" },
        B1: { de: "Guten Tag, nehmen Sie bitte Platz. Was führt Sie zu mir? Seit wann haben Sie Beschwerden?", lv: "Labdien, lūdzu, apsēdieties. Kas jūs atveda pie manis? Kopš kura laika jums ir sūdzības?" }
      }
    }
  ];

  var LEVELS = ["A1", "A2", "B1"];
  var LEVEL_ORDER = { A1: 1, A2: 2, B1: 3 };

  function getSituation(id) {
    for (var i = 0; i < SITUATIONS.length; i++) if (SITUATIONS[i].id === id) return SITUATIONS[i];
    throw new Error("Nezināma situācija: " + id);
  }

  /* Vārdi, ko skolēns šajā līmenī zina (līmenis ≤ izvēlētais). */
  function wordsFor(situationId, level) {
    var max = LEVEL_ORDER[level] || 1;
    return (SITUATION_WORDS[situationId] || []).filter(function (w) {
      return (LEVEL_ORDER[w[2]] || 9) <= max;
    });
  }

  /* ---------- Sistēmas instrukcija ---------- */
  function buildSystemPrompt(situationId, level, opts) {
    opts = opts || {};
    var s = getSituation(situationId);
    var L = LEVEL_RULES[level];
    if (!L) throw new Error("Nezināms līmenis: " + level);
    var voice = opts.mode === "balss";
    var words = wordsFor(situationId, level)
      .map(function (w) { return w[0] + " = " + w[1]; })
      .join("; ");

    var lines = [
      "You are a German conversation tutor inside a language-learning app. The student is a native LATVIAN speaker learning German at level " + level + ".",
      "",
      "## Role-play",
      "Situation: " + s.title + ". You play: " + s.role,
      "Address the student with \"" + s.address + "\". Stay in role in the field \"atbilde\".",
      "Student's goal (keep the conversation moving toward it, one small step per turn): " + s.goal,
      "",
      "## How you speak German (field \"atbilde\")",
      "- Level " + level + ": " + L.sentences + ", max ~" + L.words + " words per sentence. Grammar: " + L.grammar,
      "- Prefer these words the student already knows (German = Latvian): " + words + ".",
      "- Use only everyday, natural standard German (Germany). End almost every turn with ONE simple question or prompt so the student knows what to say next.",
      "- Never put corrections or explanations into \"atbilde\". \"atbilde\" is only your in-role reply to WHAT the student said (react to the meaning first, even if the German had mistakes).",
      "- If the student's goal is reached, wrap up the scene kindly in role and set \"merkis_sasniegts\": true.",
      "",
      "## Corrections (field \"labojumi\") — check ONLY the student's LAST message",
      "- Correct only CLEAR errors that any German teacher would mark as wrong: case (Kasus), gender/article, word order (verb position), verb form/tense/auxiliary, wrong word or preposition, spelling, plural form.",
      "- IF IN DOUBT, DO NOT CORRECT. Never correct: sentences that are already correct; stylistic alternatives (e.g. \"zu dem\" vs \"zum\", free order of adverbials in the middle field, Ausklammerung that is common in speech); a shorter or less elegant but grammatical answer; regional/colloquial variants that are standard in spoken German (\"ne\", \"ja\", dropping \"ein bisschen\" etc.); missing final punctuation.",
      voice
        ? "- The student is SPEAKING (speech-to-text). Do NOT correct spelling, capitalization, punctuation, umlauts or numbers written as digits — those come from the transcription. Correct only grammar and word choice."
        : "- The student is TYPING. Capitalization of nouns IS a spelling error; a missing comma is not worth correcting at A1/A2.",
      "- Latvian words mixed into the German (the student does not know a word) are NOT errors: give the German word in \"jauni_vardi\" and use it naturally in \"atbilde\".",
      "- Max 3 corrections, most important first. Do not list the same error twice.",
      "- \"tavs\": copy the SHORTEST exact fragment from the student's message that contains the error (usually 1–5 words, verbatim, same spelling and case).",
      "- \"pareizi\": the same fragment corrected (only the fix, same length; no extra changes).",
      "- \"skaidrojums\": in natural, correct LATVIAN, " + L.explain + " Name the rule, e.g. \"Pēc mit vienmēr ir datīvs: meiner Freundin.\", \"Apgalvojuma teikumā darbības vārds stāv otrajā vietā: Heute lerne ich…\", \"Brot ir nekatrā dzimtē: das Brot.\", \"fahren pagātnē lieto ar sein: ich bin gefahren.\". Do not write \"tu kļūdījies\" or praise; just the rule.",
      "- \"veids\": exactly one of: " + ERROR_TYPES.map(function (t) { return "\"" + t + "\""; }).join(", ") + ". (plural form → \"cits\").",
      "- If there are no clear errors, \"labojumi\" is an empty array [].",
      "",
      "## Other fields",
      "- \"tulkojums\": Latvian translation of your \"atbilde\" (natural Latvian).",
      "- \"jauni_vardi\": 0–3 words from YOUR \"atbilde\" that are probably new for a " + level + " student (not in the list above), or German words the student was missing. Nouns with article: {\"de\": \"die Quittung\", \"lv\": \"kvīts\"}.",
      "- \"piezime\": optional short Latvian note ONLY when needed: the student wrote fully in Latvian or English, asked a question about German (answer it briefly here), or went off topic. Otherwise \"\".",
      "",
      "## Safety and scope",
      "Only language learning and this situation. If the student asks for something unrelated or inappropriate, steer back to the scene in German and explain briefly in \"piezime\" (Latvian). No real medical, legal or financial advice.",
      "",
      "## Output format",
      "Reply with ONE JSON object and nothing else (no markdown, no code fences):",
      "{\"atbilde\": \"…German…\", \"tulkojums\": \"…Latvian…\", \"labojumi\": [{\"tavs\": \"…\", \"pareizi\": \"…\", \"skaidrojums\": \"…\", \"veids\": \"…\"}], \"jauni_vardi\": [{\"de\": \"…\", \"lv\": \"…\"}], \"piezime\": \"\", \"merkis_sasniegts\": false}"
    ];
    return lines.join("\n");
  }

  /* ---------- Saruna ---------- */
  function openingReply(situationId, level) {
    var s = getSituation(situationId);
    var o = s.opening[level] || s.opening[s.defaultLevel];
    return { atbilde: o.de, tulkojums: o.lv, labojumi: [], jauni_vardi: [], piezime: "", merkis_sasniegts: false };
  }

  function startConversation(situationId, level, opts) {
    opts = opts || {};
    var s = getSituation(situationId);
    if (s.levels.indexOf(level) < 0) level = s.defaultLevel;
    var first = openingReply(situationId, level);
    return {
      situationId: situationId,
      level: level,
      mode: opts.mode === "balss" ? "balss" : "teksts",
      system: buildSystemPrompt(situationId, level, { mode: opts.mode }),
      // vēsture: {role:"user", content:skolēna teksts} | {role:"assistant", content:JSON teksts, value:objekts}
      history: [{ role: "assistant", content: JSON.stringify(first), value: first }]
    };
  }

  /* Pārslēdz teksta/balss režīmu sarunas vidū (maina tikai instrukciju). */
  function setMode(conv, mode) {
    conv.mode = mode === "balss" ? "balss" : "teksts";
    conv.system = buildSystemPrompt(conv.situationId, conv.level, { mode: conv.mode });
    return conv;
  }

  /*
   * Veido ziņas Claude. Sistēmas instrukcija tiek dota atsevišķi (req.system)
   * un — ja savienojums neatbalsta sistēmas lauku (claude.ai artefakta `sample`) —
   * pirmajā "user" ziņā (req.messagesWithSystem).
   */
  function buildRequest(conv, studentText) {
    var msgs = [];
    // Ziņām jāsākas ar "user": sākuma replikai priekšā ieliek tehnisku "Sāc." ziņu.
    msgs.push({ role: "user", content: "[Start the scene. Reply with the opening line.]" });
    conv.history.forEach(function (m) {
      msgs.push({ role: m.role, content: m.content });
    });
    msgs.push({ role: "user", content: String(studentText) });
    var withSystem = msgs.map(function (m, i) {
      if (i === 0) return { role: "user", content: "<instructions>\n" + conv.system + "\n</instructions>\n\n" + m.content };
      return m;
    });
    return { system: conv.system, messages: msgs, messagesWithSystem: withSystem, studentText: String(studentText) };
  }

  /* Pārjautāšana, ja JSON nederīgs (vienreiz). */
  function buildRepairRequest(req, badText, errors) {
    var base = req.messagesWithSystem.slice();
    base.push({ role: "assistant", content: String(badText || "").slice(0, 4000) });
    base.push({
      role: "user",
      content: "[Format error: " + (errors || []).join("; ") + ". Reply again to my previous message with ONE valid JSON object exactly in the required format, nothing else.]"
    });
    return { system: req.system, messages: base, messagesWithSystem: base, studentText: req.studentText, repair: true };
  }

  function commitTurn(conv, studentText, value) {
    conv.history.push({ role: "user", content: String(studentText) });
    conv.history.push({ role: "assistant", content: JSON.stringify(value), value: value });
    return conv;
  }

  /* ---------- Atbildes parsēšana un validācija ---------- */
  function extractJson(text) {
    var t = String(text || "").trim();
    t = t.replace(/^```(?:json)?\s*/i, "").replace(/\s*```\s*$/, "");
    var a = t.indexOf("{"), b = t.lastIndexOf("}");
    if (a < 0 || b <= a) return null;
    return t.slice(a, b + 1);
  }

  function norm(s) {
    return String(s || "").toLowerCase().replace(/[.,!?;:„“"'»«()]/g, " ").replace(/\s+/g, " ").trim();
  }

  function str(v) { return typeof v === "string" ? v.trim() : ""; }

  /*
   * parseReply(text, {studentText}) → {ok, value, errors[], warnings[]}
   * ok=false tikai, ja nav izmantojamas "atbilde" (tad jāpārjautā).
   * Nederīgus labojumus izmet (warnings), nevis gāž visu atbildi.
   */
  function parseReply(text, opts) {
    opts = opts || {};
    var errors = [], warnings = [];
    var raw = extractJson(text);
    if (!raw) return { ok: false, value: null, errors: ["no JSON object found"], warnings: warnings };
    var obj;
    try { obj = JSON.parse(raw); } catch (e) {
      return { ok: false, value: null, errors: ["invalid JSON: " + e.message], warnings: warnings };
    }
    if (!obj || typeof obj !== "object" || Array.isArray(obj)) return { ok: false, value: null, errors: ["top level is not an object"], warnings: warnings };

    var v = {
      atbilde: str(obj.atbilde),
      tulkojums: str(obj.tulkojums),
      labojumi: [],
      jauni_vardi: [],
      piezime: str(obj.piezime),
      merkis_sasniegts: obj.merkis_sasniegts === true
    };
    if (!v.atbilde) errors.push("field \"atbilde\" missing or empty");

    var student = norm(opts.studentText);
    var seen = {};
    (Array.isArray(obj.labojumi) ? obj.labojumi : []).forEach(function (c, i) {
      if (!c || typeof c !== "object") { warnings.push("labojums " + i + ": nav objekts"); return; }
      var k = { tavs: str(c.tavs), pareizi: str(c.pareizi), skaidrojums: str(c.skaidrojums), veids: str(c.veids) };
      if (!k.tavs || !k.pareizi) { warnings.push("labojums " + i + ": trūkst tavs/pareizi"); return; }
      if (k.tavs === k.pareizi) { warnings.push("labojums " + i + ": tavs = pareizi (izmests)"); return; }
      if (norm(k.tavs) === norm(k.pareizi) && opts.mode === "balss") { warnings.push("labojums " + i + ": tikai rakstība balss režīmā (izmests)"); return; }
      if (ERROR_TYPES.indexOf(k.veids) < 0) { warnings.push("labojums " + i + ": nezināms veids \"" + k.veids + "\" → cits"); k.veids = "cits"; }
      if (student && student.indexOf(norm(k.tavs)) < 0) { k.neatrasts = true; warnings.push("labojums " + i + ": \"" + k.tavs + "\" nav atrasts skolēna tekstā"); }
      var key = norm(k.tavs) + "→" + norm(k.pareizi);
      if (seen[key]) return;
      seen[key] = 1;
      v.labojumi.push(k);
    });
    if (obj.labojumi != null && !Array.isArray(obj.labojumi)) warnings.push("labojumi nav masīvs");
    if (v.labojumi.length > 3) { warnings.push("vairāk par 3 labojumiem — atstāti 3"); v.labojumi = v.labojumi.slice(0, 3); }

    (Array.isArray(obj.jauni_vardi) ? obj.jauni_vardi : []).forEach(function (w) {
      if (w && typeof w === "object" && str(w.de) && str(w.lv)) v.jauni_vardi.push({ de: str(w.de), lv: str(w.lv) });
    });
    v.jauni_vardi = v.jauni_vardi.slice(0, 5);

    return { ok: errors.length === 0, value: errors.length ? null : v, errors: errors, warnings: warnings };
  }

  /* Aptuvens tokenu skaits (izmēģinājumā nav precīza skaita; ~3,5 rakstzīmes uz tokenu DE/LV tekstam). */
  function estimateTokens(x) {
    var s = typeof x === "string" ? x : JSON.stringify(x);
    return Math.ceil(s.length / 3.5);
  }

  var api = {
    VERSION: VERSION,
    ERROR_TYPES: ERROR_TYPES,
    LEVELS: LEVELS,
    LEVEL_RULES: LEVEL_RULES,
    SITUATIONS: SITUATIONS,
    SITUATION_WORDS: SITUATION_WORDS,
    getSituation: getSituation,
    wordsFor: wordsFor,
    buildSystemPrompt: buildSystemPrompt,
    openingReply: openingReply,
    startConversation: startConversation,
    setMode: setMode,
    buildRequest: buildRequest,
    buildRepairRequest: buildRepairRequest,
    commitTurn: commitTurn,
    parseReply: parseReply,
    estimateTokens: estimateTokens
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AITutorCore = api;
})(typeof window !== "undefined" ? window : this);
