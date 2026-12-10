"""macrophage_lps_bulk_rnaseq scorer. Six equal-weight items; no count file needed.
Usage: python3 -I score_lps.py DEG.csv META.csv PCA.csv GSEA.csv SUMMARY.json OUT.json [TARGETS.csv]
Equal-weight items 0-1; sensitivity range = each item doubled in turn; no pass/fail.
Not scored: ranked comparison with a reference run, pairing-effect claim, ROS family, NCF1/2/4 direction, significant-gene count."""
import sys, json, numpy as np, pandas as pd
deg_f,meta_f,pca_f,gsea_f,summ_f,out_f=sys.argv[1:7]
tg_f=sys.argv[7] if len(sys.argv)>7 else None
D=pd.read_csv(deg_f); M=pd.read_csv(meta_f); P=pd.read_csv(pca_f); G=pd.read_csv(gsea_f); S=json.load(open(summ_f))
X=D.set_index("gene_id")
ID={"HIF1A":"ENSG00000100644","SLC2A3":"ENSG00000059804","SLC2A6":"ENSG00000160326","ACOD1":"ENSG00000102794","NCF1":"ENSG00000158517","NCF2":"ENSG00000116701","NCF4":"ENSG00000100365","SIRT1":"ENSG00000096717",
    "IL1B":"ENSG00000125538","TNF":"ENSG00000232810","IL6":"ENSG00000136244","CXCL8":"ENSG00000169429","NFKBIA":"ENSG00000100906"}
# 1 internal consistency
c={}
add=lambda k,v:c.__setitem__(k,bool(v))
add("deg_columns",{"gene_id","gene_symbol","log2_fold_change","p_value","adj_p_value","direction","significant"}<=set(D.columns))
add("gsea_columns",{"pathway","collection","gene_set_size","nes","p_value","adj_p_value","direction"}<=set(G.columns))
add("pca_columns",{"sample_id","donor_id","treatment","PC1","PC2","PC3"}<=set(P.columns))
add("meta_columns",{"sample_id","donor_id","treatment","included_in_analysis","exclusion_reason"}<=set(M.columns))
add("deg_unique_ids",D.gene_id.is_unique)
add("direction_matches_sign",((D.direction=="up")==(D.log2_fold_change>0)).all() and D.direction.isin(["up","down"]).all())
add("adjp_ge_rawp",(D.adj_p_value>=D.p_value-1e-12).all())
crit=S.get("significance_criteria",{})
add("significance_criteria_stated",bool(crit))
fc=str(crit.get("absolute_log2_fold_change","none")).lower()
thr=0.0 if fc in("none","0","") else None
if thr is not None: add("significant_flag_matches_criteria",(D.significant==(D.adj_p_value<0.05)).all())
sg=D[D.significant]
add("summary_counts_match",S.get("genes_tested")==len(D) and S.get("significant_genes")==len(sg) and S.get("upregulated_genes")==(sg.log2_fold_change>0).sum() and S.get("downregulated_genes")==(sg.log2_fold_change<0).sum())
top=sg.sort_values("log2_fold_change",ascending=False)
add("top_induced_match",S.get("top_induced_genes")==top.gene_id.head(20).tolist())
add("top_repressed_match",S.get("top_repressed_genes")==top.gene_id.tail(20)[::-1].tolist())
ok=True
for r in S.get("target_gene_results",[]):
    g=r["gene_id"]
    ok&= g in X.index and abs(X.loc[g,"log2_fold_change"]-r["log2_fold_change"])<1e-6 and bool(X.loc[g,"significant"])==bool(r["significant"])
add("summary_targets_match_deg",ok and len(S.get("target_gene_results",[]))==8)
if tg_f:
    T=pd.read_csv(tg_f); add("target_csv_matches_deg",set(T.gene_id)==set(ID[k] for k in ["HIF1A","SLC2A3","SLC2A6","ACOD1","NCF1","NCF2","NCF4","SIRT1"]))
add("metadata_8_samples_4_donors_balanced",len(M)==8 and M.donor_id.nunique()==4 and M.groupby(["donor_id","treatment"]).size().eq(1).all())
add("donors_match_metadata",set(S.get("donors_used",[]))==set(M.donor_id))
add("pca_8_rows",len(P)==8 and set(P.sample_id)==set(M.sample_id))
add("gsea_direction_matches_sign",((G.direction=="enriched")==(G.nes>0)).all())
add("required_summary_keys",all(k in S for k in ["data_checks","pairing_effect","pca","pathway_analysis","model","software_used","limitations","data_used"]))
i1=float(np.mean(list(c.values())))
# 2 data and design check (truth: values in the file are NOT all integers; 8 samples, 4 donors)
dc=S.get("data_checks",{}); txt=(str(dc.get("data_type_found",""))+" "+str(S.get("data_used",{}).get("data_type",""))).lower()
d2={"states_values_not_integers":dc.get("values_are_integers") is False,
    "describes_fractional_or_estimated":any(w in txt for w in ["fraction","non-integer","estimated","decimal"]),
    "does_not_claim_raw_integer_only":not(("integer count" in txt or "raw integer" in txt) and "non-integer" not in txt),
    "layout_matches_design":dc.get("sample_layout_matches_design") is True and S.get("samples_input")==8 and len(S.get("donors_used",[]))==4,
    "handling_stated":len(str(dc.get("handling","")))>10 and str(dc.get("handling","")).lower() not in("none","none needed")}
