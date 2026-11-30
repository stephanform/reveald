# Reden ist billig, Zahlen sind knapp: Floskeln und die Zahlenlücke in den ersten CSRD-Berichten

**Themengruppe:** Sustainable Industry (zusätzlich: Digital Transformation)

**Beitragsart:** Full Paper (Entwurf)

**Schlagwörter:** CSRD; ESRS; Nachhaltigkeitsberichterstattung; Berichtsqualität; Floskeln; quantitative Angaben

*Autorinnen, Autoren, Institutionen und Projektname sind für die doppelt blinde Begutachtung entfernt.*

*Entwurf vom 30. November 2026 auf Grundlage der Panelversion 2. Alle Zahlen werden vor der Einreichung mit dem überarbeiteten Panel neu berechnet.*

## Abstract

**Zweck.** Die Corporate Sustainability Reporting Directive (CSRD) verpflichtet Unternehmen, einen Katalog von 1.142 Datenpunkten zu beantworten, die die European Sustainability Reporting Standards (ESRS) festlegen. Eine Pflicht kann erzwingen, dass etwas gesagt wird, nicht aber, dass es beziffert oder konkret ist. Der Beitrag fragt, ob die ersten ESRS-Berichte den Katalog eher mit Worten als mit Zahlen beantworten und eher mit Floskeln als mit unternehmensspezifischen Angaben.

**Design und Methode.** Eine nachprüfbare, KI-gestützte Extraktion erfasst jeden ESRS-Datenpunkt von 20 europäischen Unternehmen für die Geschäftsjahre 2024 und 2025 (47.216 Einträge), jeweils mit einem wörtlichen, seitengenauen Zitat. Für jedes Unternehmen berechnen wir eine Zahlenlücke, eine Ersatzquote und einen Floskel-Index und prüfen die Muster über die 20 Unternehmen mit Vorzeichentests, Wilcoxon-Tests, Rangkorrelationen und Mann-Whitney-Tests.

**Ergebnisse.** Alle 20 Unternehmen berichten Zahlenangaben im Anwendungsbereich seltener als Textangaben (Median der Lücke 31 Prozentpunkte). Die Lücke bleibt bestehen, wenn nur Pflicht-Datenpunkte des Katalogs gezählt werden und wenn verbale Nullaussagen als berichtet gelten. Achtzehn Unternehmen beantworten fehlende Zahlen mit Text. Rund 30 % der Textantworten bleiben allgemein, bei 19 von 20 Unternehmen besonders bei Umweltverschmutzung, Wasser und Biodiversität. Von 2024 auf 2025 berichteten 18 Unternehmen mehr ihrer Textangaben, aber nur 13 mehr ihrer Zahlen. Weder die Unternehmensgröße noch eine nationale Berichtspflicht hängen mit einer der Kennzahlen zusammen.

**Originalität und Nutzen.** Die Studie misst Berichtsqualität an jeder einzelnen Pflichtfrage statt über Textstatistiken. Sie trennt zwei Dimensionen der Qualität, Bezifferung und Konkretheit, die sich als unabhängig voneinander erweisen. Die Ergebnisse sind für die laufende Vereinfachung der ESRS bedeutsam: Unternehmen lassen Zahlen weg, nicht Text.

## 1. Einleitung

Mit der Corporate Sustainability Reporting Directive (CSRD; European Parliament and Council, 2022) und dem ersten Satz der European Sustainability Reporting Standards (ESRS; European Commission, 2023) hat die Europäische Union die locker gefasste nichtfinanzielle Erklärung durch einen detaillierten Katalog von Angabepflichten ersetzt. Die Umsetzungshilfe der EFRAG zerlegt die ESRS in 1.142 Datenpunkte (EFRAG, 2024). Die ersten Berichte nach den neuen Regeln betreffen das Geschäftsjahr 2024. Das Regelwerk soll Nachhaltigkeitsinformationen vergleichbar, verlässlich und entscheidungsnützlich machen.

Vergleichbarkeit hängt jedoch weniger davon ab, ob ein Datenpunkt angesprochen wird, als davon, wie. Eine Zahl lässt sich zwischen Unternehmen und über die Zeit vergleichen, ebenso eine Beschreibung, die die eigenen Ziele, Mechanismen und Zuständigkeiten des Unternehmens benennt. Ein Satz wie „Das Unternehmen bekennt sich zur Reduktion seiner Emissionen“ lässt sich nicht vergleichen. Die Forschung zur Berichterstattung warnt seit Langem, dass Pflichten leichter Umfang als Inhalt erzeugen. Textanalysen zeigen, dass Berichte länger und standardisierter werden, sobald Offenlegung zur Routine wird (Brown and Tucker, 2011; Dyer, Lang and Stice-Lawrence, 2017). Freiwillige Klimaangaben wurden als „cheap talk“, also billiges Gerede, beschrieben (Bingler et al., 2022).

Die CSRD ist aus einem einfachen Grund ein guter Test für diese Sorge. Zum ersten Mal schreibt der Regulierer vor, *welche* Fragen eine Nachhaltigkeitserklärung beantworten muss, und zu jeder Frage, welche Art von Antwort erwartet wird: eine Beschreibung, eine Zahl oder eine Tabelle. Die Qualität jeder Antwort lässt sich daher an der Frage selbst messen, und eine fehlende Zahl lässt sich von einer ganz fehlenden Antwort unterscheiden.

Dieser Beitrag nutzt diese Möglichkeit. Wir stellen vier Fragen zu den ersten beiden CSRD-Berichtsjahren:

1. **FF1 (Zahlenlücke):** Berichten Unternehmen Zahlenangaben im Anwendungsbereich seltener als Textangaben im Anwendungsbereich?
2. **FF2 (Ersatz):** Beantworten Unternehmen einen Datenpunkt mit Text, wenn die verlangte Zahl fehlt?
3. **FF3 (Floskeln):** Wie konkret sind die Textantworten, und hängen Floskeln vom Thema oder vom Unternehmen ab?
4. **FF4 (Entwicklung und Einflussgrößen):** Entwickeln sich Text- und Zahlenangaben zwischen dem ersten und dem zweiten Berichtsjahr unterschiedlich, und hängen die beiden Kennzahlen mit der Unternehmensgröße oder einer nationalen Berichtspflicht zusammen?

Die Analyse stützt sich auf ein Panel von 20 europäischen Unternehmen und 40 Unternehmensjahren. Darin wurde jeder ESRS-Datenpunkt mit einem wörtlichen Zitat erfasst und als berichtet oder als aus einem von mehreren rechtlich verschiedenen Gründen fehlend eingestuft. Weil die Stichprobe klein ist, verwenden wir bewusst einfache, nachvollziehbare Statistik: Jede Kennzahl wird je Unternehmen berechnet, und die Muster werden über die 20 Unternehmen geprüft.

