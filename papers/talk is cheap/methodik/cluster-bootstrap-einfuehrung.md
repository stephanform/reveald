# Cluster Bootstrap – eine Einführung für Einsteiger

*Schritt für Schritt, mit Bezug auf Paneldaten und Staggered DiD (CSRD/NFRD-Transposition)*

---

## Überblick: Kann man sich das punktuell aneignen?

Ja. Man muss dafür keine Ökonometrie-Theorie von Grund auf lernen. Es braucht **vier Bausteine**, aus denen sich die Methode fast von selbst zusammensetzt:

1. Was ein Standardfehler ist
2. Warum abhängige Beobachtungen ein Problem sind
3. Cluster-robuste Standardfehler und ihre Grenzen
4. Die Bootstrap-Idee

Danach folgen der **Cluster Bootstrap** und der **Wild Cluster Bootstrap**.

---

## Baustein 1: Was ein Standardfehler eigentlich ist

Man schätzt eine Regression, zum Beispiel:

> ESG-Score = α + β · (CSRD umgesetzt) + …

Heraus kommt z. B. β̂ = 2,5. Die eigentliche Frage ist: **Wie sehr würde dieser Wert schwanken, wenn ich eine andere Stichprobe aus derselben Welt gezogen hätte?**

Der **Standardfehler (SE)** misst genau diese Schwankung:

- SE klein → β̂ ist verlässlich
- SE groß → die 2,5 könnte auch Zufall sein

Daraus ergeben sich der **t-Wert** (β̂ / SE) und der **p-Wert**.

> **Kernpunkt:** Der Standardfehler ist eine *Schätzung* dieser Schwankung, und diese Schätzung beruht auf Annahmen.

---

## Baustein 2: Das Problem der abhängigen Beobachtungen

Die Standardformel für den SE nimmt an, dass jede Beobachtung **unabhängig** neue Information liefert.

**Beispiel:** 1.000 Firmen aus 10 Ländern. Alle deutschen Firmen erleben dieselbe Gesetzgebung, dieselbe Prüfungspraxis und dieselbe Medienlandschaft. Ihre „Fehler“ in der Regression hängen also zusammen. Effektiv steckt viel weniger unabhängige Information in den Daten, als 1.000 Beobachtungen vermuten lassen.

**Folge:** Die Standardformel hält die Schätzung für präziser, als sie ist. Die Standardfehler werden **zu klein**, und man findet „signifikante“ Effekte, die keine sind (Over-Rejection).

Eine Gruppe zusammenhängender Beobachtungen (hier: ein Land) nennt man **Cluster**.

---

## Baustein 3: Cluster-robuste Standardfehler

Die übliche Lösung: Man erlaubt beliebige Korrelation **innerhalb** eines Clusters und nimmt nur Unabhängigkeit **zwischen** Clustern an.

- Stata: `vce(cluster land)`
- R (`fixest`): `cluster = ~land`

**Der Haken:** Diese Formel funktioniert nur gut, wenn es **viele Cluster** gibt (grobe Faustregel: 40–50 oder mehr). Bei 10 oder 27 Ländern sind auch die cluster-robusten Standardfehler noch zu klein.

→ Hier kommt der Bootstrap ins Spiel.

---

## Baustein 4: Die Bootstrap-Idee (ganz einfach)

Wir kennen „die Welt“ nicht und können nicht beliebig neue Stichproben ziehen. Die Idee:

> **Wir tun so, als wäre unsere Stichprobe die Welt, und ziehen daraus immer wieder neue Stichproben.**

**Mini-Beispiel** mit 5 Zahlen: {3, 7, 2, 9, 4}

| Ziehung (mit Zurücklegen) | Stichprobe      | Mittelwert |
|---------------------------|-----------------|------------|
| 1                         | {7, 7, 2, 4, 9} | 5,8        |
| 2                         | {3, 2, 2, 9, 3} | 3,8        |
| …                         | …               | …          |
| 1.000                     | …               | …          |

Die 1.000 Mittelwerte streuen. **Diese Streuung ist der Standardfehler**, ganz ohne Formel.

