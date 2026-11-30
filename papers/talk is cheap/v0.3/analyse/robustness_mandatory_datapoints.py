"""Robustness: restrict the quantification gap to datapoints that the EFRAG catalogue does not flag as voluntary."""
import sys, pandas as pd
from scipy.stats import binomtest, wilcoxon
sys.stdout.reconfigure(encoding="utf-8")
p = pd.read_csv(sys.argv[1] + "/panel_long.csv", dtype=str, keep_default_na=False)
owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["rep"] = (owed.presence == "reported").astype(float)
print("voluntary flag among owed rows:", owed.groupby("value_class").voluntary.apply(lambda s: (s == "yes").mean()).round(3).to_dict())
print("reporting rate by value_class x voluntary:")
print(owed.groupby(["value_class", "voluntary"]).rep.agg(["size", "mean"]).round(3))
for lab, d in [("all owed", owed), ("catalogue-mandatory datapoints only", owed[owed.voluntary != "yes"])]:
    F = d.groupby(["company", "value_class"]).rep.mean().unstack()
    g = F.narrative - F.numeric; pos = int((g > 0).sum())
    print(f"{lab}: n rows {len(d)}, firms gap>0 {pos}/20, median gap {g.median():.3f}, min {g.min():.3f}, "
          f"sign p={binomtest(pos, 20, 0.5).pvalue:.2g}, Wilcoxon p={wilcoxon(g).pvalue:.2g}")
