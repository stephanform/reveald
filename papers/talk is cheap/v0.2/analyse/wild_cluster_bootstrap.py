"""Wild cluster bootstrap inference for the WEAVE 2027 abstract "Talk Is Cheap, Numbers Are Scarce".

Wild cluster bootstrap-t with the null imposed (WCR), Rademacher weights, clusters = firms (G = 20),
following Cameron, Gelbach and Miller (2008). Confidence intervals by test inversion (as in
Roodman et al., 2019, boottest). Linear (probability) models estimated by OLS.

Usage:
    python -I wild_cluster_bootstrap.py <panel_v2_dir> <project_root> <out_dir>
"""
import sys
import importlib.util
import numpy as np
import pandas as pd

B = 99_999
SEED = 20261120
ALPHA = 0.05

v2, root, out = sys.argv[1], sys.argv[2], sys.argv[3]

# ---------------------------------------------------------------- data
spec = importlib.util.spec_from_file_location("fd", v2 + "/field_dictionary.py")
fd = importlib.util.module_from_spec(spec)
sys.path.insert(0, v2)
spec.loader.exec_module(fd)
dom_of = {}
for dp, codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name, c in fd.ANSWER_DOMAINS.items():
        if tuple(c) == tuple(codes):
            dom_of[dp] = name
            break

p = pd.read_csv(v2 + "/panel_long.csv", dtype=str, keep_default_na=False)
o = pd.read_csv(root + "/data/unit_obligation_2026-09-22.csv", dtype=str, keep_default_na=False)
o = o[["company", "fiscal_year", "obligation", "employees_headcount"]]
p = p.merge(o, on=["company", "fiscal_year"], how="left")
p["dom"] = p.datapoint_id.map(dom_of).fillna("")
p["unit"] = p.company + "_" + p.fiscal_year
p["y25"] = (p.fiscal_year == "2025").astype(float)

firms = sorted(p.company.unique())
fid = {f: i for i, f in enumerate(firms)}
G = len(firms)
rng = np.random.default_rng(SEED)
V = rng.choice(np.array([-1.0, 1.0]), size=(B, G))  # one draw matrix, reused for every test


def dummies(s, prefix):
    d = pd.get_dummies(s, prefix=prefix, dtype=float)
    return d.iloc[:, 1:]  # drop reference category


class Model:
    def __init__(self, y, X, cl):
        self.y = np.asarray(y, float)
        self.X = np.asarray(X, float)
        self.names = list(X.columns)
        self.cl = np.asarray(cl)
        self.N, self.k = self.X.shape
        self.XtXi = np.linalg.inv(self.X.T @ self.X)
        self.beta = self.XtXi @ self.X.T @ self.y
        self.u = self.y - self.X @ self.beta
        self.c = G / (G - 1) * (self.N - 1) / (self.N - self.k)
        self.idx = [np.where(self.cl == g)[0] for g in range(G)]

    def scores(self, u):
        return np.vstack([self.X[i].T @ u[i] for i in self.idx])  # G x k

    def crve_se(self, j):
        a = self.XtXi[j]
        s = self.scores(self.u) @ a
        return np.sqrt(self.c * np.sum(s ** 2))

    def wcr_p(self, j, b0, t_obs=None):
        """WCR bootstrap p-value (symmetric) for H0: beta_j = b0."""
        a = self.XtXi[j]
        if t_obs is None:
            t_obs = (self.beta[j] - b0) / self.crve_se(j)
        others = [m for m in range(self.k) if m != j]
        Xr = self.X[:, others]
        yr = self.y - b0 * self.X[:, j]
        br = np.linalg.lstsq(Xr, yr, rcond=None)[0]
        ur = yr - Xr @ br
        S = self.scores(ur)                       # G x k
        D = S @ self.XtXi                         # G x k   (delta* = V @ D)
        w = S @ a                                 # G
        M = np.vstack([(self.X[i] @ a) @ self.X[i] for i in self.idx])  # G x k
        Delta = V @ D                             # B x k
        sstar = V * w - Delta @ M.T               # B x G
        se_star = np.sqrt(self.c * np.sum(sstar ** 2, axis=1))
        t_star = Delta[:, j] / se_star
        return np.mean(np.abs(t_star) >= abs(t_obs) - 1e-12)

    def ci(self, j):
        b, se = self.beta[j], self.crve_se(j)

        def f(b0):
            return self.wcr_p(j, b0) - ALPHA

        def solve(lo, hi):  # f(lo) and f(hi) of opposite sign
            for _ in range(40):
                mid = (lo + hi) / 2
                if np.sign(f(mid)) == np.sign(f(lo)):
                    lo = mid
                else:
                    hi = mid
            return (lo + hi) / 2

        out_lo, out_hi = b - 8 * se, b + 8 * se
        return solve(out_lo, b), solve(b, out_hi)

    def report(self, label, term):
        from scipy.stats import t as tdist
        j = self.names.index(term)
        b, se = self.beta[j], self.crve_se(j)
        tval = b / se
        p_crve = 2 * tdist.sf(abs(tval), G - 1)
        p_wcr = self.wcr_p(j, 0.0, tval)
        lo, hi = self.ci(j)
        return dict(model=label, term=term, N=self.N, G=G, coef=b, se_crve=se, t=tval,
                    p_crve_tG1=p_crve, p_wcr=p_wcr, ci_lo=lo, ci_hi=hi)


rows = []

# ---------------------------------------------------------------- RQ1 quantification gap (datapoint level)
owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["rep"] = (owed.presence == "reported").astype(float)
owed["numeric"] = (owed.value_class == "numeric").astype(float)
cl = owed.company.map(fid).values
FE_std = dummies(owed.topic_axis, "std").reset_index(drop=True)
FE_firm = dummies(owed.company, "firm").reset_index(drop=True)
base = owed.reset_index(drop=True)

