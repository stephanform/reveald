# Talk Is Cheap, Numbers Are Scarce: Boilerplate and the Quantification Gap in First-Year CSRD Reports

**Thematic Interest Group:** Sustainable Industry (secondary: Digital Transformation)

**Submission type:** Full paper (draft)

**Keywords:** CSRD; ESRS; sustainability reporting; disclosure quality; boilerplate; quantitative disclosure

*Authors, affiliations and the project name are withheld for double-blind review.*

*Draft of 30 November 2026, based on panel version 2. All figures will be re-computed on the revised panel before submission.*

## Abstract

**Purpose.** The Corporate Sustainability Reporting Directive (CSRD) obliges firms to answer a catalogue of 1,142 datapoints defined by the European Sustainability Reporting Standards (ESRS). A mandate can enforce that something is said, but not that it is quantified or specific. This paper asks whether first-year ESRS statements answer the catalogue with words rather than numbers, and with generic rather than firm-specific words.

**Design/methodology.** An auditable, AI-assisted extraction records every ESRS datapoint for 20 European firms in fiscal years 2024 and 2025 (47,216 records), each with a verbatim, page-anchored quote. For every firm we compute a quantification gap, a substitution rate and a boilerplate index, and test the patterns across the 20 firms with sign tests, Wilcoxon signed-rank tests, rank correlations and Mann-Whitney tests.

**Findings.** All 20 firms report in-scope numeric datapoints less often than narrative ones (median gap 31 percentage points); the gap persists when only catalogue-mandatory datapoints are counted and when verbal statements of zero are treated as reported. Eighteen firms answer missing numbers in prose. About 30 % of narrative answers are generic, and in 19 of 20 firms more so on pollution, water and biodiversity. From 2024 to 2025, 18 firms reported more of their narrative datapoints, but only 13 more of their numbers. Neither firm size nor a national reporting mandate is related to either indicator.

**Originality/value.** The study measures disclosure quality against each mandated question rather than by text statistics, and separates two dimensions of quality, quantification and specificity, that turn out to be unrelated. The results inform the ongoing simplification of the ESRS: firms omit numbers, not narrative.

## 1. Introduction

With the Corporate Sustainability Reporting Directive (CSRD; European Parliament and Council, 2022) and the first set of European Sustainability Reporting Standards (ESRS; European Commission, 2023), the European Union replaced the loosely framed non-financial statement with a detailed catalogue of disclosure requirements. The EFRAG implementation guidance breaks the ESRS down into 1,142 datapoints (EFRAG, 2024). The first statements prepared under the new regime cover fiscal year 2024. The regime is meant to make sustainability information comparable, reliable and useful for decisions.

Comparability, however, depends less on whether a datapoint is addressed than on how it is addressed. A quantified figure can be compared across firms and over time; so can a description that names the firm's own targets, mechanisms and responsibilities. A sentence stating that "the company is committed to reducing its emissions" cannot. Disclosure research has long warned that mandates produce volume more easily than content: textual studies show that reports grow longer and more standardised as disclosure becomes routine (Brown and Tucker, 2011; Dyer, Lang and Stice-Lawrence, 2017), and voluntary climate disclosures have been described as "cheap talk" (Bingler et al., 2022).

The CSRD is a critical test of this concern for a simple reason. For the first time, the regulator prescribes *which* questions a sustainability statement must answer, and for each question the expected type of answer: a narrative description, a number, or a table. The quality of each answer can therefore be judged against the question itself, and a missing number can be distinguished from a missing answer.

This paper uses that opportunity. We ask four questions about the first two CSRD reporting years:

1. **RQ1 (quantification gap):** Do firms report in-scope numeric datapoints less often than in-scope narrative datapoints?
2. **RQ2 (substitution):** When a number is missing, do firms answer the datapoint in prose instead?
3. **RQ3 (boilerplate):** How specific are narrative answers, and does boilerplate depend on the topic or on the firm?
4. **RQ4 (dynamics and determinants):** Do words and numbers develop differently between the first and the second reporting year, and are the two indicators related to firm size or to a national reporting mandate?

The analysis rests on a panel of 20 European firms and 40 company-years in which every ESRS datapoint was extracted with a verbatim quote and classified as reported or as absent for one of several legally distinct reasons. Because the sample is small, we deliberately use simple, transparent statistics: each indicator is computed per firm, and the patterns are tested across the 20 firms.

