import sys, json, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
celex = ["32022L2464", "32023R2772", "32025R1416", "32025L0794", "32026L0470"]
vals = " ".join(f'"{c}"^^xsd:string' for c in celex)
q = f"""
PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?celex ?date ?title WHERE {{
  VALUES ?celex {{ {vals} }}
  ?work cdm:resource_legal_id_celex ?celex .
  OPTIONAL {{ ?work cdm:work_date_document ?date }}
  ?exp cdm:expression_belongs_to_work ?work ;
       cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> ;
       cdm:expression_title ?title .
}}"""
url = "https://publications.europa.eu/webapi/rdf/sparql?" + urllib.parse.urlencode({"query": q, "format": "application/sparql-results+json"})
req = urllib.request.Request(url, headers={"User-Agent": "reference-check/1.0", "Accept": "application/sparql-results+json"})
with urllib.request.urlopen(req, timeout=60) as r:
    for b in json.load(r)["results"]["bindings"]:
        print(b["celex"]["value"], "|", b.get("date", {}).get("value"), "|", b["title"]["value"][:400])
