import sys; sys.stdout.reconfigure(encoding="utf-8")
import json, urllib.request, urllib.parse, difflib, time
REFS = [
 ("Bingler2022", "Cheap talk and cherry-picking: What ClimateBERT has to say on corporate climate risk disclosures", "Bingler", 2022),
 ("BrownTucker2011", "Large-sample evidence on firms' year-over-year MD&A modifications", "Brown", 2011),
 ("Christensen2021", "Mandatory CSR and sustainability reporting: economic analysis and literature review", "Christensen", 2021),
 ("Clarkson2008", "Revisiting the relation between environmental performance and environmental disclosure: An empirical analysis", "Clarkson", 2008),
 ("Cohen1960", "A coefficient of agreement for nominal scales", "Cohen", 1960),
 ("Dyer2017", "The evolution of 10-K textual disclosure: Evidence from Latent Dirichlet Allocation", "Dyer", 2017),
 ("HummelSchlick2016", "The relationship between sustainability performance and sustainability disclosure - Reconciling voluntary disclosure theory and legitimacy theory", "Hummel", 2016),
 ("LangSticeLawrence2015", "Textual analysis and international financial reporting: Large sample evidence", "Lang", 2015),
 ("Michelon2015", "CSR reporting practices and the quality of disclosure: An empirical analysis", "Michelon", 2015),
 ("Grewal2019", "Market reaction to mandatory nonfinancial disclosure", "Grewal", 2019),
 ("Fiechter2022", "Real effects of a widespread CSR reporting mandate: Evidence from the European Union's CSR Directive", "Fiechter", 2022),
 ("Ni2023", "CHATREPORT: Democratizing Sustainability Disclosure Analysis through LLM-based Tools", "Ni", 2023),
 ("Wilcoxon1945", "Individual comparisons by ranking methods", "Wilcoxon", 1945),
 ("MannWhitney1947", "On a test of whether one of two random variables is stochastically larger than the other", "Mann", 1947),
 ("Spearman1904", "The proof and measurement of association between two things", "Spearman", 1904),
 ("DixonMood1946", "The statistical sign test", "Dixon", 1946),
 ("DonaldLang2007", "Inference with difference-in-differences and other panel data", "Donald", 2007),
 ("CGM2008", "Bootstrap-based improvements for inference with clustered errors", "Cameron", 2008),
 ("CGM2011", "Robust inference with multiway clustering", "Cameron", 2011),
 ("MacKinnonWebb2017", "Wild bootstrap inference for wildly different cluster sizes", "MacKinnon", 2017),
 ("Roodman2019", "Fast and wild: Bootstrap inference in Stata using boottest", "Roodman", 2019),
 ("LeuzWysocki2016", "The economics of disclosure and financial reporting regulation: Evidence and suggestions for future research", "Leuz", 2016),
 ("Cho2015", "CSR disclosure: the more things change...?", "Cho", 2015),
]
def q(title, author):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": title, "query.author": author, "rows": 8})
    req = urllib.request.Request(url, headers={"User-Agent": "reference-check/1.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)["message"]["items"]
out = []
for key, title, author, year in REFS:
    try:
        items = q(title, author)
    except Exception as e:
        print(key, "ERROR", e); continue
    best, score = None, -1
    for it in items:
        t = (it.get("title") or [""])[0]
        s = difflib.SequenceMatcher(None, t.lower(), title.lower()).ratio()
        y = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        if it.get("type") in ("posted-content",): s -= 0.3
        if y and abs(y - year) > 1: s -= 0.2
        if s > score: best, score = it, s
    it = best
    auth = "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in it.get("author", [])[:12])
    rec = dict(key=key, score=round(score,2), doi=it.get("DOI"), type=it.get("type"),
               year=(it.get("issued", {}).get("date-parts") or [[None]])[0][0],
               title=(it.get("title") or [""])[0], journal=(it.get("container-title") or [""])[0],
               volume=it.get("volume"), issue=it.get("issue"), page=it.get("page") or it.get("article-number"), authors=auth)
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(0.5)
json.dump(out, open("crossref_results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