The findings are consistent and, for a sample of this size, unusually clear. In all 20 firms, numeric datapoints are reported less often than narrative ones, by a median of 31 percentage points. Missing numbers are frequently replaced by prose, often by a verbal statement that the quantity is zero. About 30 % of narrative answers are generic; boilerplate concentrates in environmental topics that firms treat as peripheral, but its level is mainly a stable trait of the firm. Between the two years, firms improved their narrative coverage, not their numbers.

The paper contributes in three ways. Conceptually, it shows that quantification and specificity are separate dimensions of disclosure quality. Empirically, it provides early, datapoint-level evidence on how firms responded to the CSRD. Methodologically, it demonstrates how an auditable, AI-assisted extraction with closed answer codes can measure disclosure quality at the level of the mandated question.

## 2. Institutional background

The CSRD amends the Accounting Directive and requires in-scope undertakings to include a sustainability statement in their management report. The content of the statement is specified by the ESRS, adopted as a delegated regulation in 2023 (European Commission, 2023). The ESRS consist of two cross-cutting standards (ESRS 1 and ESRS 2) and ten topical standards: climate change (E1), pollution (E2), water and marine resources (E3), biodiversity and ecosystems (E4), resource use and circular economy (E5), own workforce (S1), workers in the value chain (S2), affected communities (S3), consumers and end-users (S4), and business conduct (G1).

Three features of the regime matter for this study.

First, **double materiality**. Apart from ESRS 2, a topical standard has to be reported only if the undertaking assesses the topic as material. A datapoint that belongs to a standard the firm declares not material is not missing; it is out of scope.

Second, **phase-in provisions**. ESRS 1, Appendix C, allows certain datapoints to be omitted in the first reporting years. A July 2025 amendment, the so-called quick fix, extended several of these reliefs to undertakings that already reported for fiscal year 2024 (European Commission, 2025). A datapoint under a phase-in relief is likewise not missing.

Third, **the type of answer**. EFRAG's datapoint list classifies every datapoint by data type: narrative, semi-narrative, numeric types such as monetary amounts, percentages, masses or emissions, and tables (EFRAG, 2024). Some datapoints are voluntary ("may disclose"). The type defines what a complete answer looks like.

The scope of the regime is changing. Directive (EU) 2025/794 postponed reporting for the later waves of undertakings (European Parliament and Council, 2025), and Directive (EU) 2026/470 narrows the scope to undertakings that exceed both 1,000 employees and a net turnover of EUR 450 million, while allowing Member States to exempt smaller undertakings already for earlier years (European Parliament and Council, 2026). A simplification of the ESRS themselves is under way. Which datapoints firms actually answer, and how, is therefore a question of immediate policy relevance.

National transposition was staggered. In fiscal year 2024 some Member States had transposed the CSRD and others had not; undertakings in non-transposing states could report under the ESRS voluntarily. Our sample contains both groups.

## 3. Related literature and expectations

**Disclosure mandates.** Research on mandatory disclosure distinguishes the information effects of a mandate from its real effects on corporate behaviour (Leuz and Wysocki, 2016; Christensen, Hail and Leuz, 2021). For the CSRD's predecessor, the Non-Financial Reporting Directive, studies document capital-market reactions to its adoption (Grewal, Riedl and Serafeim, 2019) and changes in corporate conduct (Fiechter, Hitz and Lehmann, 2022). Christensen, Hail and Leuz (2021) stress that the effects of a mandate depend on what firms actually disclose under it, which for the CSRD is not yet known.

**Hard and soft disclosure.** Voluntary disclosure theory predicts that firms with good performance disclose hard, verifiable information to separate themselves from poor performers, while legitimacy theory predicts soft, symbolic disclosure by firms under pressure (Clarkson et al., 2008; Hummel and Schlick, 2016). Clarkson et al. (2008) operationalise the difference by distinguishing hard, quantified items from soft claims, and Hummel and Schlick (2016) show that the two kinds of disclosure follow different logics. Studies of reporting practice find that the formal apparatus of sustainability reporting does not by itself raise disclosure quality (Michelon, Pilonato and Ricceri, 2015), and that disclosure can decouple from action (Cho et al., 2015).