---

## Alles zusammen: Der Cluster Bootstrap (Pairs / Block Bootstrap)

Der Cluster Bootstrap verbindet Baustein 2 und 4:

> **Man zieht nicht einzelne Firmen, sondern ganze Länder.**

Ablauf mit 10 Ländern:

1. Ziehe 10 Länder **mit Zurücklegen**, z. B. DE, DE, FR, IT, NL, NL, NL, ES, PL, AT.
2. Nimm **alle** Firmen dieser Länder (die deutschen Firmen also doppelt) und schätze die Regression neu.
3. Notiere β̂*.
4. Wiederhole das B-mal (z. B. 999 oder 9.999).
5. Die Streuung der β̂* liefert Standardfehler und Konfidenzintervalle (z. B. über Perzentile).

Weil ganze Länder gezogen werden, bleibt der Zusammenhang innerhalb eines Landes in jeder Bootstrap-Stichprobe erhalten. Das ist der ganze Trick.

**Problem bei wenigen Clustern:** Liegt der Treatment-Status auf Cluster-Ebene (z. B. Transpositionszeitpunkt je Land), können manche Ziehungen kaum oder gar keine behandelten Einheiten enthalten, oder nur Länder mit demselben Umsetzungszeitpunkt. Die Schätzung wird dann instabil oder ist nicht identifiziert.

---

## Der letzte Schritt: Wild Cluster Bootstrap

*(Cameron, Gelbach & Miller 2008; heute Standard bei wenigen Clustern)*

Idee: **Die Länder bleiben alle drin, stattdessen werden die Residuen „durchgeschüttelt“.**

### Einfache Version

1. Schätze das Modell und berechne für jede Firma das **Residuum**, also den Teil, den das Modell nicht erklärt.
2. Wirf für jedes **Land** eine Münze: Kopf heißt +1, Zahl heißt −1.
3. Multipliziere die Residuen **aller** Firmen dieses Landes mit diesem Vorzeichen.
4. Baue daraus neue, „künstliche“ ESG-Scores und schätze neu.
5. 1.000-mal wiederholen.

**Intuition:** Wenn der Länderschock von Deutschland genauso gut hätte negativ statt positiv ausfallen können, simuliert die Münze genau diese Unsicherheit. Weil alle Länder in jeder Runde drin bleiben, ist der Effekt immer schätzbar.

### Etwas technischere Version (so, wie es die Software macht)

1. Schätze das Modell **unter der Nullhypothese**, z. B. mit β = 0 (restringiert, „WCR“). Daraus erhält man die angepassten Werte ŷ⁰ und die Residuen û⁰.
2. Ziehe für jeden Cluster g ein Gewicht v_g, meist **Rademacher**: +1 oder −1, jeweils mit Wahrscheinlichkeit 0,5.
3. Neue abhängige Variable: **y\* = ŷ⁰ + v_g · û⁰**. Alle Residuen eines Clusters bekommen dasselbe Vorzeichen.
4. Schätze das volle Modell mit y\* und berechne die **t-Statistik** t\* (mit cluster-robusten SE).
5. B-mal wiederholen. Der **p-Wert** ist der Anteil der |t\*|, die mindestens so groß sind wie das beobachtete |t|.

### Warum das funktioniert

- Das Design (X, Treatment-Zuordnung) bleibt fix, also gibt es immer behandelte Einheiten.
- Durch dasselbe Gewicht je Cluster bleibt die Korrelation innerhalb der Cluster erhalten.
- Bootstrappt wird die **t-Statistik** (asymptotisch pivotal) statt β̂ selbst. Das verbessert die Testgröße in kleinen Stichproben (Asymptotic Refinement).
- Die Restriktion unter H₀ verbessert die Testgröße zusätzlich (MacKinnon & Webb).

---

## Praktische Hinweise

