# Reading the CSRD at Scale: An Auditable, AI-Assisted Extraction of ESRS Disclosures and What Absence Reveals

**Thematic Interest Group:** Digital Transformation (secondary: Sustainable Industry)

**Submission type:** Extended Abstract, work in progress

**Keywords:** CSRD; ESRS; sustainability reporting; large language models; information extraction; inter-rater reliability; climate targets

*Authors, affiliations and the project name are withheld for double-blind review.*

## Abstract

**Purpose.** The Corporate Sustainability Reporting Directive (CSRD) turns sustainability reporting into a mandated, standardised disclosure regime with 1,142 ESRS datapoints. Whether this produces comparable data, and whether mandatory reporting changes corporate behaviour, can only be studied if the reports can be read reliably at scale. We develop and evaluate an auditable, AI-assisted extraction procedure for ESRS sustainability statements.

**Design.** A five-stage pipeline (full text, routing, datapoint search lists, model extraction with verbatim-quote verification, rule-based gate) records every datapoint of the EFRAG list per company-year. A closed six-value "presence" domain separates three kinds of absence: not material, phase-in, and not disclosed. A pilot of 3 firms × 2 years (FY2024, FY2025) and an extension to 20 firms (40 company-years) form the frozen first panel. Reliability is measured against a human-adjudicated random sample of 200 fields.

**Findings.** The pilot produced 8,388 records with 7,082 of 7,082 quotes machine-verified. Only 45 % of datapoints were reported; 14 % were material, mandatory and still not disclosed. About half of all reported items (49.6 %) could not be located through the printed ESRS codes. Against human adjudication, agreement on presence reaches κ = 0.829 (95 % CI 0.786–0.868), but agreement on coded values is lower (κ = 0.684), and the reweighted field error rate is 32.8 %.

**Originality.** The study shows that "ESRS-compliant" reports are far from machine-readable, that absence must be modelled rather than treated as missing data, and that AI-assisted extraction is usable for research only with an explicit error-rate measurement. It provides the data basis for a staggered-adoption study of climate-target ambition.

## 1. Introduction and research questions

With the CSRD (Directive (EU) 2022/2464) and the first set of European Sustainability Reporting Standards (ESRS, Delegated Regulation (EU) 2023/2772), the EU replaced voluntary and loosely framed non-financial reporting with a detailed, mandated catalogue. The first reports cover fiscal year 2024. Policy makers expect the regime to make sustainability information comparable and to move firms towards more ambitious transition plans. Both expectations are empirical claims that require firm-level data across many reports.

Such data do not yet exist in usable form. Machine-readable ESRS tagging is not available for the 2024 and 2025 reports, and a single report runs to 79–734 pages, most of it narrative. Manual coding does not scale beyond a few dozen company-years. Large language models (LLMs) promise to close this gap, but their use in empirical accounting research raises a measurement question: how much error do they introduce, and of which kind?

The paper addresses three questions:

1. **RQ1 (findability):** How are ESRS datapoints actually presented in sustainability statements, and can they be located through the standard's own disclosure codes?
2. **RQ2 (absence):** How large are the shares of datapoints that are reported, declared not material, deferred under phase-in provisions, or omitted without justification?
3. **RQ3 (reliability):** How reliable is an AI-assisted, rule-governed extraction against human adjudication, and which error types remain?

The answers prepare a substantive follow-up question (RQ4, full paper): does mandatory reporting raise the ambition of corporate climate targets, or only their uniformity?

## 2. Background and related work

**Mandatory sustainability reporting.** Research on disclosure mandates distinguishes information effects from real effects (Christensen, Hail and Leuz, 2021). For the predecessor regime, the Non-Financial Reporting Directive, studies report capital-market reactions (Grewal, Riedl and Serafeim, 2019) and changes in corporate conduct (Fiechter, Hitz and Lehmann, 2022). Evidence on the CSRD is still missing, mainly because its outcome data are locked in long, heterogeneous reports.

**Automated analysis of sustainability text.** Domain-adapted language models such as ClimateBERT (Bingler et al., 2022) classify climate-related text, and LLM tools have been proposed to assess reports against disclosure frameworks (Ni et al., 2023). Most of this work classifies passages or scores reports. It rarely records each mandated datapoint with a verifiable source, and it seldom reports error rates against human adjudication.

