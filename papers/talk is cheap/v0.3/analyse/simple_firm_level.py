import sys, importlib.util, numpy as np, pandas as pd
from scipy.stats import binomtest, wilcoxon, ttest_rel, spearmanr, mannwhitneyu
v2, root = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("fd", v2 + "/field_dictionary.py"); fd = importlib.util.module_from_spec(spec); sys.path.insert(0, v2); spec.loader.exec_module(fd)
dom_of = {}
for dp, codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name, c in fd.ANSWER_DOMAINS.items():
        if tuple(c) == tuple(codes): dom_of[dp] = name; break
p = pd.read_csv(v2 + "/panel_long.csv", dtype=str, keep_default_na=False)
o = pd.read_csv(root + "/data/unit_obligation_2026-09-22.csv", dtype=str, keep_default_na=False)[["company","fiscal_year","obligation","employees_headcount"]]
p = p.merge(o, on=["company","fiscal_year"], how="left")
p["dom"] = p.datapoint_id.map(dom_of).fillna("")
owed = p[p.presence.isin(["reported","not_disclosed"]) & p.value_class.isin(["numeric","narrative"])].copy()
owed["rep"] = (owed.presence=="reported").astype(float)

def sign(x, label):
    x = np.asarray(x); pos=(x>0).sum(); neg=(x<0).sum(); n=pos+neg
    b = binomtest(int(pos), int(n), 0.5).pvalue
    w = wilcoxon(x).pvalue
    t = ttest_rel(x, np.zeros_like(x)).pvalue
    print(f"{label}: n={len(x)} pos={pos} neg={neg} median={np.median(x):.3f} mean={x.mean():.3f}  sign-test p={b:.2g}  Wilcoxon p={w:.2g}  paired t p={t:.2g}")

# 1 gap per firm (both years pooled)
F = owed.groupby(["company","value_class"]).rep.mean().unstack()
sign(F.narrative - F.numeric, "RQ1 gap narrative-numeric per firm")
print("   firm gaps min/max:", round((F.narrative-F.numeric).min(),3), round((F.narrative-F.numeric).max(),3))

# 4 year change per firm: narrative change minus numeric change
FY = owed.groupby(["company","fiscal_year","value_class"]).rep.mean().unstack(["value_class","fiscal_year"])
d_nar = FY[("narrative","2025")] - FY[("narrative","2024")]
d_num = FY[("numeric","2025")] - FY[("numeric","2024")]
sign(d_nar, "RQ4 change narrative 24->25")
sign(d_num, "RQ4 change numeric 24->25")
sign(d_nar - d_num, "RQ4 narrative change minus numeric change")

# 2 substitution per firm
nd = p[(p.presence=="not_disclosed") & (p.value_class=="numeric")]
S = nd.groupby("company").apply(lambda d: (d.company_reported_kind=="qualitative_answer").mean(), include_groups=False)
print(f"RQ2 substitution per firm: firms>0 {int((S>0).sum())}/20, median {S.median():.3f}, min {S.min():.3f}, max {S.max():.3f}")

# 3 boilerplate
SPEC = {"how_specificity":("specific","generic"),"description_specificity":("detailed","generic"),"whether_and_how":("yes_specific_mechanism","yes_generic_only")}
r = p[(p.presence=="reported") & p.dom.isin(SPEC)].copy()
r = r[[v in SPEC[d] for v,d in zip(r.value_code, r.dom)]]
r["gen"] = r.value_code.isin(["generic","yes_generic_only"]).astype(float)
B = r.groupby("company").gen.mean()
print(f"RQ3 BI per firm: median {B.median():.3f}, min {B.min():.3f}, max {B.max():.3f}")
r["env"] = r.topic_axis.isin(["E2","E3","E4"])
E = r.groupby(["company","env"]).gen.mean().unstack().dropna()
sign(E[True]-E[False], "RQ3 BI E2-E4 minus other (firms with both)")
BY = r.groupby(["company","fiscal_year"]).gen.mean().unstack()
sign(BY["2025"]-BY["2024"], "RQ3 BI change 24->25")
print("   BI rank corr 24/25:", round(spearmanr(BY["2024"],BY["2025"]).statistic,3))

# determinants at firm level (n=20)
emp = p.groupby("company").employees_headcount.apply(lambda s: np.log(pd.to_numeric(s).mean()))
gap = F.narrative - F.numeric
for a,b,l in [(gap,emp,"gap~log size"),(B,emp,"BI~log size"),(B,gap,"BI~gap")]:
    s = spearmanr(a,b); print(f"Spearman {l}: rho={s.statistic:.3f} p={s.pvalue:.3f}")
obl = p.groupby("company").obligation.agg(lambda s: "/".join(sorted(set(s))))
m = obl=="mandatory"; v = obl=="voluntary"
print("obligation groups:", obl.value_counts().to_dict())
print(f"gap mandatory vs voluntary: {gap[m].median():.3f} vs {gap[v].median():.3f}, MWU p={mannwhitneyu(gap[m],gap[v]).pvalue:.3f}")
print(f"BI  mandatory vs voluntary: {B[m].median():.3f} vs {B[v].median():.3f}, MWU p={mannwhitneyu(B[m],B[v]).pvalue:.3f}")
