"""Ausführliche Texte. Jeder Punkt ist in README oder docs des jeweiligen App-Repos belegt (Stand 28.12.2026)."""
SOON = '<span class="soon">In Arbeit</span>'

# Fuel & Load: Aufbau der App, dann Bereich für Bereich
FUEL_TABS = [
 ('Heute', 'Wie fit bin ich, und was steht an?', 'Readiness, Schlaf und Last als Ringe, dazu Training, Essen und die laufende Woche.'),
 ('Training', 'Was habe ich gemacht, was kommt?', 'Kalender, Aktivitäten, Summen, Ausrüstung und deine Workout-Bibliothek.'),
 ('Fitness', 'Wohin entwickle ich mich?', 'Fitness, Ermüdung und Form, mit einem Ausblick aus deinem Plan.'),
 ('Erholung', 'Verkrafte ich das Training?', 'HRV, Ruhepuls, Schlaf und mehr, verglichen mit deinem eigenen Normalbereich.'),
 ('Ernährung', 'Wie viel darf oder muss ich essen?', 'Mahlzeiten, Wasser und Ziele, die mit dem Training mitgehen können.'),
]
FUEL_GOAL = [('Dein Grundziel', 2200, 0, ''), ('Training heute', 540, 2200, '+'), ('Phase Fett verlieren', 300, 2440, '−')]
FUEL_TOP = [
  ('Eigene Ziele', 'Du legst Kalorien, Eiweiß, Kohlenhydrate, Fett und Wasser selbst fest. Die App zeigt, ob die Gramm zu den Kalorien passen, und gleicht sie auf Wunsch an.'),
  ('Kalorien rechnen sich mit', 'Hast du trainiert, steigt dein Tagesziel um die verbrauchten Kalorien, vor allem als Kohlenhydrate. Du musst nichts nachtragen.'),
  ('Garmin Connect', 'Mit deinem eigenen Schlüssel holt die App Werte und Aktivitäten von Garmin, die sonst fehlen würden.'),
  ('KI-Coach', 'Er wertet Training und Erholung aus, schaut auf die nächste Woche und baut Workouts aus deiner Beschreibung. Du brauchst dafür einen eigenen API-Schlüssel.'),
  ('Readiness mit jeder Uhr', 'Eine Zahl von 0 bis 100 sagt dir, wie erholt du bist. Liefert deine Uhr keine, rechnet die App sie aus.'),
  ('Essen per Foto', 'Fotografier deine Mahlzeit, und deine eigene KI schätzt Kalorien und Nährstoffe. Du prüfst die Werte, bevor sie zählen.'),
  ('Apple Health in beide Richtungen', 'Workouts, Schlaf, Gewicht und mehr fließen dorthin, wo du sie haben willst. Jeder Wert ist einzeln schaltbar.'),
  ('Training auf der Apple Watch', 'Strukturierte Workouts der nächsten sieben Tage stehen in der Trainings-App deiner Watch bereit.'),
  ('Widgets', 'Ringe, nächstes Workout und Kalorien auf dem Home-Bildschirm und dem Sperrbildschirm.'),
]
FUEL = [
 ('Heute', 'Der Startbildschirm fasst den Tag zusammen.', [
  ('Drei Ringe', 'Readiness, Schlaf und Last stehen mit ihren Zahlen ganz oben. Der Ring für die Last ist voll, wenn der Plan des Tages geschafft ist.'),
  ('Alles führt weiter', 'Tippst du auf einen Wert, öffnet sich seine Karte im passenden Tab. Tippst du auf ein Workout, öffnet sich das Workout.'),
  ('Die Woche', 'Belastung und Stunden gegen den Plan, dazu ein Balken für jeden Tag.'),
  ('Wasser', 'Ein Glas ist mit einem Tipp eingetragen.')]),
 ('Ziele und Kalorien', 'Du gibst die Grundlage vor, die App rechnet den Tag aus.', [
  ('Dein eigenes Ziel', 'Du trägst ein, was du an einem Tag ohne Training essen willst: Kalorien, Eiweiß, Kohlenhydrate, Fett und Wasser. Einen Vorschlag aus deinen Energiedaten übernimmst du mit einem Tipp.'),
  ('Training wird mitgerechnet', 'Auf Wunsch kommen die Kalorien der erledigten Aktivitäten dazu, ohne die Ruheenergie dieser Zeit. Grundlage ist deine Leistung in Watt, sonst Sportart, Dauer und Gewicht.'),
  ('Vor allem Kohlenhydrate', 'An Trainingstagen steigen hauptsächlich die Kohlenhydrate und die Wassermenge.'),
  ('Phasen', 'Fett verlieren, halten oder Muskeln aufbauen: Je nach Phase zieht die App täglich etwas ab oder legt etwas drauf.'),
  ('Vorschau', 'Schon morgens siehst du, auf wie viele Kalorien das Ziel steigt, wenn du den Plan von heute schaffst.'),
  ('Passt es zusammen?', 'Ergeben deine Gramm mehr als zehn Prozent mehr oder weniger als dein Kalorienziel, passt „Anpassen“ Kohlenhydrate und Fett an.'),
  ('Überall gleich', 'Ernährung, „Heute“ und Widgets rechnen mit demselben Ziel.')]),
 ('Mahlzeiten und Wasser', 'Eintragen soll schnell gehen.', [
  ('Drei Wege', 'Werte von Hand eintragen, eine frühere Mahlzeit wiederholen oder sie aus Foto oder Text schätzen lassen. Das Schätzen braucht deinen eigenen API-Schlüssel.'),
  ('Nachträglich ändern', 'Jede Mahlzeit und jedes Glas lässt sich bearbeiten, verschieben oder entfernen, auch an vergangenen Tagen.'),
  ('Anderswo eingetragen', 'Was ein anderes Programm bei Intervals.icu ergänzt hat, steht mit in der Liste und lässt sich dort korrigieren.'),
  ('Verlauf', 'Sieben Tage, ein, drei oder sechs Monate oder ein eigener Zeitraum, mit Durchschnitt und Tagen im Ziel.')]),
 ('Training planen', 'Von der Bibliothek bis zur Uhr.', [
  ('Kalender', 'Woche und Monat mit geplanten und erledigten Einheiten.'),
  ('Workout-Bibliothek', 'Deine Vorlagen aus Intervals.icu planst du direkt in die Woche oder den Monat ein.'),
  ('Eigene Workouts', 'Mit dem Editor legst du geplante Workouts an und änderst sie.'),
  ('Verschieben und kopieren', 'Halt ein Workout gedrückt und zieh es auf einen anderen Tag. Oder kopier es dorthin.'),
  ('Auf die Watch', 'Strukturierte Workouts der nächsten sieben Tage kommen in die Trainings-App der Apple Watch.')]),
 ('Training auswerten', 'Alles zu dem, was du geschafft hast.', [
  ('Plan trifft Aufzeichnung', 'Eine aufgezeichnete Aktivität wird mit dem geplanten Workout verbunden, statt doppelt zu zählen. Das geht von selbst, durch Ziehen oder auf der Seite der Aktivität.'),
  ('Aktivität im Detail', 'Belastung, Intensität, Leistung, Puls und Tempo, dazu Runden, Verläufe und die Karte.'),
  ('Anstrengung und Gefühl', 'Nach dem Training fragt die App einmal, wie hart es war und wie du dich gefühlt hast. Die Frage lässt sich abschalten.'),
  ('Summen', 'Zeit, Strecke und Belastung je Sportart, dazu die Zeit in deinen Zonen.'),
  ('Dateien', 'Aufzeichnungen als FIT, GPX oder TCX importieren. Aktivitäten als PDF, FIT oder GPX teilen, geplante Workouts als FIT.')]),
 ('Ausrüstung', 'Räder, Schuhe und Teile im Blick.', [
  ('Wartung', 'Die App erinnert dich zum Beispiel daran, die Kette zu messen oder zu wachsen. Erinnerungen legst du selbst an und änderst sie jederzeit.'),
  ('Standard je Sportart', 'Das passende Rad oder Paar Schuhe wird neuen Aktivitäten zugeordnet. Bei jeder Aktivität siehst du, was du benutzt hast.'),
  ('Ausmustern', 'Was du nicht mehr benutzt, nimmst du aus dem Bestand.')]),
 ('Fitness und Form', 'Was dein Training langfristig bewirkt.', [
  ('Fitness, Ermüdung, Form', 'Der Schnitt deiner Belastung über 42 und über 7 Tage und der Unterschied daraus. Du kennst sie vielleicht als CTL, ATL und TSB.'),
  ('Vorschau aus dem Plan', 'Eine gestrichelte Linie zeigt, wie sich die Werte entwickeln, wenn du alles wie geplant machst.'),
  ('Ausblick bis zu deinem Datum', 'Du wählst ein Ende, zum Beispiel den Tag deines Rennens. Die App sagt, ob der Plan deine Fitness hebt, hält oder senkt und wie viel Belastung zum Halten nötig ist.'),
  ('Belastung steuern', 'Das Verhältnis von Ermüdung zu Fitness und die Eintönigkeit der letzten sieben Tage zeigen, ob du zu schnell steigerst oder Ruhetage fehlen.'),
  ('Geschätzte FTP', 'Die Leistung, die du etwa eine Stunde halten kannst, geschätzt aus deinen Fahrten.'),
  ('Bestwerte', 'Deine beste Leistung je Dauer, die letzten 42 Tage gegen das letzte Jahr.'),
  ('Fitness-Alter', 'Eine Schätzung aus Ruhepuls, Schlaf, Bewegung, Krafttraining, Bauchumfang und VO2max. Sie ist keine Messung und kein medizinischer Rat.')]),
 ('Erholung', 'Einzelne Werte sagen wenig. Darum vergleicht die App dich mit dir selbst.', [
  ('Readiness', 'Fehlt ein Wert von deinem Gerät, rechnet die App: HRV und Schlaf zählen je 35 Prozent, der Ruhepuls 20 und die Form vom Vortag 10. Sie zeigt, was eingeflossen ist.'),
  ('Dein Normalbereich', 'Er entsteht aus deinen letzten 28 Tagen. Du siehst sofort, ob ein Tag günstig oder ungünstig liegt.'),
  ('HRV-Trend', 'Der Schnitt über sieben Tage vor deinem Normalbereich, denn eine einzelne Nacht sagt wenig.'),
  ('Schlaf', 'Dauer und Schlafscore. Fehlt der Score, berechnet ihn die App aus Dauer, Tief- und REM-Schlaf und Wachzeit.'),
  ('Weitere Werte', 'Ruhepuls, Gewicht, Schritte, VO2max und deine eigenen Felder aus Intervals.icu.'),
  ('Favoriten', 'Mit einem Stern rückt ein Wert ganz nach oben. Ein Tipp auf die Kachel öffnet das Diagramm.')]),
 ('Garmin Connect', 'Füllt Lücken, die Intervals.icu lässt.', [
  ('So verbindest du es', 'Du erstellst in Garmin Connect einen persönlichen API-Schlüssel und trägst ihn auf jedem Gerät ein. Garmin erlaubt ihn nur für deine eigenen Daten.'),
  ('Tageswerte', 'HRV, Ruhepuls, Schlaf, Gewicht, Schritte und VO2max, wenn sie bei Intervals.icu fehlen. VO2max steht getrennt für Laufen und Radfahren.'),
  ('Aktivitäten', 'Was ganz oder teilweise fehlt, wird mit den Werten von Garmin ergänzt. Jede Aktivität zählt nur einmal.'),
  ('Nur lesen', 'Die App schreibt nichts zu Garmin. Schlüssel und Werte bleiben auf dem Gerät. Bevor der Schlüssel abläuft, erinnert sie dich.')]),
 ('Apple Health', 'Du bestimmst, welcher Wert in welche Richtung fließt.', [
  ('Einzeln einstellbar', 'Für jede Richtung, jede Sportart und jeden Wert. Workouts von der Watch kommen auf Wunsch mit ihrer Strecke an.'),
  ('Nichts doppelt', 'Nur eines deiner Geräte gleicht ab, normalerweise das iPhone.'),
  ('Ist alles angekommen?', 'Eine eigene Seite zeigt für einen Tag, was bei Intervals.icu noch fehlt.'),
  ('90 Tage nachholen', 'Ältere Tageswerte überträgst du auf Wunsch rückwirkend.')]),
 ('KI-Coach', 'Freiwillig und nur mit deinem eigenen API-Schlüssel. Ohne Schlüssel siehst du davon nichts.', [
  ('Analyse', 'Eine Einschätzung zu Training und Erholung der letzten vier Wochen.'),
  ('Wochenausblick', 'Was der Plan der nächsten sieben Tage für dich bedeutet.'),
  ('Workout aus Text', 'Du beschreibst die Einheit in eigenen Worten. Gespeichert wird sie erst, wenn du zustimmst.'),
  ('Du wählst den Anbieter', 'Claude, ChatGPT, Gemini oder ein anderer kompatibler Dienst. Er rechnet direkt mit dir ab, und Daten gehen erst raus, wenn du tippst.')]),
 ('Widgets und Siri', 'Die wichtigsten Zahlen, ohne die App zu öffnen.', [
  ('Mittel, groß, extragroß', 'Die drei Ringe, das nächste Workout und deine Kalorien. Die großen zeigen auch HRV, Ruhepuls, Schlaf, Fitness, Form und die übrige Ernährung.'),
  ('Sperrbildschirm und Verlauf', 'Dazu gibt es Widgets für den Sperrbildschirm und eines für den Verlauf eines Werts, den du auswählst.'),
  ('Siri und Kurzbefehle', 'Frag nach deiner Erholung oder dem nächsten Workout, trag Wasser ein oder einen Tageswert wie Gewicht, Muskelkater oder Stimmung.')]),
 ('Aussehen und Anpassung', 'Die App richtet sich nach dir.', [
  ('Tabs und Karten', 'Reihenfolge der Tabs ändern, Tabs ausblenden und in jedem Tab nur die Karten zeigen, die du brauchst.'),
  ('Zwei Designs', '„Fokus“ mit feinen Karten oder „Pur“ im Stil von iOS. Beide in Hell und Dunkel, dunkel mit schwarzem oder grauem Hintergrund.'),
  ('Fünf App-Symbole', 'Jedes in einer hellen, dunklen und getönten Fassung.'),
  ('iPad', 'Karten in zwei Spalten, Liste und Details nebeneinander und die Woche in sieben Spalten.'),
  ('Meine Werte', 'Größe, Gewicht, FTP, Pulsgrenzen und mehr auf einer Seite, jeweils mit Quelle. Ein eigener Eintrag hat Vorrang.'),
  ('Abgleich und Sicherung', 'Einstellungen und Listen gleicht iCloud auf Wunsch ab. Ziele und Einstellungen sicherst du auch als Datei.')]),
]

