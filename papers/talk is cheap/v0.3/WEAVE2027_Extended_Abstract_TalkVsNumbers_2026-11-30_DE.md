# Reden ist billig, Zahlen sind knapp: Floskeln und die Zahlenlücke in den ersten CSRD-Berichten

**Themengruppe:** Sustainable Industry (zusätzlich: Digital Transformation)

**Beitragsart:** Extended Abstract, laufende Arbeit

**Schlagwörter:** CSRD; ESRS; Nachhaltigkeitsberichterstattung; Berichtsqualität; Floskeln; quantitative Angaben

*Autorinnen, Autoren, Institutionen und Projektname sind für die doppelt blinde Begutachtung entfernt.*

## Abstract

**Zweck.** Die Corporate Sustainability Reporting Directive (CSRD) verpflichtet Unternehmen, 1.142 Datenpunkte der European Sustainability Reporting Standards (ESRS) zu beantworten. Eine Pflicht kann erzwingen, dass etwas gesagt wird, nicht aber, dass es beziffert oder konkret ist. Wir fragen, ob die ersten ESRS-Berichte eher mit Worten als mit Zahlen antworten und eher mit Floskeln als mit unternehmensspezifischen Angaben.

**Design und Methode.** Eine nachprüfbare, KI-gestützte Extraktion erfasst jeden ESRS-Datenpunkt mit wörtlichem Zitat für 20 europäische Unternehmen in den Geschäftsjahren 2024 und 2025 (47.216 Einträge). Die Kennzahlen werden je Unternehmen berechnet und über die Unternehmen mit Vorzeichen-, Wilcoxon-, Spearman- und Mann-Whitney-Tests geprüft.

**Ergebnisse.** Alle 20 Unternehmen berichten Zahlenangaben im Anwendungsbereich seltener als Textangaben (Median der Lücke 31 Prozentpunkte). Achtzehn Unternehmen beantworten fehlende Zahlen mit Text. Rund 30 % der Textantworten bleiben allgemein, bei 19 von 20 Unternehmen besonders bei Umweltverschmutzung, Wasser und Biodiversität. Von 2024 auf 2025 berichteten 18 Unternehmen mehr ihrer Textangaben, aber nur 13 mehr ihrer Zahlen.

**Originalität und Nutzen.** Qualität wird an jeder Pflichtfrage gemessen, getrennt nach Bezifferung und Konkretheit, die sich als unabhängig erweisen. Für die Vereinfachung der ESRS heißt das: Unternehmen lassen Zahlen weg, nicht Text.

## 1. Einleitung und Forschungsfragen

Die CSRD (European Parliament and Council, 2022) und die ersten ESRS (European Commission, 2023) haben die locker gefasste nichtfinanzielle Erklärung durch einen Katalog von 1.142 Datenpunkten ersetzt (EFRAG, 2024), der Nachhaltigkeitsinformationen vergleichbar machen soll. Vergleichbarkeit hängt davon ab, wie ein Datenpunkt beantwortet wird: Eine Zahl oder eine unternehmensspezifische Beschreibung lässt sich vergleichen, ein allgemeiner Satz nicht. Die Forschung warnt, dass Pflichten leichter Umfang als Inhalt erzeugen (Brown and Tucker, 2011; Dyer, Lang and Stice-Lawrence, 2017), und Klimaangaben wurden als „cheap talk“, also billiges Gerede, bezeichnet (Bingler et al., 2022). Die CSRD erlaubt einen schärferen Test, weil sie vorschreibt, welche Fragen zu beantworten sind und welche Art von Antwort jede Frage verlangt.

Wir stellen vier Fragen. **FF1:** Berichten Unternehmen Zahlenangaben im Anwendungsbereich seltener als Textangaben? **FF2:** Beantworten sie fehlende Zahlen mit Text? **FF3:** Wie konkret sind Textantworten, und hängen Floskeln vom Thema oder vom Unternehmen ab? **FF4:** Entwickeln sich Worte und Zahlen über die Zeit unterschiedlich, und spielen Unternehmensgröße oder eine nationale Berichtspflicht eine Rolle?