**Boilerplate.** In financial reporting, boilerplate is measured with textual statistics, such as recurring phrases or year-over-year similarity (Brown and Tucker, 2011; Lang and Stice-Lawrence, 2015; Dyer, Lang and Stice-Lawrence, 2017). For sustainability texts, domain-adapted language models identify unspecific climate commitments at passage level (Bingler et al., 2022), and LLM-based tools assess reports against disclosure frameworks (Ni et al., 2023). These measures capture standardised language, but not whether a passage answers a specific question.

**Expectations.** Numbers are verifiable, comparable and costly to produce; they require data systems, boundaries and methods, and they expose the firm to comparison. Prose is cheap and flexible. A mandate that prescribes both should therefore be met more readily with words than with numbers, and narrative answers should often remain generic where firms have little to say. We state four expectations, which the analysis tests descriptively:

- **E1:** In-scope numeric datapoints are reported less often than in-scope narrative datapoints, within firms.
- **E2:** Where a number is missing, firms frequently answer in prose instead.
- **E3:** Generic narrative answers are more frequent in topics that firms treat as peripheral, but their level is a stable characteristic of the firm.
- **E4:** In the second reporting year, narrative coverage improves faster than numeric coverage.

We do not state an expectation for firm size or for a national mandate, because both arguments cut both ways: larger and mandated firms have more resources and more scrutiny, but also more complex boundaries and more to lose from comparability.

## 4. Data and method

### 4.1 Sample

The sample consists of 20 European undertakings from 15 countries and their sustainability statements for fiscal years 2024 and 2025 (Table 1). Three firms were chosen first as a deliberately heterogeneous pilot (dense use of ESRS codes, no use of codes, a separate statement with phase-in reliefs); 17 further firms were added to test the coding rules on a broader set. Firms differ widely in size, from 800 to almost 65,000 employees. Eleven firms reported under a national mandate in both years, eight voluntarily in both years, and one firm switched from voluntary to mandatory reporting in 2025. The sample is not representative of all CSRD reporters; it was built to test an extraction procedure and covers different countries, sizes and reporting situations.

**Table 1. Sample**

| Firm | Country | Basis FY2024 | Basis FY2025 | Employees FY2025 |
| --- | --- | --- | --- | --- |
| Aéroports de Paris | FR | mandatory | mandatory | 30,333 |
| Ariston Holding | NL | voluntary | voluntary | 10,830 |
| Budimex | PL | mandatory | mandatory | 7,742 |
| CIE Automotive | ES | voluntary | voluntary | 25,891 |
| Elia Group | BE | mandatory | mandatory | 4,572 |
| Global Dominion Access | ES | voluntary | voluntary | 11,618 |
| Grand City Properties | LU | voluntary | voluntary | 800 |
| KONE | FI | mandatory | mandatory | 64,771 |
| Leifheit | DE | voluntary | voluntary | 965 |
| Maxima Grupė | LT | mandatory | mandatory¹ | 21,595 |
| OMV | AT | voluntary | voluntary | 22,315 |
| Olvi | FI | mandatory | mandatory | 2,512 |
| OVS | IT | mandatory | mandatory | 10,343 |
| secunet | DE | voluntary | voluntary | 1,302 |
| Solstad Offshore | NO | mandatory | mandatory | 905 |
| Swedish Orphan Biovitrum | SE | voluntary | mandatory | 1,888 |
| Telekom Austria | AT | voluntary | voluntary | 17,224 |
| TOMRA Systems | NO | mandatory | mandatory | 5,791 |
| Vestas | DK | mandatory | mandatory | 37,089 |
| Zagrebačka banka | HR | mandatory | mandatory | 4,387 |

*Basis: whether the statement was prepared under a national transposition of the CSRD or voluntarily. Employees: headcount as reported. ¹ Maxima Grupė states that its FY2025 statement was prepared on a voluntary basis after its listed bonds were redeemed in October 2025; it is kept in the mandated group, and excluding it does not change any result.*

### 4.2 Extraction and coding

