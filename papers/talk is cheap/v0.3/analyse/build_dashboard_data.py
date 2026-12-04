"""Build web/talk_numbers_data.js for the 'Gaps' dashboard (Talk Is Cheap, Numbers Are Scarce).

The file holds COUNTS per firm x year x standard (no rates), so the page can aggregate any slice correctly:
  cells: firm, year, standard, numeric(0/1), voluntary(0/1), in-scope, reported, not disclosed, prose answer, verbal nil
  bi:    firm, year, standard, specificity-graded answers, generic answers
Country = seat state (as in the paper); industry = Fama-French 49 from web/transposition_data.js (same as the suite).

Usage: python -I build_dashboard_data.py <panel_v2_dir> <project_root>
"""
import sys, re, json, importlib.util, datetime
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
v2, root = sys.argv[1], sys.argv[2]
out = root + "/web/talk_numbers_data.js"

spec = importlib.util.spec_from_file_location("fd", v2 + "/field_dictionary.py"); fd = importlib.util.module_from_spec(spec)
sys.path.insert(0, v2); spec.loader.exec_module(fd)
dom_of = {}
for dp, codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name, c in fd.ANSWER_DOMAINS.items():
        if tuple(c) == tuple(codes): dom_of[dp] = name; break

p = pd.read_csv(v2 + "/panel_long.csv", dtype=str, keep_default_na=False)
o = pd.read_csv(root + "/data/unit_obligation_2026-09-22.csv", dtype=str, keep_default_na=False)
t = open(root + "/web/transposition_data.js", encoding="utf-8").read()
TD = json.loads(t[t.index("{"):t.rindex("}") + 1])["companies"]

FIRMS = [  # panel key, display name, pattern in transposition_data.js, pilot
    ("Aeroports_de_Paris", "Aéroports de Paris", "AEROPORTS DE PARIS", 0),
    ("Ariston_Holding", "Ariston Holding", "ARISTON HOLDING NV", 0),
    ("Budimex_SA", "Budimex", "BUDIMEX S.A.", 0),
    ("CIE_Automotive", "CIE Automotive", "CIE AUTOMOTIVE SA", 0),
    ("Elia_Group", "Elia Group", "ELIA GROUP SA", 0),
    ("Global_Dominion_Access", "Global Dominion Access", "GLOBAL DOMINION ACCESS SA", 0),
    ("Grand_City_Properties", "Grand City Properties", "GRAND CITY PROPERTIES SA", 0),
    ("Kone", "KONE", "KONE OYJ", 0),
    ("Leifheit", "Leifheit", "LEIFHEIT AG", 1),
    ("Maxima_Grupe", "Maxima Grupė", "MAXIMA GRUPE", 0),
    ("OMV", "OMV", "OMV AKTIENGESELLSCHAFT", 0),
    ("OVS", "OVS", "OVS SPA", 0),
    ("Olvi", "Olvi", "OLVI OYJ", 1),
    ("Secunet", "secunet", "SECUNET SECURITY NETWORKS AG", 0),
    ("Solstad_Offshore", "Solstad Offshore", "SOLSTAD OFFSHORE ASA", 0),
    ("Swedish_Orphan_Biovitrum_AB", "Swedish Orphan Biovitrum", "SWEDISH ORPHAN BIOVITRUM AB (PUBL)", 0),
    ("TOMRA_Systems", "TOMRA Systems", "TOMRA SYSTEMS AS", 1),
    ("Telekom_Austria", "Telekom Austria", "TELEKOM AUSTRIA AG", 0),
    ("Vestas", "Vestas", "VESTAS WIND SYSTEMS AS", 0),
    ("Zagrebacka_Banka", "Zagrebačka banka", "ZAGREBACKA BANKA DD", 0),
]
key2idx = {k: i for i, (k, *_r) in enumerate(FIRMS)}
firms = []
for k, name, pat, pilot in FIRMS:
    td = [c for c in TD if c["n"] == pat]
    assert len(td) == 1, (k, pat)
    ob = o[o.company == k].set_index("fiscal_year")
    firms.append({
        "name": name, "cc": ob.loc["2025", "country_iso2"], "country": ob.loc["2025", "country_name"],
        "industry": td[0]["i"], "listing_country": td[0]["c"], "pilot": pilot,
        "basis": {y: ob.loc[y, "obligation"] for y in ["2024", "2025"]},
        "emp": {y: int(ob.loc[y, "employees_headcount"]) for y in ["2024", "2025"]},
    })