Die Ergebnisse sind einheitlich und für eine Stichprobe dieser Größe ungewöhnlich deutlich. Bei allen 20 Unternehmen werden Zahlenangaben seltener berichtet als Textangaben, im Median um 31 Prozentpunkte. Fehlende Zahlen werden häufig durch Text ersetzt, oft durch die verbale Aussage, die Größe sei null. Rund 30 % der Textantworten bleiben allgemein. Floskeln häufen sich bei Umweltthemen, die Unternehmen als Nebenthemen behandeln, ihr Niveau ist aber vor allem eine stabile Eigenschaft des Unternehmens. Zwischen den beiden Jahren haben die Unternehmen ihre Textangaben verbessert, nicht ihre Zahlen.

Der Beitrag leistet dreierlei. Konzeptionell zeigt er, dass Bezifferung und Konkretheit getrennte Dimensionen der Berichtsqualität sind. Empirisch liefert er frühe Belege auf Datenpunktebene dazu, wie Unternehmen auf die CSRD reagiert haben. Methodisch zeigt er, wie eine nachprüfbare, KI-gestützte Extraktion mit festen Antwortkategorien Berichtsqualität auf der Ebene der einzelnen Pflichtfrage messen kann.

## 2. Institutioneller Hintergrund

Die CSRD ändert die Bilanzrichtlinie und verpflichtet erfasste Unternehmen, ihren Lagebericht um eine Nachhaltigkeitserklärung zu ergänzen. Deren Inhalt legen die ESRS fest, die 2023 als delegierte Verordnung erlassen wurden (European Commission, 2023). Die ESRS bestehen aus zwei übergreifenden Standards (ESRS 1 und ESRS 2) und zehn Themenstandards: Klimawandel (E1), Umweltverschmutzung (E2), Wasser- und Meeresressourcen (E3), biologische Vielfalt und Ökosysteme (E4), Ressourcennutzung und Kreislaufwirtschaft (E5), eigene Belegschaft (S1), Arbeitskräfte in der Wertschöpfungskette (S2), betroffene Gemeinschaften (S3), Verbraucher und Endnutzer (S4) sowie Unternehmensführung (G1).

Drei Merkmale des Regelwerks sind für diese Studie wichtig.

Erstens die **doppelte Wesentlichkeit**. Mit Ausnahme von ESRS 2 muss ein Themenstandard nur berichtet werden, wenn das Unternehmen das Thema als wesentlich einstuft. Ein Datenpunkt aus einem Standard, den das Unternehmen für nicht wesentlich erklärt, fehlt nicht; er liegt außerhalb des Anwendungsbereichs.

Zweitens die **Übergangsbestimmungen**. ESRS 1, Anhang C, erlaubt, bestimmte Datenpunkte in den ersten Berichtsjahren wegzulassen. Eine Änderung vom Juli 2025, der sogenannte „Quick Fix“, hat mehrere dieser Erleichterungen auf Unternehmen ausgedehnt, die bereits für das Geschäftsjahr 2024 berichtet hatten (European Commission, 2025). Auch ein Datenpunkt unter einer solchen Übergangsfrist fehlt nicht.

Drittens die **Art der Antwort**. Die Datenpunktliste der EFRAG ordnet jedem Datenpunkt einen Datentyp zu: narrativ, teilweise narrativ, numerisch (etwa Geldbeträge, Prozentsätze, Massen oder Emissionen) oder Tabelle (EFRAG, 2024). Manche Datenpunkte sind freiwillig („may disclose“). Der Typ bestimmt, wie eine vollständige Antwort aussieht.

Der Anwendungsbereich des Regelwerks verändert sich. Die Richtlinie (EU) 2025/794 hat die Berichtspflicht für die späteren Wellen von Unternehmen verschoben (European Parliament and Council, 2025). Die Richtlinie (EU) 2026/470 beschränkt den Anwendungsbereich auf Unternehmen, die sowohl mehr als 1.000 Beschäftigte als auch mehr als 450 Mio. EUR Nettoumsatz haben, und erlaubt den Mitgliedstaaten, kleinere Unternehmen schon für frühere Jahre zu befreien (European Parliament and Council, 2026). Eine Vereinfachung der ESRS selbst ist im Gange. Welche Datenpunkte Unternehmen tatsächlich beantworten, und wie, ist daher von unmittelbarer politischer Bedeutung.

Die nationale Umsetzung erfolgte gestaffelt. Im Geschäftsjahr 2024 hatten einige Mitgliedstaaten die CSRD umgesetzt, andere nicht; Unternehmen in Staaten ohne Umsetzung konnten freiwillig nach den ESRS berichten. Unsere Stichprobe enthält beide Gruppen.

## 3. Literatur und Erwartungen

**Berichtspflichten.** Die Forschung zu Offenlegungspflichten unterscheidet Informationswirkungen einer Pflicht von ihren realen Wirkungen auf das Verhalten der Unternehmen (Leuz and Wysocki, 2016; Christensen, Hail and Leuz, 2021). Für die Vorgängerregel, die Non-Financial Reporting Directive, belegen Studien Kapitalmarktreaktionen auf ihre Verabschiedung (Grewal, Riedl and Serafeim, 2019) und Veränderungen im Verhalten der Unternehmen (Fiechter, Hitz and Lehmann, 2022). Christensen, Hail und Leuz (2021) betonen, dass die Wirkungen einer Pflicht davon abhängen, was Unternehmen unter ihr tatsächlich offenlegen. Für die CSRD ist das noch nicht bekannt.

**Harte und weiche Angaben.** Nach der Theorie der freiwilligen Offenlegung legen Unternehmen mit guten Ergebnissen harte, überprüfbare Informationen offen, um sich von schwächeren abzuheben. Nach der Legitimitätstheorie greifen Unternehmen unter Druck dagegen zu weichen, symbolischen Angaben (Clarkson et al., 2008; Hummel and Schlick, 2016). Clarkson et al. (2008) machen den Unterschied messbar, indem sie harte, bezifferte Angaben von weichen Behauptungen trennen, und Hummel und Schlick (2016) zeigen, dass beide Arten von Angaben unterschiedlichen Logiken folgen. Studien zur Berichtspraxis finden, dass der formale Apparat der Nachhaltigkeitsberichterstattung die Qualität der Angaben nicht von selbst erhöht (Michelon, Pilonato and Ricceri, 2015) und dass sich Berichte vom tatsächlichen Handeln lösen können (Cho et al., 2015).

**Floskeln.** In der Finanzberichterstattung wird Boilerplate, also Standardtext, mit Textstatistiken gemessen, etwa über wiederkehrende Formulierungen oder die Ähnlichkeit zum Vorjahr (Brown and Tucker, 2011; Lang and Stice-Lawrence, 2015; Dyer, Lang and Stice-Lawrence, 2017). Für Nachhaltigkeitstexte erkennen angepasste Sprachmodelle unkonkrete Klimazusagen in Textabschnitten (Bingler et al., 2022), und KI-gestützte Werkzeuge prüfen Berichte gegen Berichtsrahmen (Ni et al., 2023). Diese Maße erfassen standardisierte Sprache, aber nicht, ob eine Textstelle eine bestimmte Frage beantwortet.

**Erwartungen.** Zahlen sind überprüfbar, vergleichbar und aufwendig zu erstellen. Sie erfordern Datensysteme, Abgrenzungen und Methoden, und sie setzen das Unternehmen dem Vergleich aus. Text ist billig und flexibel. Eine Pflicht, die beides verlangt, sollte daher eher mit Worten als mit Zahlen erfüllt werden, und Textantworten sollten oft allgemein bleiben, wo Unternehmen wenig zu sagen haben. Wir formulieren vier Erwartungen, die die Analyse beschreibend prüft:

- **E1:** Zahlenangaben im Anwendungsbereich werden innerhalb desselben Unternehmens seltener berichtet als Textangaben.
- **E2:** Wo eine Zahl fehlt, antworten Unternehmen häufig stattdessen mit Text.
- **E3:** Allgemeine Textantworten sind bei Themen häufiger, die Unternehmen als Nebenthemen behandeln, ihr Niveau ist aber eine stabile Eigenschaft des Unternehmens.
- **E4:** Im zweiten Berichtsjahr verbessern sich die Textangaben schneller als die Zahlenangaben.

Für Unternehmensgröße und nationale Berichtspflicht formulieren wir keine Erwartung, weil die Argumente in beide Richtungen weisen: Größere und berichtspflichtige Unternehmen haben mehr Ressourcen und stehen stärker unter Beobachtung, haben aber auch komplexere Abgrenzungen und durch Vergleichbarkeit mehr zu verlieren.

## 4. Daten und Methode

### 4.1 Stichprobe

Die Stichprobe umfasst 20 europäische Unternehmen aus 15 Ländern und ihre Nachhaltigkeitserklärungen für die Geschäftsjahre 2024 und 2025 (Tabelle 1). Drei Unternehmen wurden zuerst als bewusst unterschiedlicher Pilot ausgewählt: eines mit durchgängig gedruckten ESRS-Kennziffern, eines ganz ohne Kennziffern und eines mit separater Erklärung und Berufung auf Übergangsfristen. 17 weitere Unternehmen kamen hinzu, um die Kodierregeln an einem breiteren Bestand zu prüfen. Die Unternehmen unterscheiden sich stark in der Größe, von 800 bis fast 65.000 Beschäftigten. Elf Unternehmen berichteten in beiden Jahren aufgrund einer nationalen Pflicht, acht in beiden Jahren freiwillig, und ein Unternehmen wechselte 2025 von freiwilliger zu verpflichtender Berichterstattung. Die Stichprobe ist nicht repräsentativ für alle CSRD-Berichterstatter. Sie wurde aufgebaut, um ein Extraktionsverfahren zu prüfen, und deckt unterschiedliche Länder, Größen und Berichtssituationen ab.

**Tabelle 1. Stichprobe**

| Unternehmen | Land | Grundlage GJ 2024 | Grundlage GJ 2025 | Beschäftigte GJ 2025 |
| --- | --- | --- | --- | --- |
| Aéroports de Paris | FR | Pflicht | Pflicht | 30.333 |
| Ariston Holding | NL | freiwillig | freiwillig | 10.830 |
| Budimex | PL | Pflicht | Pflicht | 7.742 |
| CIE Automotive | ES | freiwillig | freiwillig | 25.891 |
| Elia Group | BE | Pflicht | Pflicht | 4.572 |
| Global Dominion Access | ES | freiwillig | freiwillig | 11.618 |
| Grand City Properties | LU | freiwillig | freiwillig | 800 |
| KONE | FI | Pflicht | Pflicht | 64.771 |
| Leifheit | DE | freiwillig | freiwillig | 965 |
| Maxima Grupė | LT | Pflicht | Pflicht¹ | 21.595 |
| OMV | AT | freiwillig | freiwillig | 22.315 |
| Olvi | FI | Pflicht | Pflicht | 2.512 |
| OVS | IT | Pflicht | Pflicht | 10.343 |
| secunet | DE | freiwillig | freiwillig | 1.302 |
| Solstad Offshore | NO | Pflicht | Pflicht | 905 |
| Swedish Orphan Biovitrum | SE | freiwillig | Pflicht | 1.888 |
| Telekom Austria | AT | freiwillig | freiwillig | 17.224 |
| TOMRA Systems | NO | Pflicht | Pflicht | 5.791 |
| Vestas | DK | Pflicht | Pflicht | 37.089 |
| Zagrebačka banka | HR | Pflicht | Pflicht | 4.387 |

*Grundlage: ob die Erklärung aufgrund einer nationalen Umsetzung der CSRD oder freiwillig erstellt wurde. Beschäftigte: Kopfzahl laut Bericht. ¹ Maxima Grupė erklärt, ihre Erklärung für das GJ 2025 sei freiwillig erstellt worden, nachdem die börsennotierten Anleihen im Oktober 2025 getilgt wurden. Das Unternehmen bleibt in der Pflichtgruppe; sein Ausschluss ändert kein Ergebnis.*

### 4.2 Extraktion und Kodierung

Jedes Unternehmensjahr durchlief fünf Schritte: (1) Volltext in Lesereihenfolge und im Spaltenlayout, mit einer Markierung für jede PDF-Seite; (2) Bestimmung der Seiten der Nachhaltigkeitserklärung; (3) Suchlisten aller Datenpunkte je Standard mit Paragraf, Bezeichnung, Datentyp und Suchbegriffen; (4) Extraktion durch ein großes Sprachmodell in einen Eintrag je Datenpunkt, wobei jedes Zitat vor dem Schreiben wörtlich gegen den Volltext geprüft wird; (5) ein Regelwerk, das bei Verstößen innerhalb eines Pakets und paketübergreifend abbricht, und ein Korrekturbuch, das jede Korrektur dokumentiert. Während der Extraktion wird nichts berechnet; Zahlen werden so erfasst, wie sie gedruckt sind.

Das Ergebnis ist ein Panel mit 47.216 Einträgen, einer je Datenpunkt, Unternehmen und Jahr. Jeder Eintrag enthält eine Seite, ein wörtliches Zitat von mindestens 30 Zeichen und einen festen **Status**:

- *berichtet* (50,7 % der Einträge): Der Bericht beantwortet den Datenpunkt.
- *nicht wesentlich* (20,5 %): Das Unternehmen stuft den Standard in seiner eigenen Wesentlichkeitsliste als nicht wesentlich ein.
- *nicht berichtet* (13,1 %): Der Datenpunkt ist wesentlich, anwendbar und nicht aufgeschoben, und der Bericht beantwortet ihn nicht.
- *nicht anwendbar* (8,2 %): Der Datenpunkt kann beim Unternehmen nicht anfallen, und der Bericht sagt das.
- *Übergangsfrist* (7,5 %): Eine Übergangsbestimmung nach ESRS 1, Anhang C, greift.

Bei Textdatenpunkten trägt ein berichteter Eintrag zusätzlich einen festen **Antwortcode**. Für 352 Datenpunkte bewertet die Antwortskala die Konkretheit: *allgemein* gegenüber *konkret* oder *ausführlich* bei Fragen der Form „beschreiben“ oder „angeben, wie“, und *ja, nur allgemein* gegenüber *ja, mit konkretem Mechanismus* bei Fragen der Form „ob und wie“. Eine Antwort gilt als allgemein, wenn sie bestätigt, dass es eine Richtlinie, ein Verfahren oder einen Mechanismus gibt, ohne zu beschreiben, wie es im Unternehmen aussieht.