Every company-year passed a five-stage pipeline: (1) full text extraction in reading order and in column layout, with a marker for every PDF page; (2) routing to the pages of the sustainability statement; (3) search lists of all datapoints per standard, with paragraph, label, data type and search anchors; (4) extraction by a large language model into one record per datapoint, where every quote is verified verbatim against the full text before it is written; and (5) a fail-closed rule gate within and across packages, followed by a repair ledger that documents every correction. Nothing is computed during extraction; numbers are recorded as printed.

The result is a panel of 47,216 records, one per datapoint, company and year. Each record carries a page, a verbatim quote of at least 30 characters and a closed **presence** value:

- *reported* (50.7 % of records): the report answers the datapoint;
- *not material* (20.5 %): the firm assesses the standard as not material in its own materiality list;
- *not disclosed* (13.1 %): the datapoint is material, applicable and not deferred, and the report does not answer it;
- *not applicable* (8.2 %): the datapoint cannot arise for the firm, and the report says so;
- *phase-in* (7.5 %): a transitional relief of ESRS 1, Appendix C, applies.

For narrative datapoints, a reported record also carries a closed **answer code**. For 352 datapoints, the answer domain grades specificity: *generic* versus *specific* or *detailed* for questions of the form "describe" or "disclose how", and *yes, generic only* versus *yes, specific mechanism* for questions of the form "whether and how". An answer is generic if it confirms that a policy, process or mechanism exists without describing it for the firm.

When a numeric datapoint is answered only in prose, the record is coded *not disclosed*, and the printed text is kept in a separate field as a *qualitative answer*. A number that would only become the answer through a calculation does not count as reported.

**Reliability.** The coding was checked against a human-adjudicated random sample of 200 fields from ten reports, stratified by risk and reweighted to the panel. Agreement on the answer code reaches Cohen's κ = 0.834 (95 % CI 0.718–0.943; Cohen, 1960), above the pre-registered threshold of 0.80. Agreement on presence is κ = 0.777 (0.710–0.843) and misses the threshold, and the reweighted field error rate is 12.9 % (6.1–19.6 %) against a target of 5 %. Errors concentrate in climate datapoints. A revised panel version that incorporates the corrections is in preparation; all results in this draft will be re-computed on it.

### 4.3 In-scope datapoints and measures

Omission is only meaningful for datapoints that a firm should have answered. We therefore define **in-scope datapoints** as records coded *reported* or *not disclosed*: the standard is material, the datapoint is applicable, and no phase-in relief applies. Datapoints declared not material, not applicable or deferred are excluded, so that legal reliefs are not counted as omissions. The in-scope set contains 22,545 narrative and 6,470 numeric records, between 1,091 and 1,744 per firm. About 19 % of them are datapoints that the EFRAG list marks as voluntary; a robustness check excludes them.

**Table 2. Measures**

| Measure | Definition | Basis |
| --- | --- | --- |
| Narrative and numeric reporting rate | share of in-scope narrative (numeric) datapoints coded *reported* | 29,015 in-scope records |
| Quantification gap | narrative reporting rate minus numeric reporting rate, in percentage points | per firm |
| Substitution rate | share of not-disclosed in-scope numeric datapoints for which the report prints a prose answer at the place of the number | 2,856 records |
| Boilerplate index | share of generic codes among positive answers on the 352 specificity-graded datapoints | 7,296 answers |

### 4.4 Statistical approach

Records of the same firm are not independent: a firm that lacks emissions data will miss many numeric datapoints at once. With only 20 firms, statistics computed over all records would overstate the evidence. We therefore follow the simplest valid route: every indicator is computed **per firm**, and inference is based on the 20 firms as independent units (Donald and Lang, 2007).

- For within-firm comparisons (narrative versus numeric, environmental versus other topics, 2025 versus 2024) we compute the difference per firm and test whether it is positive in more firms than chance would predict, using the **sign test** (Dixon and Mood, 1946). The **Wilcoxon signed-rank test** (Wilcoxon, 1945), which also uses the size of the differences, serves as a check.
- For relations with firm characteristics we use **Spearman rank correlations** (Spearman, 1904) with headcount and **Mann-Whitney tests** (Mann and Whitney, 1947) comparing firms reporting under a mandate in both years with firms reporting voluntarily in both years.

All tests are two-sided. Each firm counts once, irrespective of its number of records.

## 5. Results