## 2. Hintergrund und Erwartungen

Drei Merkmale der ESRS sind wichtig. Nach der **doppelten Wesentlichkeit** liegen Datenpunkte aus Standards, die ein Unternehmen für nicht wesentlich erklärt, außerhalb des Anwendungsbereichs; sie fehlen nicht. **Übergangsbestimmungen** erlauben, bestimmte Datenpunkte in den ersten Jahren wegzulassen; der „Quick Fix“ vom Juli 2025 hat sie ausgeweitet (European Commission, 2025). Und die EFRAG ordnet jedem Datenpunkt einen **Datentyp** zu, sodass die erwartete Form einer Antwort feststeht. Da die Richtlinie (EU) 2026/470 den Anwendungsbereich verengt und eine Vereinfachung der ESRS im Gange ist (European Parliament and Council, 2026), ist die Frage politisch unmittelbar bedeutsam.

Zahlen sind überprüfbar und vergleichbar, aber aufwendig zu erstellen; Text ist billig und flexibel. Die Theorie der freiwilligen Offenlegung sagt harte Angaben von Unternehmen mit guten Ergebnissen voraus, die Legitimitätstheorie weiche, symbolische Angaben von Unternehmen unter Druck (Clarkson et al., 2008; Hummel and Schlick, 2016). Wir erwarten daher innerhalb desselben Unternehmens weniger Zahlen als Worte, Text anstelle fehlender Zahlen, Floskeln bei Nebenthemen und eine schnellere Verbesserung der Text- als der Zahlenangaben.

## 3. Daten und Methode

Die Stichprobe umfasst 20 europäische Unternehmen aus 15 Ländern und ihre Erklärungen für die Geschäftsjahre 2024 und 2025; elf berichteten in beiden Jahren aufgrund einer nationalen Pflicht, acht freiwillig, und eines wechselte 2025 zur Pflicht. Ein fünfstufiges Verfahren, von der Volltexterfassung über die Kodierung durch ein großes Sprachmodell mit wörtlicher Zitatprüfung bis zu einem bei Verstößen abbrechenden Regelwerk, erzeugte 47.216 Einträge, einen je Datenpunkt, Unternehmen und Jahr. Jeder Eintrag trägt einen festen Status: berichtet (50,7 %), nicht wesentlich (20,5 %), nicht berichtet (13,1 %), nicht anwendbar (8,2 %) oder Übergangsfrist (7,5 %). Für 352 Textdatenpunkte unterscheidet ein Antwortcode allgemeine Antworten, die nur bestätigen, dass es eine Richtlinie oder einen Mechanismus gibt, von konkreten. Gegenüber 200 von Menschen geprüften Feldern beträgt Cohens κ 0,834 für die Antwortcodes und 0,777 für den Status (Schwelle 0,80; Cohen, 1960).

Auslassungen werden nur über Datenpunkte im Anwendungsbereich gemessen (wesentlich, anwendbar, nicht aufgeschoben): 22.545 Text- und 6.470 Zahleneinträge. Je Unternehmen berechnen wir die **Zahlenlücke** (Berichtsquote Text minus Berichtsquote Zahl), die **Ersatzquote** (Anteil fehlender Zahlen, die mit Text beantwortet werden) und den **Floskel-Index** (Anteil allgemeiner Antworten). Da Einträge desselben Unternehmens nicht unabhängig sind, behandelt die Inferenz die 20 Unternehmen als Einheiten (Donald and Lang, 2007): Vorzeichen- und Wilcoxon-Tests für Unterschiede innerhalb der Unternehmen (Dixon and Mood, 1946; Wilcoxon, 1945), Spearman-Korrelationen und Mann-Whitney-Tests für Unternehmensmerkmale (Spearman, 1904; Mann and Whitney, 1947).

## 4. Vorläufige Ergebnisse

**Tabelle 1. Hauptergebnisse über die 20 Unternehmen**