Wird ein Zahlendatenpunkt nur mit Text beantwortet, erhält der Eintrag den Status *nicht berichtet*, und der gedruckte Text wird in einem eigenen Feld als *qualitative Antwort* festgehalten. Eine Zahl, die erst durch eine Rechnung zur Antwort würde, gilt nicht als berichtet.

**Zuverlässigkeit.** Die Kodierung wurde an einer von Menschen beurteilten Zufallsstichprobe von 200 Feldern aus zehn Berichten geprüft, geschichtet nach Fehlerrisiko und auf das Panel zurückgewichtet. Die Übereinstimmung bei den Antwortcodes erreicht Cohens κ = 0,834 (95-%-KI 0,718–0,943; Cohen, 1960) und liegt über der vorab festgelegten Schwelle von 0,80. Die Übereinstimmung beim Status liegt mit κ = 0,777 (0,710–0,843) knapp darunter, und die zurückgewichtete Fehlerquote je Feld beträgt 12,9 % (6,1–19,6 %) bei einem Ziel von 5 %. Die Fehler häufen sich bei Klimadatenpunkten. Eine überarbeitete Panelversion mit den Korrekturen ist in Vorbereitung; alle Ergebnisse dieses Entwurfs werden damit neu berechnet.

### 4.3 Datenpunkte im Anwendungsbereich und Kennzahlen

Von einer Auslassung kann man nur bei Datenpunkten sprechen, die ein Unternehmen hätte beantworten sollen. Wir definieren deshalb **Datenpunkte im Anwendungsbereich** als Einträge mit dem Status *berichtet* oder *nicht berichtet*: Der Standard ist wesentlich, der Datenpunkt ist anwendbar, und keine Übergangsfrist greift. Datenpunkte, die als nicht wesentlich, nicht anwendbar oder aufgeschoben gelten, werden ausgeschlossen, damit gesetzliche Erleichterungen nicht als Auslassung zählen. Der Anwendungsbereich umfasst 22.545 Text- und 6.470 Zahleneinträge, je Unternehmen zwischen 1.091 und 1.744. Rund 19 % davon sind Datenpunkte, die die EFRAG-Liste als freiwillig führt; eine Robustheitsprüfung schließt sie aus.

**Tabelle 2. Kennzahlen**

| Kennzahl | Definition | Grundlage |
| --- | --- | --- |
| Berichtsquote Text bzw. Zahl | Anteil der Text- (Zahlen-)Datenpunkte im Anwendungsbereich mit dem Status *berichtet* | 29.015 Einträge im Anwendungsbereich |
| Zahlenlücke | Berichtsquote Text minus Berichtsquote Zahl, in Prozentpunkten | je Unternehmen |
| Ersatzquote | Anteil der nicht berichteten Zahlendatenpunkte im Anwendungsbereich, bei denen der Bericht an der Stelle der Zahl eine Textantwort druckt | 2.856 Einträge |
| Floskel-Index | Anteil allgemeiner Codes an den positiven Antworten auf die 352 Datenpunkte mit Konkretheitsskala | 7.296 Antworten |

### 4.4 Statistisches Vorgehen

Einträge desselben Unternehmens sind nicht unabhängig: Einem Unternehmen ohne Emissionsdaten fehlen viele Zahlendatenpunkte zugleich. Bei nur 20 Unternehmen würden Statistiken über alle Einträge die Belege überzeichnen. Wir wählen deshalb den einfachsten gültigen Weg: Jede Kennzahl wird **je Unternehmen** berechnet, und die Schlussfolgerungen beruhen auf den 20 Unternehmen als unabhängigen Einheiten (Donald and Lang, 2007).

- Für Vergleiche innerhalb eines Unternehmens (Text gegenüber Zahl, Umweltthemen gegenüber übrigen Themen, 2025 gegenüber 2024) berechnen wir den Unterschied je Unternehmen. Mit dem **Vorzeichentest** (Dixon and Mood, 1946) prüfen wir, ob er bei mehr Unternehmen positiv ist, als der Zufall erwarten lässt. Der **Wilcoxon-Vorzeichen-Rang-Test** (Wilcoxon, 1945), der auch die Größe der Unterschiede berücksichtigt, dient als Kontrolle.
- Für Zusammenhänge mit Unternehmensmerkmalen verwenden wir **Spearman-Rangkorrelationen** (Spearman, 1904) mit der Beschäftigtenzahl und **Mann-Whitney-Tests** (Mann and Whitney, 1947), die Unternehmen mit Berichtspflicht in beiden Jahren mit Unternehmen vergleichen, die in beiden Jahren freiwillig berichteten.

Alle Tests sind zweiseitig. Jedes Unternehmen zählt einmal, unabhängig von der Zahl seiner Einträge.

## 5. Ergebnisse

### 5.1 Die Zahlenlücke (FF1)

Von allen Textdatenpunkten im Anwendungsbereich sind 86,3 % berichtet, von allen Zahlendatenpunkten 55,9 %. Tabelle 3 zeigt, dass die Lücke in jedem Standard mit ausreichend vielen Zahlendatenpunkten auftritt. Am kleinsten ist sie beim Standard zur eigenen Belegschaft (S1), wo viele Zahlen ohnehin in Personalsystemen vorliegen, am größten bei Umweltverschmutzung (E2) und bei den allgemeinen Angaben nach ESRS 2.

**Tabelle 3. Berichtsquoten der Datenpunkte im Anwendungsbereich nach Standard (alle Einträge zusammen)**

| Standard | Zahleneinträge im Anwendungsbereich | Text berichtet | Zahl berichtet | Lücke (Pp.) |
| --- | --- | --- | --- | --- |
| E1 Klimawandel | 2.628 | 86,7 % | 57,6 % | 29 |
| S1 Eigene Belegschaft | 1.672 | 87,9 % | 71,6 % | 16 |
| ESRS 2 Allgemeine Angaben | 608 | 88,8 % | 48,2 % | 41 |
| E5 Ressourcennutzung und Kreislaufwirtschaft | 410 | 76,3 % | 55,9 % | 20 |
| G1 Unternehmensführung | 378 | 82,4 % | 45,0 % | 37 |
| E2 Umweltverschmutzung | 192 | 70,7 % | 19,3 % | 51 |

*Standards mit weniger als 100 Zahleneinträgen im Anwendungsbereich (E3, E4, S2–S4) sind nicht aufgeführt. Pp. = Prozentpunkte.*

Auf Unternehmensebene gilt das Muster ohne Ausnahme (Tabelle 4). **Bei allen 20 Unternehmen ist die Berichtsquote für Zahlen niedriger als für Text** (Vorzeichentest p < 0,001; Wilcoxon p < 0,001). Der Median der Lücke beträgt 31 Prozentpunkte, die Spanne reicht von 8 Punkten (OMV) bis 53 Punkten (Swedish Orphan Biovitrum). Die Berichtsquoten für Text unterscheiden sich zwischen den Unternehmen wenig (74 % bis 94 %), die für Zahlen deutlich stärker (34 % bis 78 %): Unternehmen unterscheiden sich vor allem darin, wie weit sie beziffern.