### 5.1 The quantification gap (RQ1)

Of all in-scope narrative datapoints, 86.3 % are reported; of all in-scope numeric datapoints, 55.9 %. Table 3 shows that the gap appears in every standard with a sufficient number of numeric datapoints. It is smallest in the own-workforce standard (S1), where many figures already exist in HR systems, and largest in pollution (E2) and in the general disclosures of ESRS 2.

**Table 3. Reporting rates of in-scope datapoints by standard (all records pooled)**

| Standard | In-scope numeric records | Narrative reported | Numeric reported | Gap (pp) |
| --- | --- | --- | --- | --- |
| E1 Climate change | 2,628 | 86.7 % | 57.6 % | 29 |
| S1 Own workforce | 1,672 | 87.9 % | 71.6 % | 16 |
| ESRS 2 General disclosures | 608 | 88.8 % | 48.2 % | 41 |
| E5 Resource use and circular economy | 410 | 76.3 % | 55.9 % | 20 |
| G1 Business conduct | 378 | 82.4 % | 45.0 % | 37 |
| E2 Pollution | 192 | 70.7 % | 19.3 % | 51 |

*Standards with fewer than 100 in-scope numeric records (E3, E4, S2–S4) are omitted.*

At firm level the pattern holds without exception (Table 4). **In all 20 firms the numeric reporting rate is lower than the narrative rate** (sign test p < 0.001; Wilcoxon p < 0.001). The median gap is 31 percentage points, ranging from 8 points (OMV) to 53 points (Swedish Orphan Biovitrum). Narrative reporting rates vary little across firms (74 % to 94 %), numeric rates vary much more (34 % to 78 %): firms differ mainly in how far they quantify.

**Table 4. Indicators per firm (in-scope datapoints, both years pooled, sorted by gap)**

