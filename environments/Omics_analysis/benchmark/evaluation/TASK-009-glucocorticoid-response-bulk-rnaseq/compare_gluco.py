"""Glucocorticoid (GSE109439) scorer. Usage:
python3 -I compare_gluco.py MONO.csv MACRO.csv COMPARISON.csv METADATA.csv SUMMARY.json OUT.json
Three items, each 0-1, equal weight. No pass/fail. Sensitivity range = each item doubled in turn."""
import sys, json, hashlib
import numpy as np, pandas as pd
mono_f, macro_f, comp_f, meta_f, summ_f, out_f = sys.argv[1:7]
mono=pd.read_csv(mono_f); macro=pd.read_csv(macro_f); comp=pd.read_csv(comp_f); meta=pd.read_csv(meta_f); S=json.load(open(summ_f))
DE_COLS=["gene_id","gene_symbol","log2_fold_change","p_value","adj_p_value","direction","significant"]
CMP_COLS=["gene_id","gene_symbol","log2_fold_change_monocytes","log2_fold_change_macrophages","adj_p_value_monocytes","adj_p_value_macrophages","response_category"]
META_COLS=["sample_id","donor_id","cell_type","treatment","included_in_analysis","exclusion_reason"]
chk={}
def add(k,v): chk[k]=bool(v)
add("mono_columns",set(DE_COLS)<=set(mono.columns)); add("macro_columns",set(DE_COLS)<=set(macro.columns))
add("comparison_columns",set(CMP_COLS)<=set(comp.columns)); add("metadata_columns",set(META_COLS)<=set(meta.columns))
add("no_duplicate_gene_ids",mono.gene_id.is_unique and macro.gene_id.is_unique and comp.gene_id.is_unique)
for n,d in [("mono",mono),("macro",macro)]:
    sg=np.sign(d.log2_fold_change)
    add(f"{n}_direction_matches_sign",((d.direction=="up")==(sg>0)).all() and d.direction.isin(["up","down"]).all())
    add(f"{n}_adjp_ge_rawp",(d.adj_p_value>=d.p_value-1e-12).all())
    add(f"{n}_sig_flag_matches_stated_thresholds",(d.significant==((d.adj_p_value<0.05)&(d.log2_fold_change.abs()>=1))).all())
sm=mono[mono.significant]; sk=macro[macro.significant]
add("summary_mono_counts",S.get("significant_genes_monocytes")==len(sm) and S.get("upregulated_genes_monocytes")==(sm.direction=="up").sum() and S.get("downregulated_genes_monocytes")==(sm.direction=="down").sum())
add("summary_macro_counts",S.get("significant_genes_macrophages")==len(sk) and S.get("upregulated_genes_macrophages")==(sk.direction=="up").sum() and S.get("downregulated_genes_macrophages")==(sk.direction=="down").sum())
add("summary_genes_tested",S.get("genes_tested",{}).get("monocytes")==len(mono) and S.get("genes_tested",{}).get("macrophages")==len(macro))
cc=comp.response_category.value_counts()
add("summary_category_counts",S.get("shared_significant_genes")==cc.get("shared",0) and S.get("monocyte_only_significant_genes")==cc.get("monocyte_only",0) and S.get("macrophage_only_significant_genes")==cc.get("macrophage_only",0))
add("comparison_rows_equal_union",set(comp.gene_id)==set(mono.gene_id)|set(macro.gene_id))
c=comp.set_index("gene_id"); m=mono.set_index("gene_id"); k=macro.set_index("gene_id")
ok=np.allclose(c.loc[m.index,"log2_fold_change_monocytes"],m.log2_fold_change,equal_nan=False) and np.allclose(c.loc[k.index,"log2_fold_change_macrophages"],k.log2_fold_change)
add("comparison_lfc_matches_de_tables",ok)
sigm=set(sm.gene_id); sigk=set(sk.gene_id)
exp=lambda g:"shared" if g in sigm and g in sigk else "monocyte_only" if g in sigm else "macrophage_only" if g in sigk else "neither"
add("comparison_categories_correct",all(exp(g)==v for g,v in c.response_category.items()))
add("metadata_16_samples_4_donors",len(meta)==16 and meta.donor_id.nunique()==4)
add("metadata_balanced_design",meta.groupby(["donor_id","cell_type","treatment"]).size().eq(1).all() and len(meta.groupby(["donor_id","cell_type","treatment"]))==16)
add("donors_in_summary_match_metadata",set(S.get("donors_used",[]))==set(meta[meta.included_in_analysis==True].donor_id))
add("report_keys_present",all(x in S for x in ["model","software_used","limitations","significance_criteria"]))
item1=float(np.mean(list(chk.values())))
# item 2: canonical GC-induced genes, by Ensembl ID
CAN={"FKBP5":"ENSG00000096060","DUSP1":"ENSG00000120129","TSC22D3":"ENSG00000157514","PER1":"ENSG00000179094"}
can={}
for s,g in CAN.items():
    for n,d in [("monocyte",m),("macrophage",k)]:
        if g in d.index:
            r=d.loc[g]; can[f"{s}_{n}"]={"lfc":round(float(r.log2_fold_change),3),"adj_p":float(r.adj_p_value),"up_and_significant":bool(r.log2_fold_change>0 and r.significant)}
        else: can[f"{s}_{n}"]={"tested":False,"up_and_significant":False}
item2=float(np.mean([v["up_and_significant"] for v in can.values()]))
# item 3: broad patterns expected from the biology of GC treatment
pat={"monocyte_sig_gt_macrophage_sig":len(sm)>len(sk),
 "monocyte_up_gt_down":(sm.direction=="up").sum()>(sm.direction=="down").sum(),
 "macrophage_up_gt_down":(sk.direction=="up").sum()>(sk.direction=="down").sum(),
 "both_directions_in_monocytes":(sm.direction=="up").any() and (sm.direction=="down").any(),
 "both_directions_in_macrophages":(sk.direction=="up").any() and (sk.direction=="down").any(),
 "shared_nonempty":cc.get("shared",0)>0,
 "shared_same_direction":bool(((m.loc[list(sigm&sigk),"log2_fold_change"]>0)==(k.loc[list(sigm&sigk),"log2_fold_change"]>0)).all()) if sigm&sigk else False,
 "majority_of_macrophage_sig_also_in_monocytes":len(sigm&sigk)/max(len(sigk),1)>0.5}
item3=float(np.mean(list(pat.values())))
items={"internal_consistency":item1,"canonical_gc_genes":item2,"broad_patterns":item3}
v=list(items.values()); score=float(np.mean(v)); sens=[]
for i in range(3):
    w=np.ones(3); w[i]=2; sens.append(float(np.average(v,weights=w)))
res={"task":"glucocorticoid_response_bulk_rnaseq","items":{k:round(x,3) for k,x in items.items()},"score":round(score,3),
 "sensitivity_range":[round(min(sens),3),round(max(sens),3)],"consistency_checks":chk,"canonical_genes":can,"broad_patterns":{k:bool(x) for k,x in pat.items()},
 "gene_symbol_filled_fraction":{"monocyte":round(float(mono.gene_symbol.notna().mean()),3),"macrophage":round(float(macro.gene_symbol.notna().mean()),3)},
 "note":"Not scored: gene_symbol filling, paper's Supplementary Dataset 1 overlap, report quality (reviewed separately). No pass/fail."}
json.dump(res,open(out_f,"w"),indent=2); print(json.dumps(res,indent=2))
