"""Per-firm indicator table, sample description and illustrative quotes for the full-paper draft."""
import sys, importlib.util, pandas as pd, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
v2, root = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("fd", v2 + "/field_dictionary.py"); fd = importlib.util.module_from_spec(spec); sys.path.insert(0, v2); spec.loader.exec_module(fd)
dom_of = {}
for dp, codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name, c in fd.ANSWER_DOMAINS.items():
        if tuple(c) == tuple(codes): dom_of[dp] = name; break
p = pd.read_csv(v2 + "/panel_long.csv", dtype=str, keep_default_na=False)
o = pd.read_csv(root + "/data/unit_obligation_2026-09-22.csv", dtype=str, keep_default_na=False)
p["dom"] = p.datapoint_id.map(dom_of).fillna("")
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 200)

# sample description
s = o.pivot(index="company", columns="fiscal_year", values="obligation")
s["country"] = o.groupby("company").country_iso2.first()
s["emp_2025"] = o[o.fiscal_year == "2025"].set_index("company").employees_headcount
print("== SAMPLE"); print(s)
print("presence shares:", (p.presence.value_counts(normalize=True) * 100).round(1).to_dict())

owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["rep"] = (owed.presence == "reported").astype(float)
F = owed.groupby(["company", "value_class"]).rep.mean().unstack()
FY = owed.groupby(["company", "fiscal_year", "value_class"]).rep.mean().unstack(["value_class", "fiscal_year"])
nd = p[(p.presence == "not_disclosed") & (p.value_class == "numeric")]
SPEC = {"how_specificity": ("specific", "generic"), "description_specificity": ("detailed", "generic"), "whether_and_how": ("yes_specific_mechanism", "yes_generic_only")}
r = p[(p.presence == "reported") & p.dom.isin(SPEC)].copy()
r = r[[v in SPEC[d] for v, d in zip(r.value_code, r.dom)]]
r["gen"] = r.value_code.isin(["generic", "yes_generic_only"]).astype(float)
r["env"] = r.topic_axis.isin(["E2", "E3", "E4"])
T = pd.DataFrame({
    "narr": F.narrative, "num": F.numeric, "gap": F.narrative - F.numeric,
    "subst": nd.groupby("company").apply(lambda d: (d.company_reported_kind == "qualitative_answer").mean(), include_groups=False),
    "BI": r.groupby("company").gen.mean(),
    "BI_env": r[r.env].groupby("company").gen.mean(), "BI_oth": r[~r.env].groupby("company").gen.mean(),
    "d_narr": FY[("narrative", "2025")] - FY[("narrative", "2024")], "d_num": FY[("numeric", "2025")] - FY[("numeric", "2024")],
    "n_owed": owed.groupby("company").size(), "n_BI": r.groupby("company").size(), "n_env": r[r.env].groupby("company").size(),
})
print("== FIRM TABLE"); print((T * [100, 100, 100, 100, 100, 100, 100, 100, 100, 1, 1, 1]).round(1).sort_values("gap"))
print("== medians"); print((T.median() * 100).round(1))

# examples: same datapoint, generic vs specific, whether_and_how
w = r[r.dom == "whether_and_how"]
cand = w.groupby("datapoint_id").value_code.agg(lambda s: set(s)).loc[lambda x: x.apply(lambda s: {"yes_generic_only", "yes_specific_mechanism"} <= s)]
for dp in ["E1.GOV-3_01"] + [d for d in cand.index if d != "E1.GOV-3_01"][:3]:
    sub = w[w.datapoint_id == dp]
    if sub.empty: continue
    print("\n== EXAMPLE", dp, sub.datapoint_name.iloc[0])
    for code in ["yes_generic_only", "yes_specific_mechanism"]:
        e = sub[(sub.value_code == code) & (sub.quote.str.len().between(60, 330))].head(2)
        for _, x in e.iterrows():
            print(f"  [{code}] {x.company} {x.fiscal_year} p.{x.page}: {x.quote}")
# substitution examples
q = p[(p.company_reported_kind == "qualitative_answer") & (p.value_class == "numeric")]
q = q[q.company_reported_value.str.len().between(60, 300)]
print("\n== SUBSTITUTION EXAMPLES")
for _, x in q[q.topic_axis == "E1"].head(5).iterrows():
    print(f"  {x.company} {x.fiscal_year} {x.datapoint_id} ({x.datapoint_name[:80]}) p.{x.company_reported_page}: {x.company_reported_value}")