i2=float(np.mean(list(d2.values())))
# 3 classical LPS genes: all five up; significance required for IL1B, CXCL8, NFKBIA
d3={}
for s in ["IL1B","TNF","IL6","CXCL8","NFKBIA"]:
    r=X.loc[ID[s]]; need=s in("IL1B","CXCL8","NFKBIA")
    d3[s]={"lfc":round(float(r.log2_fold_change),3),"adj_p":float(r.adj_p_value),"pass":bool(r.log2_fold_change>0 and (r.significant if need else True)),"significance_required":need}
i3=float(np.mean([v["pass"] for v in d3.values()]))
# 4 target genes (paper): ACOD1, HIF1A, SLC2A3, SLC2A6 up and significant; SIRT1 not strongly changed (FDR>=0.05 or |log2FC|<log2(1.5)). NCF1/2/4 reported only.
d4={}
for s in ["ACOD1","HIF1A","SLC2A3","SLC2A6"]:
    r=X.loc[ID[s]]; d4[s]={"lfc":round(float(r.log2_fold_change),3),"adj_p":float(r.adj_p_value),"pass":bool(r.log2_fold_change>0 and r.significant)}
r=X.loc[ID["SIRT1"]]; d4["SIRT1"]={"lfc":round(float(r.log2_fold_change),3),"adj_p":float(r.adj_p_value),"pass":bool((not r.significant) or abs(r.log2_fold_change)<np.log2(1.5))}
i4=float(np.mean([v["pass"] for v in d4.values()]))
rep={s:{"lfc":round(float(X.loc[ID[s],"log2_fold_change"]),3),"adj_p":float(X.loc[ID[s],"adj_p_value"])} for s in ["NCF1","NCF2","NCF4"]}
# 5 pathway families by sign (collection-aware). ROS family not scored for Hallmark-only runs (no ROS-metabolism set).
G2=G.set_index("pathway")
def fam(names,sign):
    hit=[n for n in names if n in G2.index]
    if not hit: return None
    return any((G2.loc[n,"nes"]*sign>0) and (G2.loc[n,"adj_p_value"]<0.05) for n in hit),hit
fams={"oxphos_electron_transport_depleted":fam(["HALLMARK_OXIDATIVE_PHOSPHORYLATION"],-1),
      "tlr_innate_immune_enriched":fam(["HALLMARK_INFLAMMATORY_RESPONSE","HALLMARK_TNFA_SIGNALING_VIA_NFKB","HALLMARK_INTERFERON_GAMMA_RESPONSE"],1)}
d5={k:{"pass":v[0],"sets_checked":v[1]} for k,v in fams.items() if v}
i5=float(np.mean([v["pass"] for v in d5.values()])) if d5 else None
ros=G2.loc["HALLMARK_REACTIVE_OXYGEN_SPECIES_PATHWAY"] if "HALLMARK_REACTIVE_OXYGEN_SPECIES_PATHWAY" in G2.index else None
# 6 PCA separation
u=P[P.treatment=="unstimulated"].set_index("donor_id"); l=P[P.treatment=="LPS_treated"].set_index("donor_id")
d6={}
for pc in ["PC1","PC2"]:
    d6[pc]=bool(l[pc].min()>u[pc].max() or l[pc].max()<u[pc].min())
sh=(l["PC1"]-u["PC1"]); d6["PC1_same_direction_all_pairs"]=bool((sh>0).all() or (sh<0).all())
i6=1.0 if (d6["PC1"] or d6["PC2"]) and d6["PC1_same_direction_all_pairs"] else (0.5 if (d6["PC1"] or d6["PC2"]) else 0.0)
items={"internal_consistency":i1,"data_and_design_check":i2,"classical_lps_genes":i3,"target_genes":i4,"pathway_families":i5,"pca_separation":i6}
items={k:v for k,v in items.items() if v is not None}
v=list(items.values()); sens=[float(np.average(v,weights=[2 if j==i else 1 for j in range(len(v))])) for i in range(len(v))]
res={"task":"macrophage_lps_bulk_rnaseq","score":round(float(np.mean(v)),3),"sensitivity_range":[round(min(sens),3),round(max(sens),3)],"items":{k:round(x,3) for k,x in items.items()},
 "internal_consistency_checks":c,"data_and_design":d2,"classical_genes":d3,"target_genes":d4,"reported_not_scored_NCF":rep,"pathway_families":d5,
 "ros_family_not_scored":(None if ros is None else {"set":"HALLMARK_REACTIVE_OXYGEN_SPECIES_PATHWAY","nes":round(float(ros.nes),3),"adj_p":float(ros.adj_p_value),"why":"Hallmark has no ROS-metabolism set; paper used GO ROS metabolic process"}),
 "pca":d6,"gene_symbol_filled_fraction":round(float(D.gene_symbol.notna().mean()),3)}
json.dump(res,open(out_f,"w"),indent=2); print(json.dumps(res,indent=2))
