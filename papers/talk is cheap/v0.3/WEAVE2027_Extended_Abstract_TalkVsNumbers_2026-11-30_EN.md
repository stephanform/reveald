# Talk Is Cheap, Numbers Are Scarce: Boilerplate and the Quantification Gap in First-Year CSRD Reports

**Thematic Interest Group:** Sustainable Industry (secondary: Digital Transformation)

**Submission type:** Extended Abstract, work in progress

**Keywords:** CSRD; ESRS; sustainability reporting; disclosure quality; boilerplate; quantitative disclosure

*Authors, affiliations and the project name are withheld for double-blind review.*

## Abstract

**Purpose.** The Corporate Sustainability Reporting Directive (CSRD) obliges firms to answer 1,142 datapoints of the European Sustainability Reporting Standards (ESRS). A mandate can enforce that something is said, but not that it is quantified or specific. We ask whether first-year ESRS statements answer with words rather than numbers, and with generic rather than firm-specific words.

**Design/methodology.** An auditable, AI-assisted extraction records every ESRS datapoint, with a verbatim quote, for 20 European firms in fiscal years 2024 and 2025 (47,216 records). Indicators are computed per firm and tested across firms with sign, Wilcoxon, Spearman and Mann-Whitney tests.

**Findings.** All 20 firms report in-scope numeric datapoints less often than narrative ones (median gap 31 percentage points). Eighteen firms answer missing numbers in prose. About 30 % of narrative answers are generic, and in 19 of 20 firms more so on pollution, water and biodiversity. From 2024 to 2025, 18 firms reported more of their narrative datapoints, but only 13 more of their numbers.

**Originality/value.** Quality is measured against each mandated question, separating quantification from specificity, which turn out to be unrelated. For the ESRS simplification: firms omit numbers, not narrative.

## 1. Introduction and research questions

The CSRD (European Parliament and Council, 2022) and the first ESRS (European Commission, 2023) replaced the loosely framed non-financial statement with a catalogue of 1,142 datapoints (EFRAG, 2024), meant to make sustainability information comparable. Comparability depends on how a datapoint is answered: a figure or a firm-specific description can be compared, a generic sentence cannot. Research warns that mandates produce volume more easily than content (Brown and Tucker, 2011; Dyer, Lang and Stice-Lawrence, 2017), and climate disclosures have been called "cheap talk" (Bingler et al., 2022). The CSRD allows a sharper test, because it prescribes which questions must be answered and which type of answer each requires.

We ask four questions. **RQ1:** Do firms report in-scope numeric datapoints less often than narrative ones? **RQ2:** Do they answer missing numbers in prose? **RQ3:** How specific are narrative answers, and does boilerplate depend on the topic or on the firm? **RQ4:** Do words and numbers develop differently over time, and do firm size or a national mandate matter?

## 2. Background and expectations

Three features of the ESRS matter. Under **double materiality**, datapoints of standards a firm declares not material are out of scope, not missing. **Phase-in provisions** allow certain datapoints to be omitted in early years; a July 2025 quick fix extended them (European Commission, 2025). And EFRAG assigns every datapoint a **data type**, so the expected form of an answer is known. With Directive (EU) 2026/470 narrowing the scope and a simplification of the ESRS under way (European Parliament and Council, 2026), the question is of immediate policy relevance.

Numbers are verifiable and comparable but costly to produce; prose is cheap and flexible. Voluntary disclosure theory predicts hard disclosure by good performers, legitimacy theory soft, symbolic disclosure by firms under pressure (Clarkson et al., 2008; Hummel and Schlick, 2016). We therefore expect fewer numbers than words within the same firm, prose in place of missing numbers, boilerplate in peripheral topics, and faster improvement of narrative than of numeric coverage.

## 3. Data and method

