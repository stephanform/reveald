"""Robustness: treat verbal nil statements (prose asserting that a quantity is zero) as reported numbers.
Classification is a keyword heuristic over company_reported_value (multilingual negations); it is approximate."""
import sys, re, numpy as np, pandas as pd
from scipy.stats import binomtest, wilcoxon
sys.stdout.reconfigure(encoding="utf-8")
p = pd.read_csv(sys.argv[1] + "/panel_long.csv", dtype=str, keep_default_na=False)
NEG = re.compile(r"\b(no|not|none|nor|never|neither|without|zero|nil|n/a|"
                 r"kein\w*|nicht|nie|"            # de
                 r"non|nessun\w*|"                  # it
                 r"nie|brak|"                       # pl
                 r"nije|nema|"                      # hr
                 r"ei|eikä|"                        # fi
                 r"ingen|inte|ikke|"                # sv/no/da
                 r"ne|nėra)\b", re.I)
q = p[(p.company_reported_kind == "qualitative_answer") & (p.value_class == "numeric")].copy()
q["nil"] = q.company_reported_value.str.contains(NEG) & ~q.company_reported_value.str.contains(r"\d[\d.,]*\s*(%|m€|€|EUR|t\b|tCO2|MWh|million|thousand)", case=False)
print(f"substitutions (numeric, qualitative_answer): {len(q)}; verbal nil statements (heuristic): {q.nil.sum()} ({q.nil.mean():.0%})")
print("nil by standard:", q[q.nil].topic_axis.value_counts().to_dict())
owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["rep"] = (owed.presence == "reported").astype(float)
owed["rep_nil"] = owed.rep
owed.loc[owed.row_key.isin(q[q.nil].row_key), "rep_nil"] = 1.0
for col, lab in [("rep", "coding rules (main)"), ("rep_nil", "nil statements counted as reported")]:
    F = owed.groupby(["company", "value_class"])[col].mean().unstack()
    g = F.narrative - F.numeric
    pos = int((g > 0).sum())
    print(f"{lab}: numeric rate {owed[owed.value_class=='numeric'][col].mean():.3f}, firms with gap>0 {pos}/20, "
          f"median gap {g.median():.3f}, min {g.min():.3f}, sign p={binomtest(pos, 20, 0.5).pvalue:.2g}, Wilcoxon p={wilcoxon(g).pvalue:.2g}")