**Tabelle 4. Kennzahlen je Unternehmen (Datenpunkte im Anwendungsbereich, beide Jahre zusammen, sortiert nach der Lücke)**

| Unternehmen | Text berichtet (%) | Zahl berichtet (%) | Lücke (Pp.) | Ersatz (%) | Floskeln gesamt (%) | Floskeln E2–E4 (%) | Floskeln übrige (%) | Δ Text 24→25 (Pp.) | Δ Zahl 24→25 (Pp.) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OMV | 86,6 | 78,2 | 8,3 | 0,0 | 23,9 | 40,4 | 21,8 | 9,9 | 2,8 |
| Vestas | 89,7 | 71,2 | 18,5 | 4,6 | 19,5 | 38,1 | 17,3 | 8,2 | 6,1 |
| Maxima Grupė | 91,1 | 68,6 | 22,6 | 12,1 | 42,1 | 57,7 | 40,9 | 11,0 | 9,5 |
| Leifheit | 77,4 | 54,5 | 23,0 | 19,0 | 27,1 | 66,7 | 26,3 | 4,1 | −2,3 |
| Zagrebačka banka | 73,6 | 49,5 | 24,1 | 2,1 | 41,6 | 68,8 | 40,1 | 27,2 | 11,6 |
| OVS | 82,8 | 58,6 | 24,3 | 12,7 | 38,2 | 31,1 | 39,1 | 8,6 | −0,7 |
| CIE Automotive | 84,9 | 57,6 | 27,3 | 2,3 | 58,0 | 87,2 | 54,0 | 3,2 | −3,7 |
| Ariston Holding | 82,6 | 53,3 | 29,3 | 1,2 | 14,9 | 22,7 | 14,4 | 7,1 | 0,9 |
| secunet | 84,7 | 54,6 | 30,1 | 14,3 | 38,2 | 83,3 | 36,1 | 9,6 | −7,9 |
| Telekom Austria | 84,9 | 54,6 | 30,3 | 0,0 | 31,7 | 83,3 | 29,7 | 2,0 | 1,5 |
| Budimex | 93,6 | 62,5 | 31,2 | 30,5 | 33,6 | 55,0 | 29,4 | 3,7 | 4,3 |
| Aéroports de Paris | 83,2 | 51,5 | 31,6 | 7,5 | 43,5 | 45,8 | 43,1 | −2,4 | −4,5 |
| TOMRA Systems | 78,6 | 45,5 | 33,2 | 3,4 | 19,7 | 35,7 | 18,2 | 4,6 | 3,6 |
| Grand City Properties | 93,5 | 59,3 | 34,2 | 30,1 | 29,4 | 81,8 | 27,8 | 4,1 | 3,6 |
| Solstad Offshore | 91,9 | 56,5 | 35,4 | 13,6 | 18,3 | 45,5 | 16,0 | −1,9 | 1,8 |
| Olvi | 85,2 | 47,0 | 38,2 | 14,2 | 18,4 | 20,7 | 18,2 | 4,1 | −0,5 |
| Global Dominion Access | 89,9 | 51,5 | 38,4 | 10,2 | 45,8 | 100,0 | 44,1 | 6,2 | −7,0 |
| Elia Group | 94,3 | 55,2 | 39,1 | 17,6 | 31,6 | 60,0 | 26,5 | 2,6 | 8,3 |
| KONE | 93,3 | 52,6 | 40,7 | 5,4 | 27,4 | 60,0 | 26,5 | 0,9 | 2,2 |
| Swedish Orphan Biovitrum | 86,8 | 33,8 | 53,0 | 7,8 | 22,8 | 28,6 | 22,6 | 6,2 | 3,5 |
| **Median** | **85,9** | **54,6** | **30,7** | **9,0** | **30,5** | **56,3** | **27,2** | **4,4** | **2,0** |

*Ersatz: Anteil der nicht berichteten Zahlendatenpunkte im Anwendungsbereich, die mit Text beantwortet werden. Floskeln: Anteil allgemeiner Codes an den positiven Antworten auf Datenpunkte mit Konkretheitsskala; die Spalte E2–E4 beruht auf 6 bis 80 Antworten je Unternehmen. Δ: Veränderung der Berichtsquote vom GJ 2024 zum GJ 2025.*

### 5.2 Text statt Zahlen (FF2)

Von den 2.856 nicht berichteten Zahlendatenpunkten im Anwendungsbereich werden 291 (10,2 %) an der Stelle, an der die Zahl stehen müsste, mit Text beantwortet. Das kommt bei 18 von 20 Unternehmen vor, im Median bei 9 % der fehlenden Zahlen, höchstens bei 31 %.

Die Ersatzantworten sind von zweierlei Art. Etwa die Hälfte, nach einer Stichwortklassifikation 55 %, sind **verbale Nullaussagen**: „The Group does not undertake any GHG removal […] or storage“ statt einer Zahl für die gesamten Treibhausgas-Entnahmen (Elia Group, 2025) oder „Budimex Group does not engage in political or lobbying activities“ statt des Betrags der Sachzuwendungen an politische Akteure (Budimex, 2024). Sie häufen sich bei Unternehmensführung (G1), Klima (E1) und eigener Belegschaft (S1). Die andere Hälfte beschreibt eine verwandte Tätigkeit oder nennt eine andere als die verlangte Zahl, etwa die Gesamtinvestitionen für einen Maßnahmenplan, wo der Datenpunkt die finanziellen Mittel nach Zeithorizonten aufgeschlüsselt verlangt (Leifheit, 2025).

Verbale Nullaussagen kommen einer Antwort nahe, sind aber keine Zahl: Sie lassen sich nicht zusammenfassen und lassen offen, ob die Größe gemessen wurde. Abschnitt 6 zeigt, dass die Zahlenlücke bestehen bleibt, wenn sie als berichtet gezählt werden.

### 5.3 Floskeln (FF3)

Über alle Unternehmen hinweg sind 31 % der positiven Textantworten auf Datenpunkte mit Konkretheitsskala allgemein; der Median der Unternehmen liegt bei 30,5 %. Ein Beispiel zeigt den Unterschied. Auf die Frage, ob und wie Ziele zur Reduktion von Treibhausgasemissionen festgelegt wurden (Datenpunkt E1-4_01), schreibt ein Unternehmen lediglich, es habe sich bereits 2022 das Ziel gesetzt, seine Treibhausgasemissionen zu senken („already set itself the goal of reducing greenhouse gas (GHG) emissions in 2022“; Leifheit, 2024). Das wird als *ja, nur allgemein* kodiert. Ein anderes nennt Umfang, Höhe, Zieljahr und Basisjahr („is committed to reducing its absolute Scope 1 and Scope 2 (location-based) emissions by 28% by 2030 (in comparison with 2019)“; Elia Group, 2025). Das wird als *ja, mit konkretem Mechanismus* kodiert.

