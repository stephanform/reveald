"""Robustness: sign tests without pilot firms / without Maxima; gap per firm in each year separately."""
import sys, importlib.util, pandas as pd
from scipy.stats import binomtest, wilcoxon
sys.stdout.reconfigure(encoding="utf-8")
v2 = sys.argv[1]
spec = importlib.util.spec_from_file_location("fd", v2 + "/field_dictionary.py"); fd = importlib.util.module_from_spec(spec); sys.path.insert(0, v2); spec.loader.exec_module(fd)
dom_of = {}
for dp, codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name, c in fd.ANSWER_DOMAINS.items():
        if tuple(c) == tuple(codes): dom_of[dp] = name; break
p = pd.read_csv(v2 + "/panel_long.csv", dtype=str, keep_default_na=False)
p["dom"] = p.datapoint_id.map(dom_of).fillna("")
owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["rep"] = (owed.presence == "reported").astype(float)
SPEC = {"how_specificity": ("specific", "generic"), "description_specificity": ("detailed", "generic"), "whether_and_how": ("yes_specific_mechanism", "yes_generic_only")}
r = p[(p.presence == "reported") & p.dom.isin(SPEC)].copy()
r = r[[v in SPEC[d] for v, d in zip(r.value_code, r.dom)]]
r["gen"] = r.value_code.isin(["generic", "yes_generic_only"]).astype(float); r["env"] = r.topic_axis.isin(["E2", "E3", "E4"])
F = owed.groupby(["company", "value_class"]).rep.mean().unstack()
FY = owed.groupby(["company", "fiscal_year", "value_class"]).rep.mean().unstack(["value_class", "fiscal_year"])
E = r.groupby(["company", "env"]).gen.mean().unstack()
BY = r.groupby(["company", "fiscal_year"]).gen.mean().unstack()
D = pd.DataFrame({
    "gap": F.narrative - F.numeric,
    "env_minus_other": E[True] - E[False],
    "BI_change": BY["2025"] - BY["2024"],
    "narr_change": FY[("narrative", "2025")] - FY[("narrative", "2024")],
    "num_change": FY[("numeric", "2025")] - FY[("numeric", "2024")],
})
D["narr_minus_num_change"] = D.narr_change - D.num_change
for lab, ex in [("all 20", []), ("without pilot (Leifheit, Olvi, TOMRA)", ["Leifheit", "Olvi", "TOMRA_Systems"]), ("without Maxima", ["Maxima_Grupe"])]:
    d = D.drop(index=ex)
    print(f"== {lab} (n={len(d)})")
    for c in D.columns:
        x = d[c]; pos = int((x > 0).sum()); n = int((x != 0).sum())
        print(f"   {c:24s} pos {pos}/{n}  sign p={binomtest(pos, n, 0.5).pvalue:.3g}  Wilcoxon p={wilcoxon(x).pvalue:.3g}")
for fy in ["2024", "2025"]:
    g = FY[("narrative", fy)] - FY[("numeric", fy)]
    print(f"gap {fy}: firms >0 {int((g > 0).sum())}/20, min {g.min():.3f}, median {g.median():.3f}")
x = p[p.datapoint_id.isin(["E1-6_19", "E1-6_20", "E1-6_21", "MDR-A_08", "E1-7_05", "G1-5_06"])].drop_duplicates("datapoint_id")
print(x[["datapoint_id", "data_type", "value_class", "paragraph", "datapoint_name"]].to_string(index=False))
