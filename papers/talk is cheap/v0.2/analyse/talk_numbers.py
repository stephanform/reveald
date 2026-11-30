import sys, importlib.util, pandas as pd, numpy as np
v2=sys.argv[1]; root=sys.argv[2]
spec=importlib.util.spec_from_file_location("fd", v2+"/field_dictionary.py"); fd=importlib.util.module_from_spec(spec); sys.path.insert(0,v2); spec.loader.exec_module(fd)
dom_of={}
for dp,codes in fd.NARRATIVE_ANSWER_DOMAINS.items():
    for name,c in fd.ANSWER_DOMAINS.items():
        if tuple(c)==tuple(codes): dom_of[dp]=name; break
p=pd.read_csv(v2+'/panel_long.csv',dtype=str,keep_default_na=False)
o=pd.read_csv(root+'/data/unit_obligation_2026-09-22.csv',dtype=str,keep_default_na=False)[['company','fiscal_year','obligation','employees_headcount','country_iso2']]
p=p.merge(o,on=['company','fiscal_year'],how='left')
p['dom']=p.datapoint_id.map(dom_of).fillna('')
p['unit']=p.company+'_'+p.fiscal_year
print("units",p.unit.nunique(),"rows",len(p))
SPEC={'how_specificity':('specific','generic'),'description_specificity':('detailed','generic'),'whether_and_how':('yes_specific_mechanism','yes_generic_only')}
r=p[(p.presence=='reported')&p.dom.isin(SPEC)].copy()
r['pos']=[v in SPEC[d] for v,d in zip(r.value_code,r.dom)]
r=r[r.pos]; r['gen']=r.value_code.isin(['generic','yes_generic_only'])
print("== specificity rows",len(r)); print(r.groupby('dom').agg(n=('gen','size'),gen=('gen','mean')).round(3))
print("datapoints in specificity domains:", p[p.dom.isin(SPEC)].datapoint_id.nunique())
owed=p[p.presence.isin(['reported','not_disclosed'])]
def rr(df): return (df.presence=='reported').mean()
print("== reporting rate among owed rows by value_class"); print(owed.groupby('value_class').apply(lambda d: pd.Series({'n':len(d),'rr':rr(d)}),include_groups=False).round(3))
print("== by axis numeric vs narrative rr")
t=owed[owed.value_class.isin(['numeric','narrative'])].groupby(['topic_axis','value_class']).apply(rr,include_groups=False).unstack().round(3); t['gap']=t.narrative-t.numeric; print(t)
print("== BI by axis"); print(r.groupby('topic_axis').gen.agg(['size','mean']).round(3))
# substitution
nd_num=p[(p.presence=='not_disclosed')&(p.value_class=='numeric')]
print("== not_disclosed numeric",len(nd_num),"with qualitative_answer",(nd_num.company_reported_kind=='qualitative_answer').sum())
print(pd.crosstab(p.company_reported_kind,p.value_class))
# unit level
U=pd.DataFrame({
 'BI':r.groupby('unit').gen.mean(),
 'n_spec':r.groupby('unit').size(),
 'rr_num':owed[owed.value_class=='numeric'].groupby('unit').apply(rr,include_groups=False),
 'rr_nar':owed[owed.value_class=='narrative'].groupby('unit').apply(rr,include_groups=False),
 'subst':p[p.company_reported_kind=='qualitative_answer'].groupby('unit').size(),
}).fillna({'subst':0})
U['gap']=U.rr_nar-U.rr_num
meta=p.groupby('unit').agg(company=('company','first'),fy=('fiscal_year','first'),obl=('obligation','first'),emp=('employees_headcount','first'),cty=('country_iso2','first'))
U=U.join(meta); U['emp']=pd.to_numeric(U.emp,errors='coerce')
pd.set_option('display.width',200)
print(U.round(3).sort_values('BI'))
print("== describe"); print(U[['BI','rr_num','rr_nar','gap','subst']].describe().round(3))
from scipy.stats import spearmanr, mannwhitneyu
for a,b in [('BI','gap'),('BI','rr_num'),('BI','rr_nar'),('rr_num','rr_nar'),('BI','emp'),('gap','emp')]:
    s=spearmanr(U[a],U[b],nan_policy='omit'); print(a,b,round(s.statistic,3),round(s.pvalue,4))
w=U.pivot_table(index='company',columns='fy',values=['BI','gap','rr_num'])
for m in ['BI','gap','rr_num']:
    s=spearmanr(w[(m,'2024')],w[(m,'2025')]); print('yoy',m,round(s.statistic,3),round(s.pvalue,4), 'mean24',round(w[(m,'2024')].mean(),3),'mean25',round(w[(m,'2025')].mean(),3))
for m in ['BI','gap','rr_num','rr_nar']:
    a=U[U.obl=='mandatory'][m]; b=U[U.obl=='voluntary'][m]; print('obl',m,round(a.mean(),3),round(b.mean(),3),round(mannwhitneyu(a,b).pvalue,3))
# variance decomposition of BI: firm vs year
firm_means=U.groupby('company').BI.transform('mean'); print("share of BI variance between firms", round(1-((U.BI-firm_means)**2).sum()/((U.BI-U.BI.mean())**2).sum(),3))
# E1 specific
e=r[r.topic_axis=='E1']; print("E1 BI",round(e.gen.mean(),3),len(e))
eo=owed[owed.topic_axis=='E1']; print("E1 rr num/nar", round(rr(eo[eo.value_class=='numeric']),3), round(rr(eo[eo.value_class=='narrative']),3))
# Pilot vs stage E check
U['pilot']=U.company.isin(['Leifheit','Olvi','TOMRA_Systems']); print(U.groupby('pilot')[['BI','gap']].mean().round(3))
U.to_csv(sys.argv[3])