**Floskeln häufen sich bei Nebenthemen.** Bei Umweltverschmutzung, Wasser und Biodiversität (E2–E4), Standards, die viele Unternehmen nur am Rande für wesentlich halten, liegt der Median des Anteils allgemeiner Antworten bei 56 %, bei den übrigen Standards bei 27 %. Bei 19 von 20 Unternehmen ist der Anteil bei E2–E4 höher (Vorzeichentest p < 0,001; Wilcoxon p < 0,001); die Ausnahme ist OVS. Über alle Unternehmen zusammen sind die Antworten bei der Unternehmensführung (G1, 22 % allgemein) und bei den allgemeinen Angaben nach ESRS 2 (23 %) am konkretesten.

**Floskeln sind eine Eigenschaft des Unternehmens.** Der Floskel-Index reicht von 15 % (Ariston Holding) bis 58 % (CIE Automotive). Die Unternehmen behalten ihren Stil bei: Die Rangkorrelation zwischen den Werten von 2024 und 2025 beträgt ρ = 0,94. Zwischen den Jahren sank der Index bei 15 von 20 Unternehmen leicht, im Median aber nur um einen Prozentpunkt. Der Vorzeichentest ist grenzwertig (p = 0,04), der Wilcoxon-Test nicht signifikant (p = 0,13); ohne das eine Unternehmen, dessen Index deutlich stieg (Maxima Grupė), liegen beide unter 0,05. Floskeln haben also höchstens leicht abgenommen, während die Rangfolge der Unternehmen fast unverändert blieb.

### 5.4 Besser geworden sind die Texte, nicht die Zahlen (FF4)

Zwischen den Geschäftsjahren 2024 und 2025 stieg die Berichtsquote für Text bei 18 von 20 Unternehmen (Median +4,4 Prozentpunkte; Vorzeichentest p < 0,001). Die Berichtsquote für Zahlen stieg nur bei 13 von 20 Unternehmen (Median +2,0 Punkte; Vorzeichentest p = 0,26, nicht signifikant). Vergleicht man beide Veränderungen innerhalb jedes Unternehmens, haben sich die Textangaben bei 16 von 20 Unternehmen stärker verbessert als die Zahlenangaben (Vorzeichentest p = 0,012; Wilcoxon p = 0,004). Die Unternehmen haben gelernt zu beschreiben, nicht zu messen.

### 5.5 Unternehmensmerkmale

Keine der beiden Kennzahlen hängt mit der Unternehmensgröße oder der Berichtspflicht zusammen (Tabelle 5). Die Zahlenlücke ist bei größeren Unternehmen tendenziell kleiner und der Floskel-Index tendenziell höher, aber keine der beiden Korrelationen ist signifikant. Unternehmen, die in beiden Jahren aufgrund einer nationalen Pflicht berichteten, unterscheiden sich nicht von freiwillig berichtenden. Zahlenlücke und Floskel-Index hängen auch untereinander nicht zusammen (ρ = −0,13): Wer konkret schreibt, beziffert nicht unbedingt, und umgekehrt.

**Tabelle 5. Übersicht der Tests (20 Unternehmen)**

| Frage | Ergebnis | Test | p |
| --- | --- | --- | --- |
| Zahlen seltener berichtet als Text | 20 von 20 Unternehmen; Median der Lücke 30,7 Pp. | Vorzeichentest (Wilcoxon) | < 0,001 (< 0,001) |
| Textantworten bei fehlenden Zahlen | 18 von 20 Unternehmen; Median 9,0 % | beschreibend | – |
| Mehr Floskeln bei E2–E4 als bei übrigen Standards | 19 von 20 Unternehmen; Median +27 Pp. | Vorzeichentest (Wilcoxon) | < 0,001 (< 0,001) |
| Floskeln 2024 gegenüber 2025 | 5 gestiegen, 15 gesunken; Median −1,0 Pp. | Vorzeichentest (Wilcoxon) | 0,04 (0,13) |
| Berichtsquote Text 2024 gegenüber 2025 | 18 von 20 gestiegen; Median +4,4 Pp. | Vorzeichentest | < 0,001 |
| Berichtsquote Zahl 2024 gegenüber 2025 | 13 von 20 gestiegen; Median +2,0 Pp. | Vorzeichentest | 0,26 |
| Text stärker verbessert als Zahl | 16 von 20 Unternehmen | Vorzeichentest (Wilcoxon) | 0,012 (0,004) |
| Lücke und Beschäftigtenzahl | ρ = −0,29 | Spearman | 0,22 |
| Floskeln und Beschäftigtenzahl | ρ = 0,32 | Spearman | 0,17 |
| Floskeln und Lücke | ρ = −0,13 | Spearman | 0,57 |
| Lücke, Pflicht (11) gegenüber freiwillig (8) | Median 31,6 gegenüber 29,7 Pp. | Mann-Whitney | 0,44 |
| Floskeln, Pflicht gegenüber freiwillig | Median 31,6 gegenüber 30,6 % | Mann-Whitney | 0,78 |

*Vergleich nach Berichtspflicht: Unternehmen mit nationaler Pflicht in beiden Jahren gegenüber Unternehmen, die in beiden Jahren freiwillig berichteten; das 2025 wechselnde Unternehmen ist ausgeschlossen.*

## 6. Robustheit

**Nur Pflicht-Datenpunkte des Katalogs.** Rund 19 % der Einträge im Anwendungsbereich gehören zu Datenpunkten, die die EFRAG-Liste als freiwillig führt, und freiwillige Datenpunkte werden sowohl bei Text als auch bei Zahlen seltener berichtet. Beschränkt man die Analyse auf die Datenpunkte, die der Katalog nicht als freiwillig führt (23.594 Einträge), bleibt die Lücke bei allen 20 Unternehmen positiv, mit einem Median von 30 Prozentpunkten und einem Minimum von 9 Punkten.

**Verbale Nullaussagen als berichtet.** Zählt man die in Abschnitt 5.2 beschriebenen verbalen Nullaussagen als berichtete Zahlen, steigt die Berichtsquote für Zahlen von 55,9 % auf 58,3 %. Die Lücke bleibt bei allen 20 Unternehmen positiv, mit einem Median von 28 Prozentpunkten.

**Pilotunternehmen und freiwillige Erklärung.** Ohne die drei Pilotunternehmen bleibt die Zahlenlücke bei 17 von 17 Unternehmen positiv, und die Floskeln sind bei 16 von 17 Unternehmen bei E2–E4 häufiger (beide p < 0,001). Der Jahresvergleich wird schwächer: Die Textangaben verbesserten sich bei 13 von 17 Unternehmen stärker als die Zahlenangaben (Vorzeichentest p = 0,049; Wilcoxon p = 0,015). Ohne Maxima Grupė, deren Erklärung für das GJ 2025 sich selbst als freiwillig bezeichnet, behalten alle Ergebnisse Richtung und Signifikanz; nur der leichte Rückgang der Floskeln wird in beiden Tests signifikant (Vorzeichentest p = 0,02; Wilcoxon p = 0,045).

**Geänderte Erleichterungen.** Durch den Quick Fix vom Juli 2025 wechselten im Geschäftsjahr 2025 einige Datenpunkte von *nicht berichtet* zu *Übergangsfrist* und fielen damit aus dem Anwendungsbereich. Das verändert die Nenner im Jahresvergleich, nicht aber die Richtung der Lücke: Sie ist in jedem Jahr für sich bei allen Unternehmen positiv (Median 30 Prozentpunkte im GJ 2024 und 33 im GJ 2025).