**Gap.** The ESRS catalogue is predominantly narrative: 58 % of its datapoints are narrative, 15 % semi-narrative, and only 22 % numeric. Research that relies on numeric fields alone misses most of the regime. In addition, a missing datapoint has several legal meanings (not material, phase-in, not disclosed) that existing datasets collapse into one. This study addresses both gaps with a datapoint-level, source-anchored extraction and an explicit model of absence.

## 3. Research design, data and method

**Catalogue.** The unit of observation is the ESRS datapoint as defined in the EFRAG implementation guidance list (IG 3, ESRS Set 1). After correcting two catalogue errors, it contains 1,142 active datapoints: 1,094 topical datapoints across twelve standards and 48 generic minimum-disclosure-requirement (MDR) items, which are repeated for each material topic. One company-year therefore yields 1,382 to 1,430 records.

**Corpus and sample.** A screen of European sustainability reports identified 1,038 companies with 2,183 documents; 809 companies have a routed sustainability statement for both FY2024 and FY2025. The present study uses the frozen first panel:

| Stage | Firms | Company-years | Purpose |
| --- | --- | --- | --- |
| Pilot | 3 | 6 | Full catalogue, deliberately heterogeneous cases (dense code use, no code use, separate statement with phase-in) |
| Extension | 17 | 34 | Test of the rule set on a broader set of firms |
| Panel V1 (frozen) | 20 | 40 | Basis of the reliability measurement |

**Extraction pipeline.** Each company-year passes five stages:

1. Full text in reading order and in column layout, with a page marker per PDF page.
2. Routing: start and end page of the sustainability statement.
3. Search lists per standard with paragraph, label, data type and search anchors.
4. LLM extraction into one JSON record per datapoint; every planned quote is checked verbatim against the full text before it is written.
5. A fail-closed rule gate per package and across years, followed by a repair ledger in which every correction is documented, never edited in place.

**Measurement of absence.** Each record carries a closed *presence* value: reported, not material, phase-in, not disclosed, not applicable, or needs review. *Not disclosed* is reserved for datapoints that are mandatory, material and not deferred, yet missing. Cross-references in the report are resolved before a datapoint counts as absent. Nothing is computed during extraction; disclosed values are recorded as printed.

**Reliability.** Agreement is measured twice: first by a blind second reading with a different model, then by a human adjudicator who checked a stratified random sample of 200 fields directly in the reports. We report Cohen's κ for *presence* and for coded values with cluster-bootstrap confidence intervals, plus a field error rate reweighted to the panel. The pre-registered threshold is κ ≥ 0.80 on the point estimate.

## 4. Preliminary findings

**Completeness and traceability.** The pilot recorded 8,388 datapoint records for six company-years, covering 1,142 of 1,142 catalogue datapoints per unit, plus 662 resolved table cells. All 7,082 quotes were verified verbatim against the source text, and the final check found no errors in any of the 66 packages.

**RQ1: Codes do not locate the content.** Of the 3,799 disclosures actually found, 50.3 % were located through the printed ESRS disclosure code and 49.6 % only through the topic name. One firm reports extensively on policies, actions and targets but never prints an MDR code. A code-based search would therefore miss about half of the material, which questions the assumption that ESRS reports are structured enough for simple automated retrieval.

**RQ2: Absence has a structure.** Across the six pilot units, presence values are distributed as follows:

| Presence value | Share of records |
| --- | --- |
| Reported | 45.3 % |
| Not material | 25.7 % |
| Not disclosed (mandatory, material, not deferred) | 14.2 % |
| Not applicable | 10.4 % |
| Phase-in | 4.3 % |
| Needs review | 0.2 % |

The share of reported datapoints ranges only from 41 % to 50 % per unit despite very different firms. One in seven datapoints is missing without a legal reason, which is itself a substantive finding about compliance in the first reporting year. Correct classification also depends on the reporting year: a July 2025 amendment redefined the phase-in reliefs from FY2025, and several cases would otherwise have been misclassified.