NEWS_FLOW = [
 ('Quellen laden', 'Deine Zeitungen, Blogs und Magazine über RSS.'),
 ('Ereignisse erkennen', 'Die KI prüft, welche Berichte dasselbe Ereignis meinen, auch über Sprachen hinweg.'),
 ('Zusammenfassen', 'Aus den Berichten entstehen eine Überschrift und ein, zwei Sätze.'),
 ('Ordnen', 'Viele Quellen, frische Meldungen und deine Themen rücken nach oben.'),
]
NEWS = [
 ('Heute', 'Der Startbildschirm: das Wichtigste zuerst, dann das Neueste.', [
  ('Top-Meldungen', 'Oben stehen die Ereignisse, über die viele Quellen berichten. Die erste Karte ist groß, darunter folgen die übrigen Berichte.'),
  ('Nichts springt', 'Während du liest, bleibt die Seite ruhig. Neues wartet hinter einem kleinen Knopf am unteren Rand.'),
  ('Gelesen beim Scrollen', 'Woran du vorbeiscrollst, gilt als gelesen. Wenn du das nicht willst, schaltest du es ab.'),
  ('Karten kommen nur mit Neuem wieder', 'Eine gelesene Karte taucht erst auf, wenn es neue Berichte dazu gibt.'),
  ('Drei Ansichten', 'Themenkarten, Zeitung oder „Alle Artikel“ der Reihe nach, neueste oder älteste zuerst.'),
  ('Nach Gruppen', 'Mit einem Tipp siehst du nur Politik, nur Wirtschaft oder jede andere Gruppe, die du angelegt hast.')]),
 ('Die Zeitung', 'Dieselben Nachrichten, gesetzt wie eine Zeitung.', [
  ('Aufmacher und Spalten', 'Eine große Geschichte, darunter kleinere in Spalten: zwei auf dem iPhone, drei oder vier auf dem iPad.'),
  ('Gestern und Vorgestern', 'Du kannst zu den letzten beiden Tagen zurückblättern. Diese Ausgaben sind fertig und ändern sich nicht mehr.'),
  ('Drei Schriften', 'Klar, mit Serifen wie im Buch oder schmal und kräftig wie eine Schlagzeile.'),
  ('Deine Region', 'Nenn deinen Ort oder dein Bundesland, damit die Zeitung Regionales erkennt.'),
  ('Magazin-Stil ' + SOON, 'Große Fotos über den ganzen Bildschirm und ein Kapitel je Ressort, als zweite Darstellung der Zeitung.')]),
 ('Deine Themen', 'Du steuerst die Auswahl mit ganz normalen Sätzen.', [
  ('Mehr, weniger, nur wenn', '„Mehr Wissenschaft, weniger Promis“ oder „Fußball nur, wenn der HSV spielt“. Versteckt wird nichts, Unerwünschtes rutscht ans Ende.'),
  ('Sofort sichtbar', 'Unter jedem Satz steht, wie viele Artikel gerade dazu passen.'),
  ('Gewichte', 'Jede Quelle, jede Gruppe und jedes Thema lässt sich auf Weniger, Normal oder Mehr stellen.'),
  ('Aus deinem Lesen lernen', 'Auf Wunsch rückt nach oben, was du oft öffnest. Anfangs ist das aus, und das Gelernte kannst du jederzeit löschen.')]),
 ('Suche nach Bedeutung', 'Du suchst „Zinsen“ und findest auch „rate cut“.', [
  ('Sprachen egal', 'Die Suche vergleicht, was gemeint ist, nicht nur Buchstaben. Deutsche Suchworte finden auch englische oder französische Berichte.'),
  ('Auf deinem Gerät', 'Sie läuft auf iPhone und iPad selbst. Auf Wunsch prüft deine eigene KI die Treffer noch einmal.'),
  ('Eingrenzen', 'Du wählst einen Zeitraum und findest deine letzten Suchen wieder.'),
  ('Archiv', 'Artikel bleiben 90 Tage auffindbar. Du kannst 30, 180 oder 365 Tage einstellen, Gemerktes bleibt immer.')]),
 ('Quellen', 'Finden, ordnen und in Schuss halten.', [
  ('Bekannte Zeitungen', 'Knapp 80 Zeitungen und Magazine mit über 200 Ressorts sind schon eingetragen. Alles andere findest du über Name, Thema oder Adresse.'),
  ('Umzug aus einem anderen Reader', 'Deine bisherige Liste übernimmst du als OPML-Datei.'),
  ('Gruppen', 'Ordne Quellen in Gruppen. Jede Gruppe hat ihre eigene Übersicht.'),
  ('Vorschau', 'Vor dem Hinzufügen siehst du die neuesten Überschriften einer Quelle.'),
  ('Tote Quellen', 'Liefert eine Quelle nichts mehr oder ist sie umgezogen, sagt die App das und sucht auf Wunsch die neue Adresse.')]),
 ('Merken', 'Für alles, was du später lesen willst.', [
  ('Artikel oder ganze Themen', 'Du merkst dir einen einzelnen Bericht oder alle Berichte zu einem Ereignis auf einmal.'),
  ('Bleibt vollständig', 'Gemerktes bleibt, auch wenn du die Quelle entfernst. Kommen neue Berichte dazu, kannst du sie mitmerken.')]),
 ('Artikel lesen', 'Der ganze Artikel, dort wo er erschienen ist.', [
  ('In der App', 'Ein Tipp öffnet die Seite der Zeitung. Deine Anmeldung dort bleibt erhalten, damit du Abos nutzen kannst.'),
  ('Leseansicht', 'Auf Wunsch öffnet sich gleich die Leseansicht, wenn die Seite sie anbietet.'),
  ('Oder im Browser', 'Wenn dir das lieber ist, öffnen sich Artikel in deinem Browser.')]),
 ('KI nach deiner Wahl', 'Voreingestellt arbeitet Apples Sprachmodell auf deinem Gerät.', [
  ('Eigener Anbieter', 'Claude, ChatGPT, Gemini oder ein anderer kompatibler Dienst mit deinem API-Schlüssel. Du legst fest, ob er nur zusammenfasst oder auch gruppiert.'),
  ('Ohne Apple Intelligence', 'Dann kommen ohne eigenen Anbieter nur fast gleiche Berichte auf eine Karte, und Zusammenfassungen fehlen.'),
  ('Kosten im Blick', 'Die App zählt die Anfragen und hält ein Tageslimit ein, das du festlegst.'),
  ('Bevorzugte Sprache', 'Berichten Quellen in mehreren Sprachen, stehen Text und Bild in deiner Sprache vorn.')]),
 ('iPhone und iPad', 'Auf beiden Geräten derselbe Stand.', [
  ('Abgleich über iCloud', 'Quellen, Gelesenes, Gemerktes, Themen und Karten sind auf beiden Geräten gleich.'),
  ('Eigene iPad-Ansicht', 'Mehrere Spalten und eine Seitenleiste mit all deinen Gruppen und Quellen.'),
  ('Aussehen', 'Hell, dunkel oder ganz schwarz, dazu Akzentfarben und passende App-Symbole.')]),
]