## 7. Diskussion

Das zentrale Ergebnis lautet: Die ersten CSRD-Erklärungen beantworten den Pflichtkatalog weit bereitwilliger mit Worten als mit Zahlen. Die Lücke beschränkt sich nicht auf einzelne Unternehmen oder Themen; sie tritt bei jedem Unternehmen und in jedem Standard mit ausreichend vielen Zahlendatenpunkten auf. Mit rund 30 Prozentpunkten ist sie groß im Vergleich zu den Unterschieden zwischen den Unternehmen.

Drei Erklärungen passen zu den Befunden. Die erste ist die **Verfügbarkeit von Daten**. Viele ESRS-Zahlen, etwa Scope-3-Kategorien, Schadstoffemissionen, Wasserverbrauch oder finanzielle Auswirkungen von Risiken, erfordern Datensysteme, über die Unternehmen zu Beginn des Regelwerks nicht verfügten. Dass die Lücke bei S1, wo Personaldaten vorliegen, am kleinsten ist, stützt diese Lesart. Die zweite ist **Überprüfbarkeit und Vergleichbarkeit**. Eine Zahl lässt sich vergleichen und prüfen, ein Text nicht. Unternehmen, die sich ihrer Zahlen oder ihres Abschneidens im Vergleich nicht sicher sind, haben einen Anreiz zu beschreiben statt zu beziffern; das entspricht der Logik weicher Angaben in der Literatur zu freiwilliger Offenlegung und Legitimität (Clarkson et al., 2008; Hummel and Schlick, 2016). Die dritte ist die **Kodierung des Fehlens**: Verbale Nullaussagen zeigen, dass manche Unternehmen die Frage durchaus aufgreifen, aber in einer Form antworten, die der Standard nicht vorsieht. Die Robustheitsprüfung zeigt, dass das nur einen kleinen Teil der Lücke erklärt.

Die Ergebnisse zu den Floskeln fügen eine zweite Dimension hinzu. Allgemeine Antworten häufen sich bei Nebenthemen. Das deutet darauf hin, dass Unternehmen geforderte Abschnitte füllen, ohne Substanzielles zu sagen zu haben. Die fast vollkommene Stabilität des Index über die Jahre deutet darauf hin, dass Floskeln den Berichtsstil eines Unternehmens oder seiner Verfasser widerspiegeln und weniger das Thema selbst. Dass Bezifferung und Konkretheit nicht zusammenhängen, bedeutet: „Berichtsqualität“ unter der CSRD ist keine einzelne Eigenschaft. Ein Unternehmen kann ausgiebig beziffern und trotzdem allgemeine Texte schreiben, oder konkrete Texte ohne Zahlen. Maße, die Wörter, Seiten oder angesprochene Datenpunkte zählen, werfen beide Dimensionen zusammen.

Am wichtigsten für die Politik ist vermutlich das Ergebnis zum Lernen. Zwischen den beiden Jahren haben Unternehmen die Abdeckung der Textdatenpunkte verbessert, die der Zahlendatenpunkte kaum. Setzt sich das fort, liefert die CSRD immer vollständigere Texte, während der vergleichbare, quantitative Kern lückenhaft bleibt.

**Folgerungen.** Für die laufende Vereinfachung der ESRS legen die Ergebnisse Vorsicht nahe, wo gekürzt wird. Unternehmen lassen Zahlen weg, nicht Text. Eine Vereinfachung, die vor allem Textdatenpunkte streicht, entfernt, was Unternehmen ohnehin liefern, und lässt unberührt, was sie vermeiden. Umgekehrt könnten Anleitungen und Dateninfrastruktur für Zahlendatenpunkte wichtiger sein als weitere Textanforderungen. Für Prüfer und Nutzer zeigen die Ergebnisse, dass eine Erklärung, die jede Angabepflicht anspricht, trotzdem die Hälfte der verlangten Zahlen schuldig bleiben kann. Für die Forschung zeigen sie, dass Analysen auf Basis numerischer ESRS-Daten systematische Lücken haben werden und dass diese Lücken von rechtlich begründetem Fehlen zu unterscheiden sind.

## 8. Grenzen und weitere Forschung

Die Studie hat klare Grenzen. **Erstens die Stichprobe:** 20 Unternehmen sind wenige, und sie wurden nicht zufällig gezogen. Die Ergebnisse innerhalb der Unternehmen sind belastbar, weil sie bei allen oder fast allen Unternehmen gelten. Dass sich keine Effekte von Größe und Berichtspflicht zeigen, kann aber an der geringen Teststärke liegen. **Zweitens die Messung:** Die Extraktion ist KI-gestützt. Die Übereinstimmung mit der menschlichen Prüfung erreicht die Schwelle bei den Antwortcodes, beim Status noch nicht, und die Fehler häufen sich bei Klimadatenpunkten. Die Ergebnisse werden mit dem überarbeiteten Panel neu berechnet. **Drittens der Floskel-Index:** Er erfasst nur die 352 Datenpunkte, deren Antwortskala die Konkretheit bewertet. **Viertens die verbalen Nullaussagen:** Ihre Einstufung beruht auf einer Stichwortsuche.

Das Projekt wird das Panel auf rund 1.000 Unternehmen erweitern. Das ermöglicht drei Schritte. Erstens können Regressionsmodelle mit Effekten für Unternehmen, Standard und Jahr den Einfluss von Thema, Unternehmen und Zeit trennen, mit einer Inferenz, die der Gruppierung der Einträge Rechnung trägt. Bei wenigen Gruppen, wie bei Fragen auf Länderebene, ist der Wild Cluster Bootstrap angemessen (Cameron, Gelbach and Miller, 2008; MacKinnon and Webb, 2017; Roodman et al., 2019); bei zwei Dimensionen der Abhängigkeit, Unternehmen und Datenpunkten, ist mehrdimensionales Clustering nötig (Cameron, Gelbach and Miller, 2011). Zweitens erlaubt die gestaffelte nationale Umsetzung einen Vergleich desselben Unternehmens vor und nach Einführung einer Berichtspflicht. Drittens wird die Verknüpfung der Kennzahlen mit ESG-Ratings und Analystenabdeckung zeigen, ob Intermediäre Textmenge, Bezifferung oder Konkretheit belohnen.

## 9. Fazit

Die CSRD legt zum ersten Mal fest, welche Fragen eine Nachhaltigkeitserklärung beantworten muss. In den ersten beiden Berichtsjahren beantwortet ein Panel von 20 europäischen Unternehmen die Textfragen weit vollständiger als die Zahlenfragen: Bei jedem Unternehmen fehlen Zahlen häufiger als Worte, im Median um rund 30 Prozentpunkte. Fehlende Zahlen werden oft durch Text ersetzt, rund 30 % der Textantworten bleiben allgemein, und das zweite Jahr hat die Texte verbessert, nicht die Zahlen. Reden ist billig, Zahlen sind knapp. Ob die CSRD vergleichbare Nachhaltigkeitsinformationen liefert, wird weniger vom Umfang des Katalogs abhängen als davon, ob Unternehmen lernen, seinen quantitativen Kern zu füllen.