| Ergebnis | Unternehmen | Median | p (Vorzeichentest) |
| --- | --- | --- | --- |
| Zahlen seltener berichtet als Text | 20 von 20 | Lücke 30,7 Pp. | < 0,001 |
| Fehlende Zahlen mit Text beantwortet | 18 von 20 | 9,0 % | – |
| Mehr Floskeln bei E2–E4 als bei übrigen Standards | 19 von 20 | +27 Pp. | < 0,001 |
| Berichtsquote Text von 2024 auf 2025 gestiegen | 18 von 20 | +4,4 Pp. | < 0,001 |
| Berichtsquote Zahl von 2024 auf 2025 gestiegen | 13 von 20 | +2,0 Pp. | 0,26 |
| Text stärker verbessert als Zahl | 16 von 20 | +2,4 Pp. | 0,012 |

**FF1: Eine Zahlenlücke von 30 Punkten.** Von allen Textdatenpunkten im Anwendungsbereich sind 86,3 % berichtet, von allen Zahlendatenpunkten 55,9 %. Die Lücke tritt bei jedem Unternehmen auf, mit 8 bis 53 Prozentpunkten, und in jedem Standard mit ausreichend vielen Zahlendatenpunkten; am kleinsten ist sie bei der eigenen Belegschaft (16 Punkte), am größten bei Umweltverschmutzung (51 Punkte). Unternehmen unterscheiden sich vor allem darin, wie weit sie beziffern: Die Berichtsquoten für Zahlen reichen von 34 % bis 78 %, die für Text nur von 74 % bis 94 %.

**FF2: Text statt Zahlen.** Von 2.856 fehlenden Zahlen werden 291 (10 %) mit Text beantwortet, etwa die Hälfte davon mit verbalen Nullaussagen wie „does not engage in political or lobbying activities“ anstelle eines Betrags.

**FF3: Floskeln.** Rund 30 % der Textantworten bleiben allgemein. Zu seinen Emissionszielen schreibt ein Unternehmen nur, es habe sich bereits 2022 das Ziel gesetzt, seine Treibhausgasemissionen zu senken („already set itself the goal of reducing greenhouse gas (GHG) emissions in 2022“); ein anderes will seine absoluten Scope-1- und Scope-2-Emissionen bis 2030 um 28 % gegenüber 2019 senken („committed to reducing its absolute Scope 1 and Scope 2 (location-based) emissions by 28% by 2030 (in comparison with 2019)“). Floskeln häufen sich bei Umweltverschmutzung, Wasser und Biodiversität (Median 56 % gegenüber 27 %), sind aber vor allem eine Eigenschaft des Unternehmens: Der Index reicht von 15 % bis 58 %, und die Rangfolge der Unternehmen bleibt über die Jahre fast gleich (ρ = 0,94).

**FF4: Besser geworden sind die Texte, nicht die Zahlen.** Die Unternehmen haben gelernt zu beschreiben, nicht zu messen (Tabelle 1). Weder die Unternehmensgröße noch eine nationale Pflicht hängen mit einer der Kennzahlen zusammen, und Lücke und Floskel-Index sind voneinander unabhängig (ρ = −0,13).

**Robustheit.** Die Lücke bleibt bei allen 20 Unternehmen positiv, wenn nur Pflicht-Datenpunkte des Katalogs gezählt werden (Median 30 Punkte), wenn verbale Nullaussagen als berichtet gelten (28 Punkte) und in jedem Jahr für sich.

## 5. Beitrag und Folgerungen

Bezifferung und Konkretheit sind getrennte Dimensionen der Berichtsqualität, die Maße zusammenwerfen, wenn sie Wörter, Seiten oder angesprochene Datenpunkte zählen. Sichtbar werden die Muster nur, weil rechtlich begründetes Fehlen von Auslassungen getrennt wird. Für die Vereinfachung der ESRS legen die Befunde Vorsicht nahe, wo gekürzt wird: Wer vor allem Textdatenpunkte streicht, kürzt, was Unternehmen liefern, und behält, was sie vermeiden.

## 6. Grenzen und nächste Schritte

