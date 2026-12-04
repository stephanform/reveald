# Quellenprüfung für den Paper-Entwurf v0.3 (Stand 30.11.2026)

**Verfahren.** Zeitschriftenartikel wurden über die Crossref-API abgefragt (`check_refs.py`, Rohdaten in `crossref_results.json`). Verglichen wurden Autoren, Jahr, Titel, Zeitschrift, Band, Heft und Seiten mit den bisherigen Angaben aus v0.1 und v0.2. EU-Rechtsakte haben keine DOI. Sie wurden über die SPARQL-Schnittstelle des Amts für Veröffentlichungen der EU geprüft (`sparql.py`, Ausgabe in `eu_legal_acts_sparql_output.txt`) und werden mit ihrer ELI-Kennung zitiert. Direkte Abrufe bei EUR-Lex wurden blockiert.

## Ergebnis: Zeitschriften und Tagungsbände

| Quelle | DOI | Befund |
|---|---|---|
| Bingler et al. (2022), *Finance Research Letters* 47, 102776 | 10.1016/j.frl.2022.102776 | bestätigt |
| Brown & Tucker (2011), *JAR* 49(2), 309–346 | 10.1111/j.1475-679X.2010.00396.x | bestätigt |
| Cameron, Gelbach & Miller (2008), *REStat* 90(3), 414–427 | 10.1162/rest.90.3.414 | bestätigt; erste Crossref-Treffer waren das NBER-Arbeitspapier |
| Cameron, Gelbach & Miller (2011), *JBES* 29(2), 238–249 | 10.1198/jbes.2010.07136 | bestätigt |
| Cho et al. (2015), *AAAJ* 28(1), 14–35 | 10.1108/AAAJ-12-2013-1549 | neu aufgenommen, bestätigt |
| Christensen, Hail & Leuz (2021), *RAST* 26(3), 1176–1248 | 10.1007/s11142-021-09609-5 | bestätigt |
| Clarkson et al. (2008), *AOS* 33(4–5), 303–327 | 10.1016/j.aos.2007.05.003 | bestätigt |
| Cohen (1960), *EPM* 20(1), 37–46 | 10.1177/001316446002000104 | bestätigt |
| Dixon & Mood (1946), *JASA* 41(236), 557–566 | 10.1080/01621459.1946.10501898 | neu aufgenommen (Vorzeichentest), bestätigt |
| Donald & Lang (2007), *REStat* 89(2), 221–233 | 10.1162/rest.89.2.221 | neu aufgenommen (Auswertung auf Clusterebene), bestätigt |
| Dyer, Lang & Stice-Lawrence (2017), *JAE* 64(2–3), 221–245 | 10.1016/j.jacceco.2017.07.002 | bestätigt |
| Fiechter, Hitz & Lehmann (2022), *JAR* 60(4), 1499–1549 | 10.1111/1475-679X.12424 | bestätigt |
| Grewal, Riedl & Serafeim (2019), *Management Science* 65(7), 3061–3084 | 10.1287/mnsc.2018.3099 | bestätigt |
| Hummel & Schlick (2016), *JAPP* 35(5), 455–476 | 10.1016/j.jaccpubpol.2016.06.001 | bestätigt |
| Lang & Stice-Lawrence (2015), *JAE* 60(2–3), 110–135 | 10.1016/j.jacceco.2015.09.002 | bestätigt; erste Crossref-Treffer waren die SSRN-Fassung |
| Leuz & Wysocki (2016), *JAR* 54(2), 525–622 | 10.1111/1475-679X.12115 | neu aufgenommen, bestätigt |
| MacKinnon & Webb (2017), *J. Applied Econometrics* 32(2), 233–254 | 10.1002/jae.2508 | bestätigt (online 2016, Heft 2017) |
| Mann & Whitney (1947), *Ann. Math. Stat.* 18(1), 50–60 | 10.1214/aoms/1177730491 | neu aufgenommen, bestätigt |
| Michelon, Pilonato & Ricceri (2015), *CPA* 33, 59–78 | 10.1016/j.cpa.2014.10.003 | bestätigt |
| Ni et al. (2023), EMNLP 2023 System Demonstrations, 21–51 | 10.18653/v1/2023.emnlp-demo.3 | bestätigt |
| **Roodman, Nielsen, MacKinnon & Webb (2019)**, *Stata Journal* 19(1), 4–60 | 10.1177/1536867X19830877 | **Fehler in v0.2 korrigiert:** dort stand die Reihenfolge Roodman, MacKinnon, Nielsen, Webb |
| Spearman (1904), *Am. J. Psychology* 15(1), 72–101 | 10.2307/1412159 | neu aufgenommen; Crossref nennt nur die Anfangsseite 72 |
| Wilcoxon (1945), *Biometrics Bulletin* 1(6), 80–83 | 10.2307/3001968 | neu aufgenommen; Crossref nennt nur die Anfangsseite 80 |

## Ergebnis: EU-Rechtsakte (ohne DOI, mit ELI)

| Rechtsakt | ELI | Befund |
|---|---|---|
| Richtlinie (EU) 2022/2464 vom 14.12.2022 (CSRD), ABl. L 322 vom 16.12.2022, S. 15–80 | http://data.europa.eu/eli/dir/2022/2464/oj | Titel und Datum bestätigt |
| Delegierte Verordnung (EU) 2023/2772 vom 31.07.2023 (ESRS) | http://data.europa.eu/eli/reg_del/2023/2772/oj | Titel und Datum bestätigt |
| Richtlinie (EU) 2025/794 vom 14.04.2025 („Stop-the-clock“) | http://data.europa.eu/eli/dir/2025/794/oj | Titel und Datum bestätigt |
| Delegierte Verordnung (EU) 2025/1416 vom 11.07.2025 („Quick Fix“) | http://data.europa.eu/eli/reg_del/2025/1416/oj | Titel und Datum bestätigt; Veröffentlichung im ABl. laut Projektprotokoll am 10.11.2025 |
| Richtlinie (EU) 2026/470 vom 24.02.2026 (Omnibus I) | http://data.europa.eu/eli/dir/2026/470/oj | Titel und Datum bestätigt |

## Nicht automatisch prüfbar

- **EFRAG (2024), IG 3 „List of ESRS Datapoints“:** keine DOI. Herausgeber, Jahr und Gegenstand stimmen mit dem im Projekt verwendeten Katalog überein. Den genauen Dokumenttitel bitte auf der EFRAG-Webseite abgleichen.
- **Seitenangaben bei Wilcoxon (1945) und Spearman (1904):** Die Endseiten 83 und 101 stammen nicht aus Crossref; bitte bei JSTOR bestätigen.

## Weitere Korrektur aus der Prüfung

Die 20 Unternehmen stammen aus **15** Sitzstaaten, nicht aus 17 wie in beiden Dateien von v0.2 und im Projekt-README. Gezählt wurde `country_iso2` in `data/unit_obligation_2026-09-22.csv`.