NIB = [
 ('Schreiben', 'Aufgebaut wie die Tastatur, die du kennst.', [
  ('Vorschläge aus dem Satz', 'Ergänzungen, Korrekturen und das nächste Wort richten sich nach den letzten beiden Wörtern.'),
  ('Vergessene Leerzeichen', 'Aus „frohesneues“ wird „frohes neues“, aus „5mindort“ wird „5 min dort“.'),
  ('Immer umkehrbar', 'Jede Korrektur nimmst du in der Leiste mit einem Tipp zurück.'),
  ('Eigene Adressen', 'Deine E-Mail-Adressen schlägt die Tastatur in passenden Feldern vor.')]),
 ('KI in der Leiste', 'Korrigieren, Übersetzen und Verbessern sitzen direkt über den Buchstaben.', [
  ('Übersetzen', 'Die Sprache wird erkannt und in die andere deines Sprachpaars übersetzt. Hältst du die Taste, legst du die Richtung fest.'),
  ('Profile', 'Beim Verbessern wählst du ein Profil, zum Beispiel für private Nachrichten oder für die Arbeit. Eigene Profile legst du in der App an.'),
  ('Schritt für Schritt zurück', 'Rückgängig bleibt erreichbar, solange das Ergebnis noch da ist, auch wenn du weitergetippt hast.')]),
 ('Lernen', 'Die Tastatur passt sich dir an.', [
  ('Deine Finger', 'Sie merkt sich, wo dein Finger je Taste landet, und beurteilt Tippfehler danach.'),
  ('Deine Korrekturen', 'Wolltest du zweimal ein anderes Wort, steht es beim nächsten Mal vorn.'),
  ('Neues iPhone', 'Einstellungen, Profile und Gelerntes liegen in deiner iCloud und sind auf einem neuen iPhone wieder da. Auch das lässt sich abschalten.')]),
 ('Aussehen', 'Hell, dunkel oder wie das System.', [
  ('Zwei Designs', 'Ab iOS 26 gibt es „Klar“ mit durchscheinenden Tasten und einem Regler für die Durchsichtigkeit, oder „Matt“ mit festen Tasten.'),
  ('Bedienungshilfen', 'Die Tastatur funktioniert mit VoiceOver und beachtet mehr Kontrast und weniger Transparenz.')]),
]
