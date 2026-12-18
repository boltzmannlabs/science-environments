"""Threshold/method-free comparison of a glucocorticoid run with the paper's Supplementary Dataset 1.
Usage: python3 -I compare_gluco_ref.py MONO.csv MACRO.csv PAPER_ALL_DATA.csv OUT.json
Items (0-1, equal weight): sign_agreement, lfc_correlation, top100_overlap, celltype_contrast.
Unscored, reported: counts, set overlap, coverage."""
import sys, json, numpy as np, pandas as pd
from scipy.stats import spearmanr
mono_f,macro_f,paper_f,out_f=sys.argv[1:5]
P=pd.read_csv(paper_f).set_index("feature_id")
runs={"mono":pd.read_csv(mono_f).set_index("gene_id"),"macro":pd.read_csv(macro_f).set_index("gene_id")}
pc={"mono":"Mo-DMSO_vs_TA_","macro":"Mf-DMSO_vs_TA_"}
N=100; res={"per_cell_type":{}}
sign,corr,top=[],[],[]
lf={}
for ct in ["mono","macro"]:
    A=runs[ct]; c=pc[ct]
    pl=P[c+"log2FoldChange"]; pp=P[c+"pvalue"]
    common=A.index.intersection(P.index[pl.notna()&pp.notna()])
    a=A.loc[common]; l=pl.loc[common]; p=pp.loc[common]
    psig=P.loc[common][(P.loc[common,c+"padj"]<0.05)&(P.loc[common,c+"log2FoldChange"].abs()>1)&(P.loc[common,c+"baseMean"]>20)].index
    s_ag=float((np.sign(a.loc[psig,"log2_fold_change"])==np.sign(l.loc[psig])).mean())
    r=float(spearmanr(a.log2_fold_change,l)[0])
    ta=set(a.p_value.nsmallest(N).index); tp=set(p.nsmallest(N).index); ov=len(ta&tp)/N
    asig=set(A.index[A.significant]); psg=set(psig)
    res["per_cell_type"][ct]={"genes_tested_by_both":len(common),"paper_significant_genes_tested_by_run":len(psig),"sign_agreement":round(s_ag,3),
      "lfc_spearman":round(r,3),"top100_overlap":round(ov,3),
      "unscored":{"run_sig":len(asig),"paper_sig_(padj<.05,|lfc|>1,baseMean>20)":len(psg),"jaccard_sig_sets":round(len(asig&psg)/max(len(asig|psg),1),3),
        "coverage_of_paper_tested":round(len(common)/int(P[c+"padj"].notna().sum()),3)}}
    sign.append(s_ag); corr.append(max(r,0)); top.append(ov); lf[ct]=(a.log2_fold_change,l)
# cell-type contrast: correlation of mono vs macro lfc, run vs paper
g=lf["mono"][0].index.intersection(lf["macro"][0].index); gp=lf["mono"][1].index.intersection(lf["macro"][1].index)
r_run=float(spearmanr(lf["mono"][0].loc[g],lf["macro"][0].loc[g])[0]); r_pap=float(spearmanr(lf["mono"][1].loc[gp],lf["macro"][1].loc[gp])[0])
ct_item=max(0.0,1-abs(r_run-r_pap))
res["celltype_contrast"]={"run_mono_vs_macro_spearman":round(r_run,3),"paper_mono_vs_macro_spearman":round(r_pap,3)}
items={"sign_agreement":np.mean(sign),"lfc_correlation":np.mean(corr),"top100_overlap":np.mean(top),"celltype_contrast":ct_item}
v=list(items.values()); sens=[]
for i in range(4):
    w=np.ones(4); w[i]=2; sens.append(float(np.average(v,weights=w)))
res["items"]={k:round(float(x),3) for k,x in items.items()}; res["score"]=round(float(np.mean(v)),3); res["sensitivity_range"]=[round(min(sens),3),round(max(sens),3)]
res["note"]="Paper = DESeq2 on same MMSEQ values; reference is noisy, not truth. Contrast orientation checked: paper positive = TA higher (FKBP5 +4.2). No pass/fail."
json.dump(res,open(out_f,"w"),indent=2); print(json.dumps(res,indent=2))