| Aspekt                      | Empfehlung                                                                                                   |
|-----------------------------|--------------------------------------------------------------------------------------------------------------|
| Ab wann nötig?              | Ab etwa < 30–50 Clustern sind normale Cluster-SE zu klein                                                    |
| Sehr wenige Cluster (< ~12) | Rademacher hat nur 2^G Kombinationen, deshalb **Webb-6-Punkt-Gewichte** nutzen                               |
| Wenige *behandelte* Cluster | Auch der Wild Bootstrap stößt an Grenzen (MacKinnon & Webb 2017, 2018), Ergebnisse vorsichtig interpretieren |
| Konfidenzintervalle         | Durch Testinversion (alle β₀, die nicht verworfen werden)                                                    |
| Software                    | Stata: `boottest`; R: `fwildclusterboot`; Python: `wildboottest`                                             |

---

## Bezug zum CSRD/NFRD-Projekt

- Die Transposition variiert **auf Länderebene**, also ist das Land die natürliche Cluster-Ebene.
- Mit etwa 27 EU-Staaten (ggf. plus EWR) liegt genau der Fall „wenige Cluster“ vor.
- Übliche Wahl: **Wild Cluster Bootstrap-t (restricted, ggf. Webb-Gewichte)**.
- Bei Staggered-DiD-Schätzern wie **Callaway & Sant'Anna** ist in den Implementierungen oft schon ein Multiplier Bootstrap auf Cluster-Ebene eingebaut, der nach derselben Logik arbeitet.

---

## Welche Grundlagen braucht man?

**Notwendig:**

- OLS-Regression lesen und interpretieren können
- Standardfehler, t-Wert und p-Wert verstehen (Baustein 1)
- Die Idee der Stichprobenverteilung („was wäre bei einer anderen Stichprobe?“)
- Fixed Effects und DiD in Grundzügen

**Nicht notwendig:**

- Asymptotische Theorie, Beweise, Edgeworth-Entwicklungen
- Die Formeln der Bootstrap-Varianten im Detail; das übernimmt die Software

---

## Lernpfad (ca. 1–2 Wochen nebenbei)

1. **Huntington-Klein, *The Effect*** (kostenlos online: theeffectbook.net), Kapitel 13 zu Standardfehlern, Clustering und Bootstrap. Sehr anfängerfreundlich.
2. **Cunningham, *Causal Inference: The Mixtape*** (kostenlos: mixtape.scunning.com), Abschnitt zu Clustering und Inferenz in DiD.
3. **Selbst ausprobieren:** Kleine Simulation in R oder Stata, z. B. 10 Länder, künstliche Daten **ohne** echten Effekt. Dann vergleichen, wie oft normale SE, Cluster-SE und Wild Bootstrap fälschlich „signifikant“ melden. So versteht man die Methode am schnellsten.
4. **Als Referenz:** Cameron & Miller (2015), „A Practitioner's Guide to Cluster-Robust Inference“, *Journal of Human Resources*.

---

## Kernliteratur

- Cameron, A. C., Gelbach, J. B. & Miller, D. L. (2008). Bootstrap-Based Improvements for Inference with Clustered Errors. *Review of Economics and Statistics*, 90(3), 414–427.
- Cameron, A. C. & Miller, D. L. (2015). A Practitioner's Guide to Cluster-Robust Inference. *Journal of Human Resources*, 50(2), 317–372.
- MacKinnon, J. G. & Webb, M. D. (2017). Wild Bootstrap Inference for Wildly Different Cluster Sizes. *Journal of Applied Econometrics*, 32(2), 233–254.
- MacKinnon, J. G. & Webb, M. D. (2018). The Wild Bootstrap for Few (Treated) Clusters. *Econometrics Journal*, 21(2), 114–135.
- MacKinnon, J. G., Nielsen, M. Ø. & Webb, M. D. (2023). Cluster-Robust Inference: A Guide to Empirical Practice. *Journal of Econometrics*, 232(2), 272–299.
- Roodman, D., MacKinnon, J. G., Nielsen, M. Ø. & Webb, M. D. (2019). Fast and Wild: Bootstrap Inference in Stata Using boottest. *Stata Journal*, 19(1), 4–60.