X = pd.DataFrame({"const": 1.0, "numeric": base.numeric})
rows.append(Model(base.rep, X, cl).report("RQ1a raw gap", "numeric"))

X = pd.concat([pd.DataFrame({"const": 1.0, "numeric": base.numeric, "y25": base.y25}), FE_std, FE_firm], axis=1)
rows.append(Model(base.rep, X, cl).report("RQ1b gap | standard FE, firm FE, year", "numeric"))

# year change, separately for narrative and numeric (within firm and standard)
X = pd.concat([pd.DataFrame({"const": 1.0, "numeric": base.numeric,
                             "nar_x_y25": (1 - base.numeric) * base.y25,
                             "num_x_y25": base.numeric * base.y25}), FE_std, FE_firm], axis=1)
m = Model(base.rep, X, cl)
rows.append(m.report("RQ4a change 2024->2025 | FE", "nar_x_y25"))
rows.append(m.report("RQ4a change 2024->2025 | FE", "num_x_y25"))
X = pd.concat([pd.DataFrame({"const": 1.0, "numeric": base.numeric, "y25": base.y25,
                             "numeric_x_y25": base.numeric * base.y25}), FE_std, FE_firm], axis=1)
rows.append(Model(base.rep, X, cl).report("RQ4b difference of changes | FE", "numeric_x_y25"))

# ---------------------------------------------------------------- RQ2 substitution
nd = p[(p.presence == "not_disclosed") & (p.value_class == "numeric")].reset_index(drop=True)
X = pd.DataFrame({"const": np.ones(len(nd))})
rows.append(Model((nd.company_reported_kind == "qualitative_answer").astype(float), X,
                  nd.company.map(fid).values).report("RQ2 substitution rate", "const"))

# ---------------------------------------------------------------- RQ3 boilerplate (answer level)
SPEC = {"how_specificity": ("specific", "generic"), "description_specificity": ("detailed", "generic"),
        "whether_and_how": ("yes_specific_mechanism", "yes_generic_only")}
r = p[(p.presence == "reported") & p.dom.isin(SPEC)].copy()
r = r[[v in SPEC[d] for v, d in zip(r.value_code, r.dom)]].reset_index(drop=True)
r["gen"] = r.value_code.isin(["generic", "yes_generic_only"]).astype(float)
clr = r.company.map(fid).values
rows.append(Model(r.gen, pd.DataFrame({"const": np.ones(len(r))}), clr).report("RQ3a boilerplate index", "const"))
X = pd.DataFrame({"const": 1.0, "env_E2_E4": r.topic_axis.isin(["E2", "E3", "E4"]).astype(float)})
rows.append(Model(r.gen, X, clr).report("RQ3b E2-E4 vs other standards", "env_E2_E4"))
X = pd.concat([pd.DataFrame({"const": 1.0, "env_E2_E4": r.topic_axis.isin(["E2", "E3", "E4"]).astype(float)}),
               dummies(r.company, "firm")], axis=1)
rows.append(Model(r.gen, X, clr).report("RQ3c E2-E4 vs other | firm FE", "env_E2_E4"))
X = pd.concat([pd.DataFrame({"const": 1.0, "y25": r.y25}), dummies(r.company, "firm")], axis=1)
rows.append(Model(r.gen, X, clr).report("RQ3d change 2024->2025 | firm FE", "y25"))

# ---------------------------------------------------------------- RQ4 unit level (40 company-years, G = 20)
rr = lambda d: (d.presence == "reported").mean()
U = pd.DataFrame({
    "BI": r.groupby("unit").gen.mean(),
    "rr_num": owed[owed.numeric == 1].groupby("unit").apply(rr, include_groups=False),
    "rr_nar": owed[owed.numeric == 0].groupby("unit").apply(rr, include_groups=False),
})
U["gap"] = U.rr_nar - U.rr_num
meta = p.groupby("unit").agg(company=("company", "first"), y25=("y25", "first"),
                             obl=("obligation", "first"), emp=("employees_headcount", "first"))
U = U.join(meta).reset_index()
U["log_emp"] = np.log(pd.to_numeric(U.emp))
U["mandatory"] = (U.obl == "mandatory").astype(float)
clu = U.company.map(fid).values
for dep, reg, lab in [("gap", "log_emp", "RQ4c gap on log headcount"),
                      ("gap", "mandatory", "RQ4d gap on mandatory"),
                      ("BI", "mandatory", "RQ4e BI on mandatory"),
                      ("BI", "gap", "RQ4f BI on gap")]:
    X = pd.DataFrame({"const": 1.0, reg: U[reg], "y25": U.y25})
    rows.append(Model(U[dep], X, clu).report(lab, reg))

res = pd.DataFrame(rows)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
print(res.round(4).to_string(index=False))
res.to_csv(out + "/wcb_results.csv", index=False)

# firm-level descriptive checks (n = 20 independent firms)
from scipy.stats import spearmanr
F = U.groupby("company")[["BI", "gap", "log_emp"]].mean()
for a_, b_ in [("BI", "gap"), ("gap", "log_emp"), ("BI", "log_emp")]:
    s = spearmanr(F[a_], F[b_])
    print(f"firm-level Spearman {a_}~{b_}: rho={s.statistic:.3f} p={s.pvalue:.3f}")
W = U.pivot(index="company", columns="y25", values="BI")
print("BI rank correlation 2024/2025 (n=20):", round(spearmanr(W[0.0], W[1.0]).statistic, 3))
