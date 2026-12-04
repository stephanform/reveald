# Talk Is Cheap, Numbers Are Scarce: Boilerplate and the Quantification Gap in First-Year CSRD Reports

**Thematic Interest Group:** Sustainable Industry (secondary: Digital Transformation)

**Submission type:** Extended Abstract, work in progress

**Keywords:** CSRD; ESRS; sustainability reporting; disclosure quality; boilerplate; quantitative disclosure; wild cluster bootstrap

*Authors, affiliations and the project name are withheld for double-blind review.*

*Einfach erklärt: Der Titel heißt etwa „Reden ist billig, Zahlen sind knapp: Floskeln und die Zahlenlücke in den ersten CSRD-Berichten“. Wir reichen den Beitrag in der Themengruppe „Nachhaltige Industrie“ ein, weil es um das wichtigste EU-Instrument für nachhaltiges Wirtschaften geht. Zweite Themengruppe ist „Digitale Transformation“, weil wir die Berichte mit KI-Unterstützung auswerten. Die Namen der Autorinnen und Autoren fehlen absichtlich, weil die Gutachter nicht wissen sollen, von wem der Text stammt.*

## Abstract

**Purpose.** The Corporate Sustainability Reporting Directive (CSRD) obliges firms to answer a catalogue of 1,142 ESRS datapoints, most of them narrative. A mandate can enforce that something is said, but not that it is specific or quantified. We ask whether first-year ESRS statements fill the mandated catalogue with words rather than numbers, and with generic rather than firm-specific words.

*Einfach erklärt: Viele große Unternehmen in der EU müssen nach festen Regeln über Nachhaltigkeit berichten. Die Regeln heißen CSRD (das Gesetz) und ESRS (die Standards mit 1.142 einzelnen Angaben, meist Text). Eine Pflicht kann erzwingen, dass etwas gesagt wird. Sie kann aber nicht erzwingen, dass es konkret ist oder mit Zahlen belegt wird. Wir fragen deshalb: Füllen Unternehmen den Pflichtkatalog lieber mit Worten als mit Zahlen, und lieber mit allgemeinen Floskeln als mit konkreten Angaben?*

**Design.** We use a frozen, source-anchored panel of 20 European firms × FY2024 and FY2025 (40 company-years, 47,216 datapoint records) built with an auditable, AI-assisted extraction. Every record carries a closed presence value and, for narrative datapoints, a closed answer code. We derive a *quantification gap*, a *substitution rate* and a *boilerplate index*, estimate them in linear probability models at the datapoint level, and base all inference on a wild cluster bootstrap with firms as clusters (Cameron, Gelbach and Miller, 2008), because conventional cluster-robust standard errors are unreliable with only 20 clusters.

*Einfach erklärt: Grundlage sind die Berichte von 20 europäischen Unternehmen für die Jahre 2024 und 2025, also 40 Berichte mit zusammen 47.216 Einträgen. Die Einträge wurden mit KI-Unterstützung erfasst, und jede Angabe ist mit einem wörtlichen Zitat belegt. Wir bilden drei Kennzahlen: die Zahlenlücke, die Ersatzquote und den Floskel-Index. Die Angaben eines Unternehmens hängen zusammen, weil dasselbe Unternehmen sie schreibt. Mit nur 20 Unternehmen würden übliche statistische Tests deshalb zu oft einen Effekt melden, wo keiner ist. Wir verwenden darum ein Verfahren, das genau für wenige Gruppen entwickelt wurde: den „Wild Cluster Bootstrap“.*

**Findings.** Of the datapoints a firm owes (material, in scope, not deferred), numeric datapoints are reported 30.5 percentage points less often than narrative ones (95 % wild-bootstrap CI 25.5–35.4), and the gap persists within firms and standards. One in ten missing numbers is replaced by a prose answer (10.2 %, CI 6.3–14.2). 31 % of positive narrative answers are generic (CI 26–37), 21 points more in pollution, water and biodiversity than elsewhere. From FY2024 to FY2025 firms reported 5.4 points more of their owed narrative datapoints (CI 3.2–7.8) but no more numbers (+1.0, CI −1.1–3.0). The second reporting year improved the words, not the numbers.

*Einfach erklärt: Pflichtzahlen werden rund 30 Prozentpunkte seltener berichtet als Pflichttexte, und das gilt auch innerhalb desselben Unternehmens und desselben Themas. Bei jeder zehnten fehlenden Zahl steht stattdessen ein Text. Knapp ein Drittel der Textantworten bleibt allgemein, bei Umweltverschmutzung, Wasser und Biodiversität deutlich mehr. Im zweiten Jahr wurden mehr Pflichttexte berichtet, aber nicht mehr Pflichtzahlen. Die Angaben in Klammern („CI“) sind Vertrauensbereiche: In diesem Bereich liegt der wahre Wert mit hoher Wahrscheinlichkeit.*

**Originality.** The study measures disclosure quality at the level of the individual mandated datapoint rather than by text statistics, separates quantification from specificity, which turn out to be unrelated, and shows how few-cluster inference changes the picture: an apparent size effect does not survive the wild cluster bootstrap.