**RQ3: Reliability is good for presence, not yet for values.** Against human adjudication of 200 fields, agreement on presence reaches κ = 0.829 (95 % CI 0.786–0.868), meeting the 0.80 threshold on the point estimate. Agreement on coded values is κ = 0.684 (0.578–0.781) and misses it. The field error rate, reweighted to the panel, is 32.8 % (27.2–38.5 %): 17.9 % are value errors and 14.9 % are source disputes, where the value is correct but the quoted evidence does not carry it. Nine of fifteen value-code disagreements follow from a changed presence value rather than a wrong code. All 109 corrections in the pilot were found through cross-package queries, none by closer reading of single reports, which motivated the cross-year gate.

## 5. Contribution and relevance

**Methodological contribution.** The study offers a reproducible design for using LLMs in empirical sustainability-reporting research: verbatim-verified quotes, a closed answer domain, fail-closed rule gates, a documented repair ledger, frozen panel versions with checksums, and an error rate measured against human adjudication. The central lesson is that reliability comes from rules that scale, not from more careful reading of single cases.

**Empirical contribution.** The first-year evidence shows that the ESRS catalogue is mostly narrative, that half of the disclosures are not addressable through the standard's own codes, and that about one in seven mandatory datapoints is missing without a stated reason. Separating *not material*, *phase-in* and *not disclosed* is necessary for any later study of CSRD effects; collapsing them would confound firm choices with legal reliefs.

**Fit with the conference.** The paper sits at the intersection of two WEAVE themes. It studies a digital transformation of research and assurance practice, the use of AI to read regulatory disclosures, and it does so for the instrument that is meant to steer European industry towards sustainability. Its results are relevant to regulators simplifying the ESRS, to auditors and analysts who rely on automated tools, and to researchers who plan to use CSRD data.

## 6. Limitations and next steps

**Limitations.** The panel is small (20 firms, 40 company-years) and limited to English-language reports, while the corpus also contains Italian, French and German statements. Pilot firms were chosen as stress tests, not as a representative sample, so the presence shares indicate direction rather than population values. The reliability sample shaped the subsequent rule revisions, so its κ values cannot serve as the post-revision measure.

**Next steps until the full paper.**

1. Implement the revised coding rules and re-measure reliability on a fresh random draw from panel version 2, with the same design.
2. Extract a first wave of 60–100 firms for FY2024 and FY2025, restricted to the 196 climate-related datapoints (ESRS E1 and the associated MDR items).
3. Use the staggered national transposition of the CSRD to address RQ4: the same firm may report voluntarily in FY2024 and under a national mandate in FY2025. A two-stage outcome separates whether a measurable climate target is disclosed from how ambitious it is relative to an external 1.5 °C benchmark.

The full paper will report the re-measured error rates, the first-wave descriptive results and, if the wave passes the reliability threshold, first estimates for RQ4.

## References

Bingler, J. A., Kraus, M., Leippold, M., & Webersinke, N. (2022). Cheap talk and cherry-picking: What ClimateBERT has to say on corporate climate risk disclosures. *Finance Research Letters, 47*, 102776.

Christensen, H. B., Hail, L., & Leuz, C. (2021). Mandatory CSR and sustainability reporting: Economic analysis and literature review. *Review of Accounting Studies, 26*(3), 1176–1248.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46.

EFRAG (2024). *Implementation Guidance IG 3: List of ESRS Datapoints*. Brussels: EFRAG.

European Commission (2023). Commission Delegated Regulation (EU) 2023/2772 supplementing Directive 2013/34/EU as regards sustainability reporting standards. *Official Journal of the European Union*, L 2023/2772.

European Parliament & Council (2022). Directive (EU) 2022/2464 as regards corporate sustainability reporting (CSRD). *Official Journal of the European Union*, L 322, 15–80.

Fiechter, P., Hitz, J.-M., & Lehmann, N. (2022). Real effects of a widespread CSR reporting mandate: Evidence from the European Union's CSR Directive. *Journal of Accounting Research, 60*(4), 1499–1549.

Grewal, J., Riedl, E. J., & Serafeim, G. (2019). Market reaction to mandatory nonfinancial disclosure. *Management Science, 65*(7), 3061–3084.

Ni, J., Bingler, J., Colesanti-Senni, C., Kraus, M., Gostlow, G., Schimanski, T., Stammbach, D., Vaghefi, S. A., Wang, Q., Webersinke, N., Wekhof, T., Yu, T., & Leippold, M. (2023). CHATREPORT: Democratizing sustainability disclosure analysis through LLM-based tools. In *Proceedings of EMNLP 2023: System Demonstrations*, 21–51.