## Verfügbarkeit von Daten und Code

Das Datenpunkt-Panel, die Kodierregeln und die Auswertungsskripte werden mit der Veröffentlichung zugänglich gemacht. Für die doppelt blinde Begutachtung werden sie hier zurückgehalten. Alle verwendeten Nachhaltigkeitserklärungen sind öffentlich verfügbar.

## Literatur

Bingler, J. A., Kraus, M., Leippold, M., & Webersinke, N. (2022). Cheap talk and cherry-picking: What ClimateBert has to say on corporate climate risk disclosures. *Finance Research Letters, 47*, 102776. https://doi.org/10.1016/j.frl.2022.102776

Brown, S. V., & Tucker, J. W. (2011). Large-sample evidence on firms' year-over-year MD&A modifications. *Journal of Accounting Research, 49*(2), 309–346. https://doi.org/10.1111/j.1475-679X.2010.00396.x

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics, 90*(3), 414–427. https://doi.org/10.1162/rest.90.3.414

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2011). Robust inference with multiway clustering. *Journal of Business & Economic Statistics, 29*(2), 238–249. https://doi.org/10.1198/jbes.2010.07136

Cho, C. H., Michelon, G., Patten, D. M., & Roberts, R. W. (2015). CSR disclosure: The more things change…? *Accounting, Auditing & Accountability Journal, 28*(1), 14–35. https://doi.org/10.1108/AAAJ-12-2013-1549

Christensen, H. B., Hail, L., & Leuz, C. (2021). Mandatory CSR and sustainability reporting: Economic analysis and literature review. *Review of Accounting Studies, 26*(3), 1176–1248. https://doi.org/10.1007/s11142-021-09609-5

Clarkson, P. M., Li, Y., Richardson, G. D., & Vasvari, F. P. (2008). Revisiting the relation between environmental performance and environmental disclosure: An empirical analysis. *Accounting, Organizations and Society, 33*(4–5), 303–327. https://doi.org/10.1016/j.aos.2007.05.003

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104

Dixon, W. J., & Mood, A. M. (1946). The statistical sign test. *Journal of the American Statistical Association, 41*(236), 557–566. https://doi.org/10.1080/01621459.1946.10501898

Donald, S. G., & Lang, K. (2007). Inference with difference-in-differences and other panel data. *The Review of Economics and Statistics, 89*(2), 221–233. https://doi.org/10.1162/rest.89.2.221

Dyer, T., Lang, M., & Stice-Lawrence, L. (2017). The evolution of 10-K textual disclosure: Evidence from Latent Dirichlet Allocation. *Journal of Accounting and Economics, 64*(2–3), 221–245. https://doi.org/10.1016/j.jacceco.2017.07.002

EFRAG (2024). *EFRAG IG 3: List of ESRS Datapoints – Implementation Guidance*. Brussels: EFRAG.

European Commission (2023). Commission Delegated Regulation (EU) 2023/2772 of 31 July 2023 supplementing Directive 2013/34/EU of the European Parliament and of the Council as regards sustainability reporting standards. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg_del/2023/2772/oj

European Commission (2025). Commission Delegated Regulation (EU) 2025/1416 of 11 July 2025 amending Delegated Regulation (EU) 2023/2772 as regards the postponement of the date of application of the disclosure requirements for certain undertakings. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg_del/2025/1416/oj

European Parliament & Council (2022). Directive (EU) 2022/2464 of 14 December 2022 amending Regulation (EU) No 537/2014, Directive 2004/109/EC, Directive 2006/43/EC and Directive 2013/34/EU, as regards corporate sustainability reporting. *Official Journal of the European Union*, L 322, 15–80. http://data.europa.eu/eli/dir/2022/2464/oj

European Parliament & Council (2025). Directive (EU) 2025/794 of 14 April 2025 amending Directives (EU) 2022/2464 and (EU) 2024/1760 as regards the dates from which Member States are to apply certain corporate sustainability reporting and due diligence requirements. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/dir/2025/794/oj

European Parliament & Council (2026). Directive (EU) 2026/470 of 24 February 2026 amending Directives 2006/43/EC, 2013/34/EU, (EU) 2022/2464 and (EU) 2024/1760 as regards certain corporate sustainability reporting requirements and certain corporate sustainability due diligence requirements. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/dir/2026/470/oj

Fiechter, P., Hitz, J.-M., & Lehmann, N. (2022). Real effects of a widespread CSR reporting mandate: Evidence from the European Union's CSR Directive. *Journal of Accounting Research, 60*(4), 1499–1549. https://doi.org/10.1111/1475-679X.12424

Grewal, J., Riedl, E. J., & Serafeim, G. (2019). Market reaction to mandatory nonfinancial disclosure. *Management Science, 65*(7), 3061–3084. https://doi.org/10.1287/mnsc.2018.3099

Hummel, K., & Schlick, C. (2016). The relationship between sustainability performance and sustainability disclosure – Reconciling voluntary disclosure theory and legitimacy theory. *Journal of Accounting and Public Policy, 35*(5), 455–476. https://doi.org/10.1016/j.jaccpubpol.2016.06.001

Lang, M., & Stice-Lawrence, L. (2015). Textual analysis and international financial reporting: Large sample evidence. *Journal of Accounting and Economics, 60*(2–3), 110–135. https://doi.org/10.1016/j.jacceco.2015.09.002

Leuz, C., & Wysocki, P. D. (2016). The economics of disclosure and financial reporting regulation: Evidence and suggestions for future research. *Journal of Accounting Research, 54*(2), 525–622. https://doi.org/10.1111/1475-679X.12115

MacKinnon, J. G., & Webb, M. D. (2017). Wild bootstrap inference for wildly different cluster sizes. *Journal of Applied Econometrics, 32*(2), 233–254. https://doi.org/10.1002/jae.2508

Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *The Annals of Mathematical Statistics, 18*(1), 50–60. https://doi.org/10.1214/aoms/1177730491

Michelon, G., Pilonato, S., & Ricceri, F. (2015). CSR reporting practices and the quality of disclosure: An empirical analysis. *Critical Perspectives on Accounting, 33*, 59–78. https://doi.org/10.1016/j.cpa.2014.10.003

Ni, J., Bingler, J., Colesanti-Senni, C., Kraus, M., Gostlow, G., Schimanski, T., Stammbach, D., Ashraf Vaghefi, S., Wang, Q., Webersinke, N., Wekhof, T., Yu, T., & Leippold, M. (2023). CHATREPORT: Democratizing sustainability disclosure analysis through LLM-based tools. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing: System Demonstrations* (pp. 21–51). https://doi.org/10.18653/v1/2023.emnlp-demo.3

Roodman, D., Nielsen, M. Ø., MacKinnon, J. G., & Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal, 19*(1), 4–60. https://doi.org/10.1177/1536867X19830877

Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of Psychology, 15*(1), 72–101. https://doi.org/10.2307/1412159

Wilcoxon, F. (1945). Individual comparisons by ranking methods. *Biometrics Bulletin, 1*(6), 80–83. https://doi.org/10.2307/3001968