*Einfach erklärt: Neu ist dreierlei. Wir messen die Qualität an jeder einzelnen Pflichtfrage und nicht nur über Wörter oder Seiten. Wir zeigen, dass „mit Zahlen berichten“ und „konkret formulieren“ zwei verschiedene Dinge sind, die nicht zusammenhängen. Und wir zeigen, wie wichtig das richtige Prüfverfahren bei wenigen Unternehmen ist: Ein scheinbarer Befund, dass größere Unternehmen mehr Zahlen liefern, verschwindet, sobald man richtig rechnet.*

## 1. Introduction and research questions

With the CSRD (Directive (EU) 2022/2464) and the first set of European Sustainability Reporting Standards (ESRS, Delegated Regulation (EU) 2023/2772), sustainability reporting became a mandated catalogue of datapoints. The first statements cover fiscal year 2024. The regime is meant to make information comparable and decision-useful. Comparability, however, depends less on whether a datapoint is addressed than on how: a quantified figure and a firm-specific description can be compared across firms, a generic sentence cannot.

Disclosure research has long warned that mandates can produce volume without content. Text-based studies show that boilerplate rises when disclosure becomes routine (Brown and Tucker, 2011; Dyer, Lang and Stice-Lawrence, 2017), and climate-related disclosures in particular have been described as "cheap talk" (Bingler et al., 2022). The CSRD is a critical test of this concern, because it prescribes for the first time *which* questions must be answered, so that the quality of each answer can be judged against the question itself.

*Einfach erklärt: Seit dem Geschäftsjahr 2024 gibt es einen festen Katalog von Pflichtangaben. Er soll Berichte vergleichbar machen. Vergleichbar ist eine Angabe aber nur, wenn sie eine Zahl oder eine konkrete Beschreibung enthält. Ein allgemeiner Satz wie „Wir nehmen Klimaschutz ernst“ lässt sich nicht vergleichen. Die Forschung weiß schon länger, dass Pflichten zu mehr Text ohne mehr Inhalt führen können. Bei Klimaangaben spricht man von „cheap talk“, also billigem Gerede. Die CSRD ist ein guter Test dafür, weil zum ersten Mal genau festgelegt ist, welche Fragen beantwortet werden müssen. So kann man jede Antwort an ihrer Frage messen.*

The paper addresses four questions:

1. **RQ1 (quantification gap):** Do firms report owed narrative datapoints more completely than owed numeric datapoints, and does the gap persist within firms and standards?
2. **RQ2 (substitution):** When an owed number is missing, do firms answer the datapoint in prose instead?
3. **RQ3 (boilerplate):** How specific are narrative answers, and is boilerplate a property of topics or of firms?
4. **RQ4 (dynamics and determinants):** Do the first two reporting years differ for words and numbers, and are the quantification gap and boilerplate related to each other, to firm size or to the reporting mandate?

The answers prepare a substantive follow-up question (RQ5, full paper): do capital-market intermediaries, in particular ESG ratings, reward the volume of narrative disclosure or its quantification and specificity?

*Einfach erklärt: Wir stellen vier Forschungsfragen. Erstens: Werden Pflichttexte vollständiger berichtet als Pflichtzahlen, auch innerhalb desselben Unternehmens und Themas? Zweitens: Steht dort, wo eine Zahl fehlt, stattdessen ein Text? Drittens: Wie konkret sind die Textantworten, und hängt das eher vom Thema oder vom Unternehmen ab? Viertens: Wie unterscheiden sich die beiden Berichtsjahre bei Texten und Zahlen, und spielen Unternehmensgröße oder gesetzliche Pflicht eine Rolle? Eine fünfte Frage folgt im vollständigen Aufsatz: Belohnen ESG-Ratings viel Text oder Zahlen und konkrete Angaben?*

## 2. Background and related work

**Disclosure quality versus quantity.** Voluntary disclosure theory predicts that firms with good performance disclose hard, verifiable information, while legitimacy theory predicts soft, symbolic disclosure by poor performers (Clarkson et al., 2008; Hummel and Schlick, 2016). Studies of sustainability reports therefore separate quantity from quality, but usually measure quality with researcher-built indices over a few dozen items (Michelon, Pilonato and Ricceri, 2015).

*Einfach erklärt: Zwei Theorien sagen Unterschiedliches voraus. Nach der einen berichten Unternehmen mit guten Ergebnissen gern harte, überprüfbare Zahlen, weil sie damit glänzen können. Nach der anderen schreiben Unternehmen mit schlechten Ergebnissen eher weiche, beschönigende Texte, um ihr Ansehen zu wahren. Die Forschung trennt deshalb Menge und Qualität, misst Qualität aber meist mit selbst gebauten Punktelisten über wenige Merkmale.*

**Boilerplate.** In financial reporting, boilerplate is measured by recurring phrases and year-over-year similarity (Brown and Tucker, 2011; Lang and Stice-Lawrence, 2015; Dyer, Lang and Stice-Lawrence, 2017). These measures capture standardised language, but not whether a passage actually answers a specific question. For sustainability text, ClimateBERT identifies unspecific climate commitments at passage level (Bingler et al., 2022).