Die Stichprobe ist klein und nicht zufällig gezogen, und die KI-gestützte Kodierung erreicht die Zuverlässigkeitsschwelle bei den Antwortcodes, beim Status noch nicht; das Full Paper berechnet alle Ergebnisse mit einem überarbeiteten Panel neu. Eine Erweiterung auf rund 1.000 Unternehmen wird Regressionsmodelle mit Effekten für Unternehmen, Standard und Jahr erlauben, eine Inferenz für wenige Gruppen (Cameron, Gelbach and Miller, 2008) sowie Vergleiche derselben Unternehmen vor und nach Einführung einer nationalen Berichtspflicht.

## Literatur

Bingler, J. A., Kraus, M., Leippold, M., & Webersinke, N. (2022). Cheap talk and cherry-picking: What ClimateBert has to say on corporate climate risk disclosures. *Finance Research Letters, 47*, 102776. https://doi.org/10.1016/j.frl.2022.102776

Brown, S. V., & Tucker, J. W. (2011). Large-sample evidence on firms' year-over-year MD&A modifications. *Journal of Accounting Research, 49*(2), 309–346. https://doi.org/10.1111/j.1475-679X.2010.00396.x

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics, 90*(3), 414–427. https://doi.org/10.1162/rest.90.3.414

Clarkson, P. M., Li, Y., Richardson, G. D., & Vasvari, F. P. (2008). Revisiting the relation between environmental performance and environmental disclosure: An empirical analysis. *Accounting, Organizations and Society, 33*(4–5), 303–327. https://doi.org/10.1016/j.aos.2007.05.003

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104

Dixon, W. J., & Mood, A. M. (1946). The statistical sign test. *Journal of the American Statistical Association, 41*(236), 557–566. https://doi.org/10.1080/01621459.1946.10501898

Donald, S. G., & Lang, K. (2007). Inference with difference-in-differences and other panel data. *The Review of Economics and Statistics, 89*(2), 221–233. https://doi.org/10.1162/rest.89.2.221

Dyer, T., Lang, M., & Stice-Lawrence, L. (2017). The evolution of 10-K textual disclosure: Evidence from Latent Dirichlet Allocation. *Journal of Accounting and Economics, 64*(2–3), 221–245. https://doi.org/10.1016/j.jacceco.2017.07.002

EFRAG (2024). *EFRAG IG 3: List of ESRS Datapoints – Implementation Guidance*. Brussels: EFRAG.

European Commission (2023). Commission Delegated Regulation (EU) 2023/2772 of 31 July 2023 supplementing Directive 2013/34/EU of the European Parliament and of the Council as regards sustainability reporting standards. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg_del/2023/2772/oj

European Commission (2025). Commission Delegated Regulation (EU) 2025/1416 of 11 July 2025 amending Delegated Regulation (EU) 2023/2772 as regards the postponement of the date of application of the disclosure requirements for certain undertakings. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg_del/2025/1416/oj

European Parliament & Council (2022). Directive (EU) 2022/2464 of 14 December 2022 amending Regulation (EU) No 537/2014, Directive 2004/109/EC, Directive 2006/43/EC and Directive 2013/34/EU, as regards corporate sustainability reporting. *Official Journal of the European Union*, L 322, 15–80. http://data.europa.eu/eli/dir/2022/2464/oj

European Parliament & Council (2026). Directive (EU) 2026/470 of 24 February 2026 amending Directives 2006/43/EC, 2013/34/EU, (EU) 2022/2464 and (EU) 2024/1760 as regards certain corporate sustainability reporting requirements and certain corporate sustainability due diligence requirements. *Official Journal of the European Union*, L series. http://data.europa.eu/eli/dir/2026/470/oj

Hummel, K., & Schlick, C. (2016). The relationship between sustainability performance and sustainability disclosure – Reconciling voluntary disclosure theory and legitimacy theory. *Journal of Accounting and Public Policy, 35*(5), 455–476. https://doi.org/10.1016/j.jaccpubpol.2016.06.001

Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *The Annals of Mathematical Statistics, 18*(1), 50–60. https://doi.org/10.1214/aoms/1177730491

Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of Psychology, 15*(1), 72–101. https://doi.org/10.2307/1412159

Wilcoxon, F. (1945). Individual comparisons by ranking methods. *Biometrics Bulletin, 1*(6), 80–83. https://doi.org/10.2307/3001968