The sample comprises 20 European firms from 15 countries and their statements for fiscal years 2024 and 2025; eleven reported under a national mandate in both years, eight voluntarily, and one switched in 2025. A five-stage pipeline, from full-text extraction to coding by a large language model with verbatim quote verification and a fail-closed rule gate, produced 47,216 records, one per datapoint, firm and year. Each record carries a closed presence value: reported (50.7 %), not material (20.5 %), not disclosed (13.1 %), not applicable (8.2 %) or phase-in (7.5 %). For 352 narrative datapoints, an answer code distinguishes generic answers, which only confirm that a policy or mechanism exists, from specific ones. Against 200 human-adjudicated fields, Cohen's κ is 0.834 for answer codes and 0.777 for presence values (threshold 0.80; Cohen, 1960).

Omission is measured over in-scope datapoints only (material, applicable, not deferred): 22,545 narrative and 6,470 numeric records. Per firm we compute the **quantification gap** (narrative minus numeric reporting rate), the **substitution rate** (share of missing numbers answered in prose) and the **boilerplate index** (share of generic answers). As records of one firm are not independent, inference treats the 20 firms as units (Donald and Lang, 2007): sign and Wilcoxon tests for within-firm differences (Dixon and Mood, 1946; Wilcoxon, 1945), Spearman correlations and Mann-Whitney tests for firm characteristics (Spearman, 1904; Mann and Whitney, 1947).

## 4. Preliminary findings

**Table 1. Main results across the 20 firms**

| Result | Firms | Median | p (sign test) |
| --- | --- | --- | --- |
| Numeric reported less often than narrative | 20 of 20 | gap 30.7 pp | < 0.001 |
| Missing numbers answered in prose | 18 of 20 | 9.0 % | – |
| Boilerplate higher in E2–E4 than elsewhere | 19 of 20 | +27 pp | < 0.001 |
| Narrative rate up from 2024 to 2025 | 18 of 20 | +4.4 pp | < 0.001 |
| Numeric rate up from 2024 to 2025 | 13 of 20 | +2.0 pp | 0.26 |
| Narrative improved more than numeric | 16 of 20 | +2.4 pp | 0.012 |

**RQ1: A quantification gap of 30 points.** Of all in-scope narrative datapoints, 86.3 % are reported; of all numeric ones, 55.9 %. The gap appears in every firm, from 8 to 53 percentage points, and in every standard with enough numeric datapoints, smallest for the own workforce (16 points) and largest for pollution (51 points). Firms differ mainly in how far they quantify: numeric reporting rates range from 34 % to 78 %, narrative rates only from 74 % to 94 %.

**RQ2: Prose instead of numbers.** Of 2,856 missing numbers, 291 (10 %) are answered in prose, about half of them verbal statements of zero such as "does not engage in political or lobbying activities" in place of an amount.

**RQ3: Boilerplate.** About 30 % of narrative answers are generic. Asked about its emission targets, one firm "already set itself the goal of reducing greenhouse gas (GHG) emissions in 2022"; another is "committed to reducing its absolute Scope 1 and Scope 2 (location-based) emissions by 28% by 2030 (in comparison with 2019)". Boilerplate concentrates in pollution, water and biodiversity (median 56 % against 27 %), yet it is mainly a trait of the firm: it ranges from 15 % to 58 %, with a nearly unchanged ranking across years (ρ = 0.94).

**RQ4: Words improved, numbers did not.** Firms learned to describe, not to measure (Table 1). Neither firm size nor a national mandate is related to either indicator, and gap and boilerplate are unrelated (ρ = −0.13).

**Robustness.** The gap stays positive in all 20 firms when only catalogue-mandatory datapoints are counted (median 30 points), when verbal statements of zero count as reported (28 points), and in each year separately.

## 5. Contribution and implications

Quantification and specificity are separate dimensions of disclosure quality, which measures counting words, pages or addressed datapoints merge. The patterns become visible only because legally justified absence is separated from omission. For the ESRS simplification, the evidence suggests caution about where to cut: removing mainly narrative datapoints would cut what firms deliver and keep what they avoid.

## 6. Limitations and next steps

The sample is small and not random, and the AI-assisted coding meets the reliability threshold for answer codes but not yet for presence values; the full paper re-computes all results on a revised panel. An extension to about 1,000 firms will allow regression models with firm, standard and year effects, inference adapted to few clusters (Cameron, Gelbach and Miller, 2008), and comparisons of the same firms before and after a national reporting mandate.

## References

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
