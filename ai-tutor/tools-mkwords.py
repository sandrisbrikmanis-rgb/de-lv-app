import json
W=json.load(open('words.json'))
idx={}
for lv,arr in W.items():
    for w in arr: idx.setdefault(w['de'],w)
S={
'iepazisanas':"heißen kommen aus Land Stadt Jahr alt Beruf arbeiten studieren Student Familie Bruder Schwester verheiratet ledig Kind Eltern Sprache sprechen lernen deutsch Freund Freundin schön bitte gut morgen Abend Adresse Straße Vorname Nachname lesen Musik hören Sport spielen kochen reisen gern Lehrer Arzt Mann Frau Wochenende danken Herkunft".split(),
'veikals':"kaufen kosten Preis billig teuer Geld bezahlen Kasse Tüte Brot Brötchen Milch Käse Butter Ei Apfel Banane Tomate Kartoffel Fleisch Fisch Wasser Saft Kaffee Tee Zucker Salz Gramm Kilogramm Liter Flasche Packung Stück Angebot Größe Farbe passen Hose Hemd Jacke Schuh Kleid Pullover Bäckerei Laden Kunde brauchen nehmen geben Karte bar Rechnung Quittung zusammen Kleingeld groß klein frisch".split(),
'cels':"Weg Straße Platz Bahnhof Haltestelle Bus Straßenbahn U-Bahn Zug Verkehrsampel Kreuzung Ecke links rechts geradeaus gegenüber neben zwischen hinter vor weit nah Minute Meter Kilometer Museum Kirche Rathaus Post Bank Apotheke Krankenhaus Hotel fahren gehen nehmen aussteigen einsteigen umsteigen finden suchen entschuldigen Brücke Park Fuß fremd Richtung Eingang Parkplatz Schild".split(),
'arsts':"Arzt Ärztin Hausarzt Termin krank gesund Schmerz Kopf Bauch Hals Rücken Fieber Husten Schnupfen Erkältung weh wehtun Tablette Medikament Apotheke rezeptfrei Spritze untersuchen Untersuchung Blut Allergie allergisch Verletzung verletzen brechen schlafen müde Gesundheit Bett liegen bleiben trinken nehmen Tag dreimal seit Notfall Krankenhaus Pflaster Salbe Tropfen Symptom Herz Magen Bein Arm Fuß Auge Ohr Nase atmen".split(),
}
X={  # pamatvārdi, kuru nav A1–B1 kartītēs (atzīmēti kā papildu)
'iepazisanas':[["wohnen","dzīvot","A1"],["der Name","vārds","A1"],["Lettland","Latvija","A1"],["das Hobby","hobijs","A1"],["Hallo!","Sveiki!","A1"],["Tschüss!","Atā!","A1"],["danke","paldies","A1"]],
'veikals':[["der Euro","eiro","A1"],["der Cent","cents","A1"],["das Kilo","kilograms","A1"],["der Supermarkt","lielveikals","A1"],["der Verkäufer","pārdevējs","A1"],["die Verkäuferin","pārdevēja","A1"],["anprobieren","uzlaikot","A2"]],
'cels':[["zeigen","parādīt","A1"],["die Fahrkarte","braukšanas biļete","A1"],["das Zentrum","centrs","A1"],["abbiegen","nogriezties","A2"],["Entschuldigung!","Atvainojiet!","A1"]],
'arsts':[["die Woche","nedēļa","A1"],["der Zahn","zobs","A1"],["das Rezept","recepte","A2"],["die Praxis","prakse (ārsta kabinets)","A2"],["die Grippe","gripa","A2"],["die Krankenkasse","slimokase","A2"],["die Krankmeldung","darbnespējas lapa","B1"]],
}
out={}
for k,ws in S.items():
    seen=set();lst=[]
    for d in ws:
        w=idx.get(d)
        if not w: print('MISS',k,d); continue
        de=(w['art']+' '+w['de']) if w['art'] else w['de']
        if de in seen: continue
        seen.add(de); lst.append([de,w['lv'],w['level']])
    for x in X[k]: lst.append(x+["papildu"])
    out[k]=lst
    print(k,len(lst))
json.dump(out,open('sitwords.json','w'),ensure_ascii=False)