*Einfach erklärt: „Boilerplate“ bezeichnet Standardtext, der sich in vielen Berichten oder von Jahr zu Jahr wiederholt. Bisher misst man das vor allem über wiederkehrende Formulierungen. So erkennt man Standardsprache, aber nicht, ob eine Textstelle eine bestimmte Frage tatsächlich beantwortet. Es gibt auch KI-Modelle wie ClimateBERT, die unkonkrete Klimaversprechen in Textabschnitten erkennen.*

**Gap.** The ESRS make a different measurement possible. Each datapoint is a defined question, typed by EFRAG as narrative (58 % of the catalogue), semi-narrative (15 %) or numeric (22 %). Specificity can therefore be judged per question, and a missing number can be distinguished from a missing answer. Existing work neither uses the mandated catalogue as the unit of analysis nor separates absence that is legally justified (not material, phase-in) from absence that is not. Early CSRD samples are also necessarily small in the number of firms, so inference has to account for few clusters.

*Einfach erklärt: Die ESRS erlauben eine neue Art der Messung. Jede Pflichtangabe ist eine genau festgelegte Frage, und zu jeder steht fest, ob sie mit Text (58 Prozent), teilweise mit Text (15 Prozent) oder mit einer Zahl (22 Prozent) zu beantworten ist. Man kann also je Frage beurteilen, wie konkret die Antwort ist, und eine fehlende Zahl von einer ganz fehlenden Antwort unterscheiden. Bisherige Studien tun das nicht und unterscheiden auch nicht, ob eine Angabe erlaubterweise fehlt oder ohne Grund. Hinzu kommt: Frühe CSRD-Studien umfassen zwangsläufig wenige Unternehmen, und die Statistik muss das berücksichtigen.*

## 3. Research design, data and method

**Data.** We use the frozen panel version 2 of an ESRS extraction project: 20 firms from 17 European countries, FY2024 and FY2025, 40 company-years and 47,216 datapoint records (1,142 EFRAG IG 3 datapoints per company-year, plus repeated minimum-disclosure items in three pilot firms). 23 company-years were reported under a national mandate and 17 voluntarily. Each record carries a verbatim quote verified against the report, a page, and a closed *presence* value (reported, not material, phase-in, not disclosed, not applicable). Nothing is computed during extraction; numbers are recorded as printed.

*Einfach erklärt: Wir nutzen den eingefrorenen Datenstand „Version 2“: 20 Unternehmen aus 17 europäischen Ländern, je zwei Jahre, also 40 Berichte. 23 davon wurden aufgrund einer gesetzlichen Pflicht erstellt, 17 freiwillig. Zu jeder der 1.142 Angaben ist festgehalten, ob sie berichtet wurde oder warum nicht, mit Seite und wörtlichem Zitat. Die KI rechnet nichts selbst aus, sondern übernimmt Zahlen so, wie sie gedruckt sind.*

**Owed datapoints.** Measures of omission are computed only over datapoints a firm owes: those coded *reported* or *not disclosed*. Datapoints declared not material, deferred under a phase-in provision or not applicable are excluded, so legal reliefs are not counted as omissions. This yields 22,545 owed narrative and 6,470 owed numeric records.

*Einfach erklärt: Wir zählen nur Angaben, die ein Unternehmen wirklich machen muss. Wenn ein Thema für das Unternehmen unwichtig ist, eine Übergangsfrist gilt oder die Angabe nicht zutrifft, lassen wir sie weg. So zählt eine erlaubte Lücke nicht als Versäumnis. Übrig bleiben 22.545 Pflichttexte und 6.470 Pflichtzahlen.*

**Measures.**

