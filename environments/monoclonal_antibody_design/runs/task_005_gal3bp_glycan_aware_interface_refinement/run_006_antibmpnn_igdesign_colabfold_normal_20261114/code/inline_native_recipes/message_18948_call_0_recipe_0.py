import glob, json
import numpy as np
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w3_candidate_eval"
def parse(p):
    res={}
    for l in open(p):
        if l.startswith("ATOM") and l[12:16].strip()=="CA":
            res[(l[21], int(l[22:26]))]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return res
def pairs(res, cut=6.0):
    ab=[k for k in res if k[0] in "AB"]; ag=[k for k in res if k[0]=="C"]
    return {(k1,k2) for k1 in ab for k2 in ag if np.linalg.norm(res[k1]-res[k2])<cut}
out={}
for C in ("G3BPD-14","G3BPD-04"):
    per={}
    for p in glob.glob(f"{B}/outputs_{C}/extracted/**/*unrelaxed_rank_0*.pdb", recursive=True):
        rk=p.split("rank_")[1][:3]
        per[rk]=pairs(parse(p))
    epi={rk:{b for a,b in pr} for rk,pr in per.items()}
    para={rk:{a for a,b in pr} for rk,pr in per.items()}
    top2=sorted(per)[:2]
    if len(top2)==2:
        r1,r2=top2
        epi_j=len(epi[r1]&epi[r2])/max(len(epi[r1]|epi[r2]),1)
        par_j=len(para[r1]&para[r2])/max(len(para[r1]|para[r2]),1)
        pair_j=len(per[r1]&per[r2])/max(len(per[r1]|per[r2]),1)
        print(f"{C}: rank1 {len(per[r1])} pairs / rank2 {len(per[r2])} pairs | Jaccard pairs={pair_j:.2f} epitope={epi_j:.2f} paratope={par_j:.2f}")
        out[C]={"rank1_pairs":len(per[r1]),"rank2_pairs":len(per[r2]),
                "jaccard_pairs":round(pair_j,2),"jaccard_epitope":round(epi_j,2),"jaccard_paratope":round(par_j,2),
                "rank1_epitope_C":sorted({c for _,c in per[r1]}),
                "rank2_epitope_C":sorted({c for _,c in per[r2]})}
json.dump(out, open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/candidate_model_agreement.json","w"), indent=2)
print("wrote candidate_model_agreement.json")