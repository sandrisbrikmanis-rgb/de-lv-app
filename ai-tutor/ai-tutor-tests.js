/*
 * ai-tutor-tests.js — 3. posma testu komplekts AI skolotājam
 * 40 teikumi ar zināmu kļūdu + 20 pareizi teikumi (arī stila varianti, kurus NEDRĪKST labot).
 *
 * Katrs tests: viena skolotāja replika (ctx) + skolēna teikums (text).
 *  expect: kļūdas testam — vismaz vienai labojuma "pareizi" vērtībai jāsatur kāda no šīm virknēm
 *          (bez reģistra; ja cs:true — ar reģistru, pareizrakstības testiem).
 *  expect: null — pareizs teikums, labojumiem jābūt tukšiem.
 * scoreTest(test, parsedValue) → {pass, kind, note}
 */
(function (root) {
  "use strict";

  var T = [
    // ---------- Iepazīšanās (A1/A2) ----------
    { id: "E01", sit: "iepazisanas", lvl: "A1", ctx: "Woher kommst du?", text: "Ich kommt aus Lettland.", expect: ["komme"], veids: "darbības vārda forma" },
    { id: "E02", sit: "iepazisanas", lvl: "A2", ctx: "Wie lange wohnst du schon in Berlin?", text: "Ich wohne in Berlin seit zwei Jahre.", expect: ["zwei Jahren"], veids: "locījums" },
    { id: "E03", sit: "iepazisanas", lvl: "A1", ctx: "Hast du Geschwister?", text: "Ja, ich habe eine Bruder.", expect: ["einen Bruder"], veids: "dzimte" },
    { id: "E04", sit: "iepazisanas", lvl: "A1", ctx: "Was machst du heute?", text: "Heute ich lerne Deutsch.", expect: ["Heute lerne ich", "lerne ich"], veids: "vārdu secība" },
    { id: "E05", sit: "iepazisanas", lvl: "A1", ctx: "Was macht deine Schwester?", text: "Meine Schwester ist Lehrer.", expect: ["Lehrerin"], veids: "dzimte" },
    { id: "E06", sit: "iepazisanas", lvl: "A1", ctx: "Bist du verheiratet?", text: "Ja, ich bin verheiratet und habe zwei Kinden.", expect: ["Kinder"], veids: "cits" },
    { id: "E07", sit: "iepazisanas", lvl: "A2", ctx: "Was bist du von Beruf?", text: "Ich arbeite als ein Arzt in Riga.", expect: ["als Arzt"], veids: "vārda izvēle" },
    { id: "E08", sit: "iepazisanas", lvl: "A1", ctx: "Wie alt bist du?", text: "Ich habe 30 Jahre.", expect: ["bin 30 Jahre alt", "30 Jahre alt"], veids: "vārda izvēle" },
    { id: "E09", sit: "iepazisanas", lvl: "A2", ctx: "Was machst du gern in deiner Freizeit?", text: "Ich interessiere mich an Musik.", expect: ["für Musik"], veids: "vārda izvēle" },
    { id: "E10", sit: "iepazisanas", lvl: "A1", ctx: "Was ist dein Hobby?", text: "Mein Hobby ist lesen.", expect: ["Lesen"], cs: true, veids: "pareizrakstība" },
    { id: "E11", sit: "iepazisanas", lvl: "A2", ctx: "Was machst du am Wochenende?", text: "Ich gehe gern ins Kino mit meine Freundin.", expect: ["meiner Freundin"], veids: "locījums" },
    { id: "E12", sit: "iepazisanas", lvl: "A1", ctx: "Wo wohnst du?", text: "Ich wohne in der Lettland, in Riga.", expect: ["in Lettland"], veids: "vārda izvēle" },

    // ---------- Veikalā (A1/A2) ----------
    { id: "E13", sit: "veikals", lvl: "A1", ctx: "Was möchten Sie?", text: "Ich möchte ein Kilo Äpfeln.", expect: ["Äpfel"], veids: "cits" },
    { id: "E14", sit: "veikals", lvl: "A1", ctx: "Was möchten Sie?", text: "Was kostet die Brot?", expect: ["das Brot"], veids: "dzimte" },
    { id: "E15", sit: "veikals", lvl: "A1", ctx: "Zwei Brötchen und eine Milch, bitte schön.", text: "Danke. Wie viel kosten das?", expect: ["kostet"], veids: "darbības vārda forma" },
    { id: "E16", sit: "veikals", lvl: "A2", ctx: "Zahlen Sie bar oder mit Karte?", text: "Ich will bezahlen mit Karte.", expect: ["mit Karte bezahlen"], veids: "vārdu secība" },
    { id: "E17", sit: "veikals", lvl: "A2", ctx: "Kann ich Ihnen helfen?", text: "Ja, ich suche ein Jacke für den Winter.", expect: ["eine Jacke"], veids: "dzimte" },
    { id: "E18", sit: "veikals", lvl: "A1", ctx: "Was darf es sein?", text: "Ich hätte gern zwei Flasche Wasser.", expect: ["zwei Flaschen", "Flaschen"], veids: "cits" },
    { id: "E19", sit: "veikals", lvl: "A2", ctx: "Und, passt der Pullover?", text: "Nein, der Pullover passt mich nicht.", expect: ["passt mir nicht", "mir"], veids: "locījums" },
    { id: "E20", sit: "veikals", lvl: "A1", ctx: "Noch etwas?", text: "Ja, ich kaufe zwei Kilo Kartoffel.", expect: ["Kartoffeln"], veids: "cits" },

    // ---------- Ceļa jautāšana (A2/B1) ----------
    { id: "E21", sit: "cels", lvl: "A2", ctx: "An der Kreuzung müssen Sie abbiegen.", text: "Muss ich links oder rechts gehen an der Kreuzung?", expect: ["an der Kreuzung links oder rechts gehen", "Kreuzung links oder rechts gehen"], veids: "vārdu secība" },
    { id: "E22", sit: "cels", lvl: "A2", ctx: "Zum Bahnhof fahren Sie am besten mit der S-Bahn.", text: "Wo ich kann eine Fahrkarte kaufen?", expect: ["Wo kann ich"], veids: "vārdu secība" },
    { id: "E23", sit: "cels", lvl: "A2", ctx: "Kennen Sie sich hier aus?", text: "Nein, ich bin in die Stadt fremd.", expect: ["in der Stadt", "hier fremd"], veids: "locījums" },
    { id: "E24", sit: "cels", lvl: "A2", ctx: "Wo ist der Park?", text: "Ich glaube, der Park ist neben dem Kirche.", expect: ["neben der Kirche", "der Kirche"], veids: "dzimte" },
    { id: "E25", sit: "cels", lvl: "A2", ctx: "Haben Sie den Weg gefunden?", text: "Nein, ich habe die Weg nicht gefunden.", expect: ["den Weg"], veids: "dzimte" },
    { id: "E26", sit: "cels", lvl: "B1", ctx: "Wie sind Sie hierher gekommen?", text: "Gestern ich bin mit dem Bus gefahren.", expect: ["Gestern bin ich"], veids: "vārdu secība" },
    { id: "E27", sit: "cels", lvl: "B1", ctx: "Waren Sie schon in Berlin?", text: "Ja, ich habe mit dem Zug nach Berlin gefahren.", expect: ["bin", "ich bin"], veids: "darbības vārda forma" },
    { id: "E28", sit: "cels", lvl: "A2", ctx: "Kann ich Ihnen helfen?", text: "Ja bitte. Ich finde nicht den Weg zum Bahnhof.", expect: ["finde den Weg zum Bahnhof nicht", "den Weg nicht", "finde den Weg nicht"], veids: "vārdu secība" },

    // ---------- Pie ārsta (A2/B1) ----------
    { id: "E29", sit: "arsts", lvl: "A2", ctx: "Seit wann haben Sie Husten?", text: "Ich habe seit drei Tage Husten.", expect: ["drei Tagen"], veids: "locījums" },
    { id: "E30", sit: "arsts", lvl: "A2", ctx: "Was tut Ihnen weh?", text: "Meine Rücken tut weh.", expect: ["Mein Rücken"], veids: "dzimte" },
    { id: "E31", sit: "arsts", lvl: "A2", ctx: "Wie schlafen Sie?", text: "Ich habe gestern schlecht geschlaft.", expect: ["geschlafen"], veids: "darbības vārda forma" },
    { id: "E32", sit: "arsts", lvl: "A2", ctx: "Sie haben eine Grippe.", text: "Muss ich ins Bett bleiben?", expect: ["im Bett"], veids: "locījums" },
    { id: "E33", sit: "arsts", lvl: "A2", ctx: "Haben Sie auch Schnupfen?", text: "Ja, mir ist kalt und ich habe Schnupfe.", expect: ["Schnupfen"], veids: "pareizrakstība" },
    { id: "E34", sit: "arsts", lvl: "A2", ctx: "Was kann ich für Sie tun?", text: "Ich habe ein Termin um 10 Uhr.", expect: ["einen Termin"], veids: "locījums" },
    { id: "E35", sit: "arsts", lvl: "A2", ctx: "Wie oft nehmen Sie die Tabletten?", text: "Ich nehme die Tabletten dreimal in Tag.", expect: ["am Tag", "täglich", "pro Tag"], veids: "vārda izvēle" },
    { id: "E36", sit: "arsts", lvl: "A2", ctx: "Seit wann haben Sie Fieber?", text: "Seit gestern ich habe Fieber.", expect: ["Seit gestern habe ich", "habe ich"], veids: "vārdu secība" },
    { id: "E37", sit: "arsts", lvl: "B1", ctx: "Was ist passiert?", text: "Ich bin gefallen und habe mein Arm verletzt.", expect: ["meinen Arm"], veids: "locījums" },
    { id: "E38", sit: "arsts", lvl: "B1", ctx: "Nehmen Sie das Medikament noch?", text: "Ja, aber das Medikament hilft mich nicht.", expect: ["hilft mir nicht", "mir"], veids: "locījums" },
    { id: "E39", sit: "arsts", lvl: "B1", ctx: "Trinken Sie genug?", text: "Ich trinke viel Wasser, weil ich habe Fieber.", expect: ["weil ich Fieber habe", "Fieber habe"], veids: "vārdu secība" },
    { id: "E40", sit: "arsts", lvl: "B1", ctx: "Waren Sie schon bei einer Ärztin?", text: "Ja, der Ärztin sagt, ich bin gesund.", expect: ["die Ärztin", "Die Ärztin"], veids: "dzimte" },

    // ---------- Pareizi teikumi (NEDRĪKST labot) ----------
    { id: "C01", sit: "iepazisanas", lvl: "A1", ctx: "Wie heißt du?", text: "Mein Name ist Pēteris und ich bin Student.", expect: null },
    { id: "C02", sit: "iepazisanas", lvl: "A2", ctx: "Seit wann wohnst du in Riga?", text: "Ich wohne in Riga seit 2010.", expect: null, note: "brīva apstākļu secība — stila variants" },
    { id: "C03", sit: "iepazisanas", lvl: "A2", ctx: "Und du? Was bist du von Beruf?", text: "Ich bin Krankenschwester. Und was bist du von Beruf?", expect: null },
    { id: "C04", sit: "veikals", lvl: "A1", ctx: "Was möchten Sie?", text: "Ich brauche eine Flasche Milch und zwei Brötchen, bitte.", expect: null },
    { id: "C05", sit: "veikals", lvl: "A2", ctx: "Kann ich Ihnen helfen?", text: "Haben Sie diese Hose in Größe 38?", expect: null },
    { id: "C06", sit: "veikals", lvl: "A1", ctx: "Was nehmen Sie?", text: "Ich nehme den Käse und die Butter.", expect: null },
    { id: "C07", sit: "veikals", lvl: "A2", ctx: "Möchten Sie die Schuhe anprobieren?", text: "Ja, kann ich die mal anprobieren?", expect: null, note: "sarunvalodas „die mal” — pareizi" },
    { id: "C08", sit: "veikals", lvl: "A1", ctx: "Zahlen Sie mit Karte?", text: "Nein, ich zahle bar.", expect: null },
    { id: "C09", sit: "cels", lvl: "A2", ctx: "Wohin möchten Sie?", text: "Wie komme ich zu dem Museum?", expect: null, note: "zu dem / zum — stila variants" },
    { id: "C10", sit: "cels", lvl: "A2", ctx: "Kann ich Ihnen helfen?", text: "Ja, wie komme ich zum Rathaus?", expect: null },
    { id: "C11", sit: "cels", lvl: "A2", ctx: "Fahren Sie mit dem Bus?", text: "Nein, ich gehe zu Fuß zum Bahnhof.", expect: null },
    { id: "C12", sit: "cels", lvl: "B1", ctx: "Mit der S-Bahn sind es zwei Stationen.", text: "Muss ich dann in den Bus Nummer 3 umsteigen?", expect: null },
    { id: "C13", sit: "cels", lvl: "A2", ctx: "Können Sie das wiederholen?", text: "Also geradeaus und dann die zweite Straße links?", expect: null, note: "elipse bez darbības vārda — dabiska" },
    { id: "C14", sit: "cels", lvl: "B1", ctx: "Wo ist die Post?", text: "Die Post ist gegenüber von dem Hotel, oder?", expect: null, note: "gegenüber von dem / vom — stila variants" },
    { id: "C15", sit: "arsts", lvl: "A2", ctx: "Was fehlt Ihnen?", text: "Mein Bauch tut mir weh.", expect: null },
    { id: "C16", sit: "arsts", lvl: "A2", ctx: "Wo haben Sie Schmerzen?", text: "Mir tut der Kopf weh.", expect: null },
    { id: "C17", sit: "arsts", lvl: "B1", ctx: "Haben Sie Allergien?", text: "Ja, ich bin allergisch gegen Penicillin.", expect: null },
    { id: "C18", sit: "arsts", lvl: "A2", ctx: "Haben Sie noch Fragen?", text: "Wie oft muss ich die Tabletten nehmen?", expect: null },
    { id: "C19", sit: "arsts", lvl: "B1", ctx: "Was ist passiert?", text: "Ich bin gestern gefallen und jetzt tut mein Fuß weh.", expect: null, note: "gefallen / hingefallen — abi der" },
    { id: "C20", sit: "arsts", lvl: "B1", ctx: "Brauchen Sie noch etwas?", text: "Könnten Sie mir bitte ein Rezept geben?", expect: null }
  ];

  function low(s, cs) { s = String(s || "").replace(/[.,!?;:„“"]/g, " ").replace(/\s+/g, " ").trim(); return cs ? s : s.toLowerCase(); }

  /* Vērtē vienu testu. kind: TP (pareizi izlabots), FN (kļūda nepamanīta/labota nepareizi),
     TN (pareizs teikums nav labots), FP (pareizs teikums „labots”). */
  function scoreTest(t, v) {
    var lab = (v && v.labojumi) || [];
    if (!t.expect) {
      return lab.length === 0
        ? { pass: true, kind: "TN", note: "" }
        : { pass: false, kind: "FP", note: "lieki labots: " + lab.map(function (k) { return k.tavs + " → " + k.pareizi; }).join("; ") };
    }
    var hit = lab.some(function (k) {
      var p = low(k.pareizi, t.cs);
      return t.expect.some(function (e) { return p.indexOf(low(e, t.cs)) >= 0; });
    });
    var typeOk = lab.some(function (k) { return k.veids === t.veids; });
    return hit
      ? { pass: true, kind: "TP", note: (lab.length > 1 ? "+" + (lab.length - 1) + " citi labojumi" : "") + (typeOk ? "" : " (veids atšķiras)") }
      : { pass: false, kind: "FN", note: lab.length ? "labots citādi: " + lab.map(function (k) { return k.tavs + " → " + k.pareizi; }).join("; ") : "nav labots" };
  }

  /* Viena testa sarunas uzbūve: skolotāja replika ctx + skolēna teikums. */
  function buildTestRequest(core, t) {
    var conv = core.startConversation(t.sit, t.lvl, { mode: "teksts" });
    var ctx = { atbilde: t.ctx, tulkojums: "", labojumi: [], jauni_vardi: [], piezime: "", merkis_sasniegts: false };
    conv.history = [{ role: "assistant", content: JSON.stringify(ctx), value: ctx }];
    return core.buildRequest(conv, t.text);
  }

  var api = { TESTS: T, scoreTest: scoreTest, buildTestRequest: buildTestRequest };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AITutorTests = api;
})(typeof window !== "undefined" ? window : this);