| Measure | Definition | Observations |
| --- | --- | --- |
| Quantification gap | difference in the probability of being reported between owed numeric and owed narrative datapoints | 29,015 owed records |
| Substitution rate | share of not-disclosed numeric datapoints for which the report prints a prose answer at the place of the number | 2,856 records |
| Boilerplate index (BI) | share of generic codes among positive answers on the 352 datapoints whose closed answer domain grades specificity (*generic* vs *specific*/*detailed*; *yes, generic only* vs *yes, specific mechanism*) | 7,296 answers |

The boilerplate index rests on the coded answer, not on wording: an answer is *generic* if it confirms that a policy, process or mechanism exists without describing it for the firm.

*Einfach erklärt: Die Tabelle beschreibt unsere drei Kennzahlen. Die Zahlenlücke gibt an, um wie viel seltener eine Pflichtzahl berichtet wird als ein Pflichttext. Die Ersatzquote gibt an, wie oft bei einer fehlenden Zahl stattdessen ein Text steht. Der Floskel-Index zeigt, welcher Anteil der Antworten allgemein bleibt. Eine Antwort gilt als allgemein, wenn sie nur bestätigt, dass es eine Richtlinie oder ein Verfahren gibt, ohne zu beschreiben, wie es im Unternehmen aussieht. Ein Beispiel: „Wir haben ein Verfahren zur Einbindung unserer Beschäftigten“ ist allgemein. „Der Betriebsrat stimmt jedem Personalziel vorab zu“ ist konkret.*

**Estimation.** All measures are estimated as linear probability models by OLS at the level of the datapoint record. The quantification gap is the coefficient of a numeric-datapoint indicator, first without controls and then with fixed effects for the twelve standards, the 20 firms and the year, so that it compares numeric and narrative datapoints within the same firm and standard. The change between the years is estimated separately for narrative and numeric datapoints with the same fixed effects; their difference is the interaction *numeric × FY2025*. Rates (substitution, boilerplate) are regressions on a constant. Questions about firm characteristics (size, mandate) and the relation between the two indicators are estimated at the company-year level (N = 40).

*Einfach erklärt: Wir rechnen mit einfachen Regressionen auf der Ebene jeder einzelnen Angabe. Für die Zahlenlücke vergleichen wir Zahl- und Textangaben erst ohne weitere Berücksichtigung, dann nur innerhalb desselben Unternehmens, desselben Themas und desselben Jahres (sogenannte „feste Effekte“). So ist ausgeschlossen, dass die Lücke nur entsteht, weil manche Unternehmen oder Themen besonders viele Zahlenangaben haben. Für den Vergleich der Jahre messen wir getrennt, wie sich Text- und Zahlenangaben verändert haben, und prüfen, ob sich die beiden Veränderungen unterscheiden. Fragen zu Größe und Berichtspflicht prüfen wir auf der Ebene der 40 Berichte.*

**Inference with few clusters.** Records of the same firm are not independent, so errors are clustered by firm. With G = 20 clusters, conventional cluster-robust (CRVE) t-tests over-reject. We therefore use the wild cluster bootstrap-t with the null hypothesis imposed (WCR; Cameron, Gelbach and Miller, 2008): residuals of the restricted model are multiplied by Rademacher weights drawn per firm, B = 99,999 replications with a fixed seed, and the bootstrap t-statistics are compared with the observed one. Confidence intervals are obtained by inverting the bootstrap test (Roodman et al., 2019). We report CRVE p-values with G − 1 degrees of freedom alongside for comparison. With 14 tests, the main results are also checked against a Bonferroni threshold of 0.0036.

*Einfach erklärt: Die rund 29.000 Angaben stammen nur von 20 Unternehmen, und Angaben desselben Unternehmens ähneln sich. Statistisch hat man deshalb eher 20 als 29.000 unabhängige Beobachtungen. Übliche Verfahren berücksichtigen das bei so wenigen Unternehmen nicht ausreichend und melden zu oft einen Effekt. Der Wild Cluster Bootstrap löst das so: Am Computer werden 99.999 künstliche Datensätze erzeugt, in denen es den geprüften Effekt nicht gibt. Dabei wird für jedes Unternehmen per Münzwurf entschieden, ob seine Abweichungen vom Modell mit +1 oder −1 multipliziert werden. Man prüft dann, wie oft in diesen künstlichen Daten ein so großer Effekt zufällig entsteht wie in den echten. Ist das sehr selten, ist der Effekt echt. Weil wir 14 Tests rechnen, prüfen wir die Hauptergebnisse zusätzlich gegen eine strengere Schwelle (Bonferroni-Korrektur), damit nicht allein durch die Zahl der Tests ein Zufallstreffer dabei ist.*

**Reliability.** The underlying codes were checked against a human-adjudicated random sample of 200 fields (10 reports × 20 fields, stratified by risk). Agreement on the answer code, which carries the boilerplate index, reaches κ = 0.834 (95 % CI 0.718–0.943) and meets the pre-registered threshold of 0.80. Agreement on presence, which carries the quantification gap, is κ = 0.777 (0.710–0.843) and misses it; the weighted field error rate is 12.9 % (6.1–19.6 %) against a threshold of 5 %. The bootstrap captures sampling uncertainty, not this measurement error; the quantification gap is therefore reported with this caveat and will be re-measured on the revised panel.

*Einfach erklärt: Ein Mensch hat 200 zufällig gezogene Einträge direkt im Bericht nachgeprüft. Als Maß dient Cohens Kappa (κ): 1 bedeutet perfekte Übereinstimmung zwischen KI und Mensch, 0 nur Zufall; vorab festgelegt war die Schwelle 0,8. Bei der Frage, wie konkret eine Antwort ist, liegt die Übereinstimmung mit 0,834 darüber; der Floskel-Index steht also auf gutem Grund. Bei der Frage, ob eine Angabe berichtet wurde oder warum sie fehlt, liegt sie mit 0,777 knapp darunter, und 12,9 Prozent der Einträge hatten einen Fehler. Wichtig: Der Bootstrap erfasst nur die Unsicherheit, die durch die Auswahl der Unternehmen entsteht, nicht diese Erfassungsfehler. Die Zahlenlücke wird deshalb nach den Korrekturen neu gemessen.*

## 4. Preliminary findings

The table summarises the inferential results; all confidence intervals and p-values come from the wild cluster bootstrap (G = 20 firms).

| Question | Estimate | 95 % WCR CI | p (WCR) | p (CRVE) |
| --- | --- | --- | --- | --- |
| RQ1 gap, numeric vs narrative, raw | −30.5 pp | −35.4 to −25.5 | < 0.001 | < 0.001 |
| RQ1 gap, with firm, standard and year FE | −30.6 pp | −35.0 to −26.1 | < 0.001 | < 0.001 |
| RQ2 substitution rate | 10.2 % | 6.3 to 14.2 | < 0.001 | < 0.001 |
| RQ3 boilerplate index | 31.2 % | 25.9 to 36.5 | < 0.001 | < 0.001 |
| RQ3 E2–E4 vs other standards, firm FE | +21.2 pp | 12.4 to 29.2 | < 0.001 | < 0.001 |
| RQ3 change in BI 2024→2025, firm FE | −1.4 pp | −4.1 to 1.0 | 0.37 | 0.31 |
| RQ4 change 2024→2025, narrative, FE | +5.4 pp | 3.2 to 7.8 | < 0.001 | < 0.001 |
| RQ4 change 2024→2025, numeric, FE | +1.0 pp | −1.1 to 3.0 | 0.35 | 0.35 |
| RQ4 difference (numeric × FY2025), FE | −4.5 pp | −7.0 to −2.0 | < 0.001 | 0.001 |
| RQ4 gap on log headcount (N = 40) | −2.2 pp | −6.3 to 1.3 | 0.21 | 0.20 |
| RQ4 gap, mandated vs voluntary (N = 40) | +2.8 pp | −4.6 to 10.5 | 0.49 | 0.46 |
| RQ4 BI, mandated vs voluntary (N = 40) | −3.2 pp | −14.8 to 8.0 | 0.56 | 0.55 |
| RQ4 BI on gap (N = 40) | −0.15 | −0.92 to 0.33 | 0.51 | 0.49 |

*Einfach erklärt: Die Tabelle fasst alle Tests zusammen. „Estimate“ ist der gemessene Effekt, „pp“ steht für Prozentpunkte. „CI“ ist der Vertrauensbereich: Schließt er die Null nicht ein, ist der Effekt statistisch gesichert. „p“ gibt an, wie wahrscheinlich ein so großer Effekt rein zufällig wäre; unter 0,05 gilt er als gesichert. Die Spalte „p (WCR)“ stammt aus dem Wild Cluster Bootstrap, die Spalte „p (CRVE)“ aus dem üblichen Verfahren, zum Vergleich. Gesichert sind die Zahlenlücke, die Ersatzquote, die Floskeln, der Themenunterschied und der Unterschied zwischen Text- und Zahlenentwicklung. Nicht gesichert sind alle Effekte von Größe und Berichtspflicht.*

**RQ1: A quantification gap of 30 percentage points.** Of all owed narrative datapoints, 86.3 % are reported, of all owed numeric datapoints 55.9 %. The gap of 30.5 points (CI 25.5–35.4) is virtually unchanged when firm, standard and year fixed effects are added (30.6 points), so it is not an artefact of firms or topics with many numeric datapoints. Descriptively, it appears in every standard with enough numeric datapoints:

| Standard | Owed numeric records | Reported, narrative | Reported, numeric | Gap (pp) |
| --- | --- | --- | --- | --- |
| E1 Climate | 2,628 | 86.7 % | 57.6 % | 29 |
| S1 Own workforce | 1,672 | 87.9 % | 71.6 % | 16 |
| ESRS 2 General | 608 | 88.8 % | 48.2 % | 41 |
| E5 Circular economy | 410 | 76.3 % | 55.9 % | 20 |
| G1 Business conduct | 378 | 82.4 % | 45.0 % | 37 |
| E2 Pollution | 192 | 70.7 % | 19.3 % | 51 |

The workforce standard, where many figures already exist in HR systems, shows the smallest gap; pollution and the general disclosures show the largest.

*Einfach erklärt: Pflichttexte stehen zu 86 Prozent im Bericht, Pflichtzahlen nur zu 56 Prozent. Die Lücke von gut 30 Prozentpunkten bleibt gleich groß, wenn man nur innerhalb desselben Unternehmens und Themas vergleicht. Sie liegt also nicht daran, dass einzelne Unternehmen oder Themen besonders zahlenlastig sind. Die zweite Tabelle zeigt die Lücke für die wichtigsten Themen. Beim Klima fehlen Zahlen fast 30 Prozentpunkte häufiger als Texte. Am kleinsten ist die Lücke bei den eigenen Beschäftigten, vermutlich weil Personalzahlen ohnehin vorliegen. Am größten ist sie bei Umweltverschmutzung: Dort wird nur jede fünfte Pflichtzahl berichtet.*

**RQ2: Prose replaces numbers.** Of 2,856 owed numeric datapoints that are not disclosed, 291 (10.2 %, CI 6.3–14.2) are answered in prose at the place where the number belongs, for example a description of a target instead of its base-year value. The substitution occurs in 36 of 40 company-years.

*Einfach erklärt: Bei jeder zehnten fehlenden Pflichtzahl steht an ihrer Stelle ein Text. Ein Beispiel: Verlangt ist das Ausgangsjahr eines Klimaziels, berichtet wird aber nur eine Beschreibung des Ziels. Das kommt in 36 von 40 Berichten vor, ist also kein Einzelfall. Auch bei vorsichtiger Rechnung liegt der Anteil zwischen 6 und 14 Prozent.*

**RQ3: Boilerplate is concentrated in peripheral topics and in particular firms.** 31.2 % of positive narrative answers are generic (CI 25.9–36.5). In pollution, water and biodiversity (E2–E4) the share is 21 points higher than in the other standards, and this holds within firms (CI 12.4–29.2). At the same time the firm matters more than the topic: across company-years the index ranges from 13 % to 59 %, 92 % of its variance lies between firms, and the rank correlation between a firm's 2024 and 2025 values is ρ = 0.94 (n = 20). Within firms the index did not change between the years (−1.4 points, p = 0.37).

*Einfach erklärt: Knapp ein Drittel der Textantworten bleibt allgemein. Bei Umweltverschmutzung, Wasser und Biodiversität, also bei Themen, die viele Unternehmen als Nebenthemen sehen, sind es rund 21 Prozentpunkte mehr als bei den übrigen Themen. Das gilt auch innerhalb desselben Unternehmens. Noch wichtiger als das Thema ist aber das Unternehmen: Bei manchen bleiben nur 13 Prozent der Antworten allgemein, bei anderen 59 Prozent. Wer 2024 viele Floskeln schrieb, tat das 2025 fast genauso. Der Schreibstil ist also eine feste Eigenschaft des Unternehmens und hat sich vom ersten zum zweiten Jahr nicht verändert.*

**RQ4: Words improved, numbers did not.** Within firms and standards, the probability that an owed narrative datapoint is reported rose by 5.4 points from FY2024 to FY2025 (CI 3.2–7.8), that of an owed numeric datapoint by an insignificant 1.0 point (CI −1.1–3.0); the difference of 4.5 points is significant (p < 0.001) and survives the Bonferroni threshold. At the company-year level, none of the candidate determinants is significant once inference respects the 20 clusters: neither firm size (p = 0.21), nor a national reporting mandate (gap p = 0.49, boilerplate p = 0.56). The boilerplate index and the quantification gap are unrelated (slope −0.15, CI −0.92–0.33; firm-level ρ = −0.13): firms that write specifically do not necessarily quantify. A negative size–gap correlation that a naive test over 40 company-years would have reported as significant (ρ = −0.34, p = 0.03) does not survive clustering by firm.

*Einfach erklärt: Vom ersten zum zweiten Berichtsjahr haben Unternehmen 5,4 Prozentpunkte mehr Pflichttexte berichtet, bei Pflichtzahlen aber praktisch nichts verbessert. Dieser Unterschied ist gesichert, auch bei strenger Prüfung. Die Unternehmen haben also beim Text dazugelernt, nicht bei den Zahlen. Ob ein Unternehmen groß oder klein ist und ob es gesetzlich berichten muss oder freiwillig berichtet, macht keinen nachweisbaren Unterschied. Floskeln und Zahlenlücke hängen nicht zusammen: Ein Unternehmen kann konkrete Texte schreiben und trotzdem wenige Zahlen liefern. Ein lehrreiches Detail: Ein einfacher Test, der die 40 Berichte als unabhängig behandelt, hätte gemeldet, dass größere Unternehmen mehr Zahlen liefern. Berücksichtigt man, dass je zwei Berichte vom selben Unternehmen stammen, verschwindet dieser Befund.*

## 5. Contribution and relevance

**Conceptual contribution.** The study shows that the response to a disclosure mandate has at least two independent dimensions: quantification and specificity. Measures that count words, pages or addressed datapoints merge them. Because the ESRS define each question, disclosure quality can be measured against the question itself rather than inferred from text statistics.

*Einfach erklärt: Die Studie zeigt, dass gute Berichterstattung mindestens zwei voneinander unabhängige Seiten hat: Zahlen liefern und konkret formulieren. Wer nur Wörter, Seiten oder beantwortete Fragen zählt, wirft beides zusammen. Weil die ESRS jede Frage genau festlegen, kann man die Qualität einer Antwort an ihrer Frage messen.*

**Empirical contribution.** The first two CSRD years show a robust quantification gap of about 30 percentage points within firms and standards, a measurable substitution of numbers by prose, boilerplate concentrated in peripheral environmental topics and in a stable firm-specific style, and learning that is confined to narrative datapoints. These patterns are visible only because legally justified absence (not material, phase-in) is separated from omission; otherwise reliefs would be read as non-compliance.

*Einfach erklärt: Inhaltlich zeigen die ersten beiden Berichtsjahre: Pflichtzahlen fehlen deutlich häufiger als Pflichttexte, fehlende Zahlen werden oft durch Text ersetzt, Floskeln häufen sich bei Umwelt-Nebenthemen und hängen am Stil des Unternehmens, und dazugelernt wurde nur beim Text. Sichtbar wird das nur, weil wir erlaubte Lücken (unwichtiges Thema, Übergangsfrist) von echten Versäumnissen trennen. Sonst würde man gesetzliche Erleichterungen fälschlich als Regelverstoß lesen.*

**Methodological contribution.** The measures rest on closed answer codes with verbatim evidence and a reported error rate, so they can be audited and replicated. The study also illustrates a point that matters for the coming wave of CSRD research: early samples have few firms, and with few clusters conventional inference produces spurious findings. The wild cluster bootstrap removes one such finding here.

*Einfach erklärt: Methodisch stützen sich die Kennzahlen auf feste Antwortkategorien mit wörtlichen Belegen und einer gemessenen Fehlerquote. Andere können sie deshalb nachprüfen und wiederholen. Außerdem zeigt die Studie eine Falle, in die viele der kommenden CSRD-Studien tappen könnten: Mit wenigen Unternehmen liefern übliche Tests Scheinbefunde. Der Wild Cluster Bootstrap hat hier einen solchen Scheinbefund aufgedeckt.*

**Fit with the conference.** The paper addresses the Sustainable Industry theme through the main EU instrument for steering firms towards sustainability, and the Digital Transformation theme through AI-assisted reading of regulatory disclosures. The results matter for the current simplification of the ESRS: if numbers rather than narrative datapoints are left unanswered, reducing the narrative catalogue would remove what firms deliver while keeping what they avoid.

*Einfach erklärt: Der Beitrag passt zu zwei Themen der Konferenz: zu nachhaltiger Industrie, weil es um das wichtigste EU-Instrument für nachhaltiges Wirtschaften geht, und zur digitalen Transformation, weil KI die Berichte liest. Die Ergebnisse sind wichtig für die laufende Vereinfachung der ESRS: Unternehmen lassen vor allem Zahlen weg, nicht Texte. Streicht man nun vor allem Textangaben, entfällt das, was Unternehmen ohnehin liefern, während das bleibt, was sie vermeiden.*

## 6. Limitations and next steps

**Limitations.** The panel covers 20 firms; the wild cluster bootstrap makes inference valid for this number of clusters, but it does not make the sample representative. Three pilot firms were chosen as stress tests and show a lower boilerplate index (22 % vs 33 %). The bootstrap reflects sampling uncertainty, not coding error: the specificity codes meet the reliability threshold, the presence values behind the quantification gap do not yet. Linear probability models are used for transparency; the boilerplate index covers only the 352 datapoints whose answer domain grades specificity. Part of the rise in narrative reporting may reflect the July 2025 amendment of phase-in reliefs, which changes the set of owed datapoints.

*Einfach erklärt: Die Studie hat Grenzen. Der Wild Cluster Bootstrap sorgt dafür, dass die Tests bei 20 Unternehmen korrekt sind. Er macht die 20 Unternehmen aber nicht repräsentativ für alle europäischen Unternehmen. Die drei ersten Unternehmen wurden absichtlich als schwierige Testfälle gewählt und schreiben weniger Floskeln als die übrigen. Fehler bei der Erfassung durch die KI erfasst der Bootstrap nicht; bei der Zahlenlücke sind sie noch zu hoch. Wir verwenden bewusst einfache lineare Modelle, damit die Ergebnisse leicht nachvollziehbar sind. Der Floskel-Index erfasst nur die 352 Angaben, bei denen sich „allgemein oder konkret“ sinnvoll unterscheiden lässt. Außerdem wurden die Übergangsfristen im Juli 2025 geändert. Das verändert, welche Angaben Pflicht sind, und kann einen Teil des Anstiegs im zweiten Jahr erklären.*

**Next steps until the full paper.**

1. Re-estimate all models on the revised panel (version 3) after the corrections from the reliability sample.
2. Extend the panel by a first wave of 60–100 firms, stratified by country, size and national transposition of the CSRD; this also raises the number of clusters.
3. Adapt the inference strategy to the larger panel. With about 1,000 firms, firm-clustered standard errors become reliable, and the wild cluster bootstrap serves as a robustness check for firm-level questions. Effects of the reporting mandate, however, are identified by country and year of national transposition; they will be clustered by country (about 20–27 clusters of very unequal size) and tested with the wild cluster bootstrap, complemented by randomisation inference where only a few countries switch from voluntary to mandatory reporting (MacKinnon and Webb, 2017). Dependence across firms within the same datapoint will be addressed by two-way clustering by firm and datapoint (Cameron, Gelbach and Miller, 2011), and the extraction error measured in the validation sample will be propagated into the estimates, since at this scale it, rather than sampling error, dominates the uncertainty.
4. Address RQ5 by linking the indicators to ESG ratings and analyst coverage: do intermediaries reward narrative volume, quantification or specificity?
5. Validate the boilerplate index against text-based measures (year-over-year similarity, specificity scores) and check the robustness of the results to datapoint fixed effects, logit models and the exclusion of the pilot firms.

*Einfach erklärt: Bis zum vollständigen Aufsatz planen wir fünf Schritte. Erstens rechnen wir alle Modelle mit den korrigierten Daten neu. Zweitens erweitern wir die Daten um 60 bis 100 Unternehmen, ausgewählt nach Land, Größe und Zeitpunkt der nationalen Berichtspflicht; mehr Unternehmen machen die Ergebnisse auch statistisch sicherer. Drittens passen wir die Statistik an die spätere Größe von rund 1.000 Unternehmen an. Bei so vielen Unternehmen genügen für Fragen auf Unternehmensebene die üblichen Verfahren; der Wild Cluster Bootstrap dient dann nur noch zur Absicherung. Anders ist es bei der Frage, ob die gesetzliche Pflicht etwas bewirkt. Diese Pflicht wird je Land eingeführt, also zählen dort nicht 1.000 Unternehmen, sondern nur etwa 20 bis 27 Länder, und die sind sehr unterschiedlich groß. Hier bleibt der Wild Cluster Bootstrap das richtige Verfahren. Wo nur wenige Länder 2025 von freiwilliger zu verpflichtender Berichterstattung wechseln, ergänzen wir ihn um einen Zufallsvergleich (Randomisierungsinferenz): Man prüft, wie oft ein ebenso großer Effekt entstünde, wenn man die Pflicht zufällig anderen Ländern zuweisen würde. Außerdem berücksichtigen wir, dass sich nicht nur Angaben desselben Unternehmens ähneln, sondern auch Antworten verschiedener Unternehmen auf dieselbe Frage; eine schwierige Frage bleibt bei vielen unbeantwortet. Schließlich rechnen wir die gemessenen Erfassungsfehler der KI in die Ergebnisse ein. Bei 1.000 Unternehmen sind sie die größere Unsicherheitsquelle, nicht mehr die Auswahl der Unternehmen. Viertens prüfen wir, ob ESG-Ratings und Analysten eher viel Text oder Zahlen und konkrete Angaben belohnen. Fünftens vergleichen wir den Floskel-Index mit herkömmlichen Textmaßen und prüfen, ob die Ergebnisse auch mit anderen Modellen und ohne die drei Testunternehmen gelten.*

## References

Bingler, J. A., Kraus, M., Leippold, M., & Webersinke, N. (2022). Cheap talk and cherry-picking: What ClimateBERT has to say on corporate climate risk disclosures. *Finance Research Letters, 47*, 102776.

Brown, S. V., & Tucker, J. W. (2011). Large-sample evidence on firms' year-over-year MD&A modifications. *Journal of Accounting Research, 49*(2), 309–346.

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics, 90*(3), 414–427.

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2011). Robust inference with multiway clustering. *Journal of Business & Economic Statistics, 29*(2), 238–249.

Christensen, H. B., Hail, L., & Leuz, C. (2021). Mandatory CSR and sustainability reporting: Economic analysis and literature review. *Review of Accounting Studies, 26*(3), 1176–1248.

Clarkson, P. M., Li, Y., Richardson, G. D., & Vasvari, F. P. (2008). Revisiting the relation between environmental performance and environmental disclosure: An empirical analysis. *Accounting, Organizations and Society, 33*(4–5), 303–327.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46.

Dyer, T., Lang, M., & Stice-Lawrence, L. (2017). The evolution of 10-K textual disclosure: Evidence from Latent Dirichlet Allocation. *Journal of Accounting and Economics, 64*(2–3), 221–245.

EFRAG (2024). *Implementation Guidance IG 3: List of ESRS Datapoints*. Brussels: EFRAG.

European Commission (2023). Commission Delegated Regulation (EU) 2023/2772 supplementing Directive 2013/34/EU as regards sustainability reporting standards. *Official Journal of the European Union*, L 2023/2772.

European Parliament & Council (2022). Directive (EU) 2022/2464 as regards corporate sustainability reporting (CSRD). *Official Journal of the European Union*, L 322, 15–80.

Hummel, K., & Schlick, C. (2016). The relationship between sustainability performance and sustainability disclosure – Reconciling voluntary disclosure theory and legitimacy theory. *Journal of Accounting and Public Policy, 35*(5), 455–476.

Lang, M., & Stice-Lawrence, L. (2015). Textual analysis and international financial reporting: Large sample evidence. *Journal of Accounting and Economics, 60*(2–3), 110–135.

MacKinnon, J. G., & Webb, M. D. (2017). Wild bootstrap inference for wildly different cluster sizes. *Journal of Applied Econometrics, 32*(2), 233–254.

Michelon, G., Pilonato, S., & Ricceri, F. (2015). CSR reporting practices and the quality of disclosure: An empirical analysis. *Critical Perspectives on Accounting, 33*, 59–78.

Roodman, D., MacKinnon, J. G., Nielsen, M. Ø., & Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal, 19*(1), 4–60.

*Einfach erklärt: Das Literaturverzeichnis nennt die zitierten Quellen: die EU-Rechtstexte (CSRD und ESRS), die EFRAG-Liste der Angaben, Studien zu Berichtsqualität und Floskeln in Geschäftsberichten, Arbeiten zur KI-gestützten Auswertung von Nachhaltigkeitsberichten und die Methodenaufsätze zum Wild Cluster Bootstrap und zur Statistik bei wenigen oder mehrfachen Gruppen. Die bibliografischen Angaben sollten vor der Einreichung noch einmal geprüft werden.*