STD = ["ESRS2", "E1", "E2", "E3", "E4", "E5", "S1", "S2", "S3", "S4", "G1", "MDR"]
NEG = re.compile(r"\b(no|not|none|nor|never|neither|without|zero|nil|n/a|kein\w*|nicht|nie|non|nessun\w*|brak|nije|nema|ei|eikä|"
                 r"ingen|inte|ikke|ne|nėra)\b", re.I)
NUMS = re.compile(r"\d[\d.,]*\s*(?:%|m€|€|EUR|t\b|tCO2|MWh|million|thousand)", re.I)

owed = p[p.presence.isin(["reported", "not_disclosed"]) & p.value_class.isin(["numeric", "narrative"])].copy()
owed["num"] = (owed.value_class == "numeric").astype(int)
owed["vol"] = (owed.voluntary == "yes").astype(int)
owed["rep"] = (owed.presence == "reported").astype(int)
owed["nd"] = (owed.presence == "not_disclosed").astype(int)
owed["subst"] = (owed.nd.astype(bool) & (owed.company_reported_kind == "qualitative_answer")).astype(int)
owed["nil"] = (owed.subst.astype(bool) & (owed.num == 1) & owed.company_reported_value.str.contains(NEG)
               & ~owed.company_reported_value.str.contains(NUMS)).astype(int)
g = owed.groupby(["company", "fiscal_year", "topic_axis", "num", "vol"]).agg(
    n=("rep", "size"), rep=("rep", "sum"), nd=("nd", "sum"), subst=("subst", "sum"), nil=("nil", "sum")).reset_index()
cells = [[key2idx[r.company], int(r.fiscal_year), STD.index(r.topic_axis), int(r.num), int(r.vol),
          int(r.n), int(r.rep), int(r.nd), int(r.subst), int(r.nil)] for r in g.itertuples()]

SPEC = {"how_specificity": ("specific", "generic"), "description_specificity": ("detailed", "generic"),
        "whether_and_how": ("yes_specific_mechanism", "yes_generic_only")}
p["dom"] = p.datapoint_id.map(dom_of).fillna("")
r = p[(p.presence == "reported") & p.dom.isin(SPEC)].copy()
r = r[[v in SPEC[d] for v, d in zip(r.value_code, r.dom)]]
r["gen"] = r.value_code.isin(["generic", "yes_generic_only"]).astype(int)
b = r.groupby(["company", "fiscal_year", "topic_axis"]).agg(n=("gen", "size"), gen=("gen", "sum")).reset_index()
bi = [[key2idx[x.company], int(x.fiscal_year), STD.index(x.topic_axis), int(x.n), int(x.gen)] for x in b.itertuples()]

data = {
    "generated": datetime.date.today().isoformat(),
    "panel": "ESRS datapoint panel, version 2 (frozen 2026-11-01), 47,216 records",
    "standards": STD,
    "standardNames": {"ESRS2": "ESRS 2 General disclosures", "E1": "E1 Climate change", "E2": "E2 Pollution",
                      "E3": "E3 Water & marine resources", "E4": "E4 Biodiversity & ecosystems",
                      "E5": "E5 Resource use & circular economy", "S1": "S1 Own workforce", "S2": "S2 Workers in the value chain",
                      "S3": "S3 Affected communities", "S4": "S4 Consumers & end-users", "G1": "G1 Business conduct",
                      "MDR": "Minimum disclosure requirements"},
    "reliability": {"kappaPresence": [0.777, 0.710, 0.843], "kappaCode": [0.834, 0.718, 0.943], "fieldError": [12.9, 6.1, 19.6]},
    "firms": firms,
    "cellKeys": ["firm", "year", "std", "numeric", "voluntary", "inScope", "reported", "notDisclosed", "prose", "nil"],
    "cells": cells,
    "biKeys": ["firm", "year", "std", "answers", "generic"],
    "bi": bi,
}
js = "// Generated by build_dashboard_data.py; do not edit by hand.\nconst TALK_NUMBERS_DATA = " + \
     json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(out, "w", encoding="utf-8").write(js)
print("written", out, len(js), "bytes;", len(cells), "cells;", len(bi), "bi rows")
# consistency with the paper: totals
print("in-scope narrative/numeric:", g[g.num == 0].n.sum(), g[g.num == 1].n.sum(), "| prose:", owed[owed.num == 1].subst.sum(),
      "| nil:", owed.nil.sum(), "| BI answers:", len(r))