| Firm | Narrative reported (%) | Numeric reported (%) | Gap (pp) | Substitution (%) | Boilerplate, all (%) | Boilerplate, E2–E4 (%) | Boilerplate, other (%) | Δ narrative 24→25 (pp) | Δ numeric 24→25 (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OMV | 86.6 | 78.2 | 8.3 | 0.0 | 23.9 | 40.4 | 21.8 | 9.9 | 2.8 |
| Vestas | 89.7 | 71.2 | 18.5 | 4.6 | 19.5 | 38.1 | 17.3 | 8.2 | 6.1 |
| Maxima Grupė | 91.1 | 68.6 | 22.6 | 12.1 | 42.1 | 57.7 | 40.9 | 11.0 | 9.5 |
| Leifheit | 77.4 | 54.5 | 23.0 | 19.0 | 27.1 | 66.7 | 26.3 | 4.1 | −2.3 |
| Zagrebačka banka | 73.6 | 49.5 | 24.1 | 2.1 | 41.6 | 68.8 | 40.1 | 27.2 | 11.6 |
| OVS | 82.8 | 58.6 | 24.3 | 12.7 | 38.2 | 31.1 | 39.1 | 8.6 | −0.7 |
| CIE Automotive | 84.9 | 57.6 | 27.3 | 2.3 | 58.0 | 87.2 | 54.0 | 3.2 | −3.7 |
| Ariston Holding | 82.6 | 53.3 | 29.3 | 1.2 | 14.9 | 22.7 | 14.4 | 7.1 | 0.9 |
| secunet | 84.7 | 54.6 | 30.1 | 14.3 | 38.2 | 83.3 | 36.1 | 9.6 | −7.9 |
| Telekom Austria | 84.9 | 54.6 | 30.3 | 0.0 | 31.7 | 83.3 | 29.7 | 2.0 | 1.5 |
| Budimex | 93.6 | 62.5 | 31.2 | 30.5 | 33.6 | 55.0 | 29.4 | 3.7 | 4.3 |
| Aéroports de Paris | 83.2 | 51.5 | 31.6 | 7.5 | 43.5 | 45.8 | 43.1 | −2.4 | −4.5 |
| TOMRA Systems | 78.6 | 45.5 | 33.2 | 3.4 | 19.7 | 35.7 | 18.2 | 4.6 | 3.6 |
| Grand City Properties | 93.5 | 59.3 | 34.2 | 30.1 | 29.4 | 81.8 | 27.8 | 4.1 | 3.6 |
| Solstad Offshore | 91.9 | 56.5 | 35.4 | 13.6 | 18.3 | 45.5 | 16.0 | −1.9 | 1.8 |
| Olvi | 85.2 | 47.0 | 38.2 | 14.2 | 18.4 | 20.7 | 18.2 | 4.1 | −0.5 |
| Global Dominion Access | 89.9 | 51.5 | 38.4 | 10.2 | 45.8 | 100.0 | 44.1 | 6.2 | −7.0 |
| Elia Group | 94.3 | 55.2 | 39.1 | 17.6 | 31.6 | 60.0 | 26.5 | 2.6 | 8.3 |
| KONE | 93.3 | 52.6 | 40.7 | 5.4 | 27.4 | 60.0 | 26.5 | 0.9 | 2.2 |
| Swedish Orphan Biovitrum | 86.8 | 33.8 | 53.0 | 7.8 | 22.8 | 28.6 | 22.6 | 6.2 | 3.5 |
| **Median** | **85.9** | **54.6** | **30.7** | **9.0** | **30.5** | **56.3** | **27.2** | **4.4** | **2.0** |

*Substitution: share of not-disclosed in-scope numeric datapoints answered in prose. Boilerplate: share of generic codes among positive answers on specificity-graded datapoints; the E2–E4 column rests on 6 to 80 answers per firm. Δ: change in the reporting rate from FY2024 to FY2025.*

### 5.2 Prose instead of numbers (RQ2)

Of the 2,856 in-scope numeric datapoints that are not disclosed, 291 (10.2 %) are answered in prose at the place where the number belongs. Substitution occurs in 18 of 20 firms, with a median of 9 % of the missing numbers and a maximum of 31 %.

The substitutions are of two kinds. About half of them, 55 % by a keyword classification, are **verbal statements of zero**: "The Group does not undertake any GHG removal […] or storage" instead of a figure for total GHG removals (Elia Group, 2025), or "Budimex Group does not engage in political or lobbying activities" instead of the amount of in-kind political contributions (Budimex, 2024). They cluster in business conduct (G1), climate (E1) and own workforce (S1). The other half describe a related activity or give a figure that is not the one requested, for example total investments for an action plan where the datapoint asks for financial resources broken down by time horizon (Leifheit, 2025).

Verbal statements of zero are close to an answer, but they are not a number: they cannot be aggregated, and they leave open whether the quantity was measured. Section 6 shows that the quantification gap persists when they are counted as reported.

### 5.3 Boilerplate (RQ3)

Across all firms, 31 % of positive narrative answers on specificity-graded datapoints are generic; the firm median is 30.5 %. An example illustrates the difference. Asked whether and how it has set greenhouse gas reduction targets (datapoint E1-4_01), one firm states that it "already set itself the goal of reducing greenhouse gas (GHG) emissions in 2022" (Leifheit, 2024), which is coded *yes, generic only*. Another states that it "is committed to reducing its absolute Scope 1 and Scope 2 (location-based) emissions by 28% by 2030 (in comparison with 2019)" (Elia Group, 2025), which is coded *yes, specific mechanism*.

**Boilerplate concentrates in peripheral topics.** In pollution, water and biodiversity (E2–E4), standards that many firms assess as material only marginally, the median share of generic answers is 56 %, against 27 % in the other standards. In 19 of 20 firms the E2–E4 share is higher (sign test p < 0.001; Wilcoxon p < 0.001); the exception is OVS. Pooled over firms, the most specific answers are found in business conduct (G1, 22 % generic) and in the general disclosures of ESRS 2 (23 %).

**Boilerplate is a firm trait.** The firm-level index ranges from 15 % (Ariston Holding) to 58 % (CIE Automotive). Firms keep their style: the rank correlation between a firm's 2024 and 2025 values is ρ = 0.94. Between the two years, the index fell slightly in 15 of 20 firms, by a median of only one percentage point. The sign test is borderline (p = 0.04) and the Wilcoxon test is not significant (p = 0.13); without the one firm whose index rose markedly (Maxima Grupė), both fall below 0.05. Boilerplate thus declined at most slightly, while the ranking of firms stayed almost unchanged.

### 5.4 Words improved, numbers did not (RQ4)

Between fiscal years 2024 and 2025, the narrative reporting rate rose in 18 of 20 firms (median +4.4 percentage points; sign test p < 0.001). The numeric reporting rate rose in only 13 of 20 firms (median +2.0 points; sign test p = 0.26, not significant). Comparing the two changes within each firm, narrative coverage improved more than numeric coverage in 16 of 20 firms (sign test p = 0.012; Wilcoxon p = 0.004). Firms learned to describe, not to measure.

### 5.5 Firm characteristics

Neither indicator is related to firm size or to the reporting mandate (Table 5). The quantification gap tends to be smaller in larger firms and boilerplate tends to be higher, but neither correlation is significant. Firms reporting under a national mandate in both years do not differ from firms reporting voluntarily. The quantification gap and the boilerplate index are themselves unrelated (ρ = −0.13): firms that write specifically do not necessarily quantify, and vice versa.

**Table 5. Summary of tests (20 firms)**

| Question | Result | Test | p |
| --- | --- | --- | --- |
| Numeric reported less often than narrative | 20 of 20 firms; median gap 30.7 pp | sign test (Wilcoxon) | < 0.001 (< 0.001) |
| Prose answers to missing numbers | 18 of 20 firms; median 9.0 % | descriptive | – |
| Boilerplate higher in E2–E4 than in other standards | 19 of 20 firms; median +27 pp | sign test (Wilcoxon) | < 0.001 (< 0.001) |
| Boilerplate 2024 vs 2025 | 5 up, 15 down; median −1.0 pp | sign test (Wilcoxon) | 0.04 (0.13) |
| Narrative rate 2024 vs 2025 | 18 of 20 firms up; median +4.4 pp | sign test | < 0.001 |
| Numeric rate 2024 vs 2025 | 13 of 20 firms up; median +2.0 pp | sign test | 0.26 |
| Narrative improved more than numeric | 16 of 20 firms | sign test (Wilcoxon) | 0.012 (0.004) |
| Gap and headcount | ρ = −0.29 | Spearman | 0.22 |
| Boilerplate and headcount | ρ = 0.32 | Spearman | 0.17 |
| Boilerplate and gap | ρ = −0.13 | Spearman | 0.57 |
| Gap, mandated (11) vs voluntary (8) | median 31.6 vs 29.7 pp | Mann-Whitney | 0.44 |
| Boilerplate, mandated vs voluntary | median 31.6 vs 30.6 % | Mann-Whitney | 0.78 |

*Mandate comparison: firms reporting under a national mandate in both years versus firms reporting voluntarily in both years; the firm that switched in 2025 is excluded.*

## 6. Robustness

**Catalogue-mandatory datapoints only.** About 19 % of in-scope records belong to datapoints that the EFRAG list marks as voluntary, and both narrative and numeric voluntary datapoints are reported less often. Restricted to the datapoints that the catalogue does not mark as voluntary (23,594 records), the gap remains positive in all 20 firms, with a median of 30 percentage points and a minimum of 9 points.

**Verbal statements of zero as reported.** If the verbal statements of zero described in Section 5.2 are counted as reported numbers, the numeric reporting rate rises from 55.9 % to 58.3 %. The gap remains positive in all 20 firms, with a median of 28 percentage points.

**Pilot firms and voluntary statement.** Without the three pilot firms, the quantification gap remains positive in 17 of 17 firms and boilerplate remains higher in E2–E4 in 16 of 17 firms (both p < 0.001). The year comparison weakens: narrative coverage improved more than numeric coverage in 13 of 17 firms (sign test p = 0.049; Wilcoxon p = 0.015). Without Maxima Grupė, whose FY2025 statement describes itself as voluntary, all results keep their direction and significance; only the slight decline in boilerplate becomes significant in both tests (sign test p = 0.02; Wilcoxon p = 0.045).

**Changed reliefs.** The July 2025 quick fix moved some datapoints from *not disclosed* to *phase-in* in fiscal year 2025, which removes them from the in-scope set. This affects the denominators of the year comparison; it does not affect the direction of the gap, which is positive in every firm in each year separately (median 30 percentage points in FY2024 and 33 in FY2025).

## 7. Discussion

The central finding is that the first CSRD statements answer the mandated catalogue with words far more readily than with numbers. The gap is not confined to particular firms or topics: it appears in every firm and in every standard with enough numeric datapoints. Its size, about 30 percentage points, is large relative to the differences between firms.

Three explanations are consistent with the evidence. The first is **data availability**. Many ESRS figures, such as Scope 3 categories, pollutant emissions, water consumption or financial effects of risks, require data systems that firms did not have when the regime began. The smallest gap in S1, where personnel data exist, supports this reading. The second is **verifiability and comparability**. A number can be benchmarked and audited; prose cannot. Firms that are uncertain about their figures, or about how they compare, have an incentive to describe rather than to quantify, which is the logic of soft disclosure in the voluntary disclosure and legitimacy literatures (Clarkson et al., 2008; Hummel and Schlick, 2016). The third is the **coding of absence**: verbal statements of zero illustrate that some firms do consider the question but answer in a form that the standard does not foresee. The robustness check shows that this accounts for only a small part of the gap.

The boilerplate results add a second dimension. Generic answers concentrate where topics are peripheral, which suggests that firms fill required sections without having substantive content. The near-perfect stability of the index across years suggests that boilerplate reflects a firm's reporting style or its preparers rather than the topic itself. That quantification and specificity are unrelated means that "disclosure quality" under the CSRD is not one construct. A firm can quantify extensively and still write generic prose, or write specific prose without numbers. Measures that count words, pages or addressed datapoints merge the two dimensions.

The learning result is perhaps the most policy-relevant. Between the two years, firms improved the coverage of narrative datapoints but hardly that of numeric ones. If this continues, the CSRD will produce ever more complete narrative statements while the comparable, quantitative core remains incomplete.

**Implications.** For the ongoing simplification of the ESRS, the findings suggest caution about where to cut. Firms omit numbers, not narrative. A simplification that mainly reduces narrative datapoints would remove what firms already deliver and leave untouched what they avoid. Conversely, guidance and data infrastructure for numeric datapoints may matter more than further narrative requirements. For assurance providers and users, the results show that a statement that addresses every disclosure requirement can still lack half of its required figures. For researchers, they show that analyses relying on numeric ESRS data will face systematic gaps, and that these gaps must be distinguished from legally justified absence.

## 8. Limitations and future research

The study has clear limitations. **First, the sample** of 20 firms is small and was not drawn at random. The within-firm results are strong, since they hold in all or nearly all firms, but the absence of size and mandate effects may reflect low statistical power. **Second, measurement.** The extraction is AI-assisted. Agreement with human adjudication meets the threshold for answer codes but not yet for presence values, and errors concentrate in climate datapoints. The results will be re-computed on the revised panel. **Third, the boilerplate index** covers only the 352 datapoints whose answer domain grades specificity. **Fourth, the classification of verbal statements of zero** rests on a keyword heuristic.

The project will extend the panel to about 1,000 firms. This allows three steps. First, regression models with firm, standard and year effects can separate the influence of topics, firms and time, with inference adapted to the clustering of records. With few clusters, as for country-level questions, the wild cluster bootstrap is appropriate (Cameron, Gelbach and Miller, 2008; MacKinnon and Webb, 2017; Roodman et al., 2019); with two dimensions of dependence, firms and datapoints, multiway clustering is needed (Cameron, Gelbach and Miller, 2011). Second, the staggered national transposition allows a comparison of the same firm before and after a reporting mandate. Third, linking the indicators to ESG ratings and analyst coverage will show whether intermediaries reward narrative volume, quantification or specificity.

## 9. Conclusion

The CSRD prescribes for the first time which questions a sustainability statement must answer. In the first two reporting years, a panel of 20 European firms answers the narrative questions far more completely than the numeric ones: in every firm, numbers are missing more often than words, by a median of about 30 percentage points. Missing numbers are often replaced by prose, about 30 % of narrative answers remain generic, and the second year improved the words, not the numbers. Talk is cheap; numbers are scarce. Whether the CSRD delivers comparable sustainability information will depend less on the length of the catalogue than on whether firms learn to fill its numeric core.

## Data and code availability

The datapoint panel, the coding rules and the analysis scripts will be made available upon publication. They are withheld here for double-blind review. All sustainability statements used are publicly available.

## References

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
