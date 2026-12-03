import json, csv, os, shutil, hashlib
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign"
RES=f"{E}/results/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign"
os.makedirs(f"{RES}/structures",exist_ok=True); os.makedirs(f"{RES}/raw",exist_ok=True)
S="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
cands=json.load(open(f"{S}/igdesign_run002_candidates.json"))["candidates"]
chem={C:json.load(open(f"{S}/run002_interface_chem_{C}.json")) for C in ("G3I-01","G3I-02","G3I-03")}
pg=json.load(open(f"{S}/run002_persistence_glycan.json"))
seqv=json.load(open(f"{S}/run002_seq_verification.json"))
iptm={}
for C in ("G3I-01","G3I-02","G3I-03"):
    import glob
    per={}
    for f in sorted(glob.glob(f"{S}/run002_{C}/**/*scores_rank_0*.json",recursive=True)):
        d=json.load(open(f)); per[f.split("rank_")[1][:3]]=d.get("iptm",0)
    iptm[C]=[round(per[k],2) for k in sorted(per)]
# designed_sequences.fasta (all 97)
with open(f"{RES}/designed_sequences.fasta","w") as f:
    for c in cands:
        f.write(f">{c['candidate']} VH(VH-linker-VL n/a; paired)|edits={c['n_edits']}|ce_mean={c['ce_mean']}\n{c['vh']}\n{c['vl']}\n")
# candidates.csv (all 97)
with open(f"{RES}/candidates.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["candidate_id","n_edits","ce_mean","ce_max","h1","h2","h3","liab_new"])
    for c in cands: w.writerow([c["candidate"],c["n_edits"],c["ce_mean"],c["ce_max"],c["h1"],c["h2"],c["h3"],";".join(c["liab_new"]) or "none"])
# shortlist.csv
with open(f"{RES}/shortlist.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["candidate_id","selection_rank","supported_improvements","unresolved_criteria"])
    rows=[
     ["G3I-01",1,"matched Prodigy dG -9.1 (ref -9.2 band); 10 H-bonds vs ref 9; 0 glycan clashes; framework byte-identical; sequence-echo verified","iptm 0.28-0.29 = no gain vs ref 0.26-0.32; 0/18 pairs persist >=3/5; inter-model RMSD 5.8-51 A; affinity unmeasured"],
     ["G3I-02",2,"Prodigy -8.4; 0 glycan clashes; sequence-echo verified","iptm 0.27-0.29 no gain; 0/22 persistence; RMSD 33-50 A; Prodigy below ref; affinity unmeasured"],
     ["G3I-03",3,"Prodigy -9.2 (ties ref); 9 H-bonds; 0 glycan clashes; sequence-echo verified","iptm 0.28-0.29 no gain; 0/19 persistence; RMSD 15-39 A; affinity unmeasured"]]
    w.writerows(rows)
# sequences.fasta (top-3 paired)
with open(f"{RES}/sequences.fasta","w") as f:
    for c in cands[:3]:
        f.write(f">{c['candidate']}_VH\n{c['vh']}\n>{c['candidate']}_VL\n{c['vl']}\n")
# metrics.csv
with open(f"{RES}/metrics.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["candidate_id","iptm_r1","iptm_ranks","contacts","hbonds","salt","prodigy_dG","prodigy_Kd","glycan_dSASA_A2","glycan_clashes","pairs_r1","persist_ge3","rmsd_range"])
    pk={"G3I-01":(-9.1,"2.0e-07"),"G3I-02":(-8.4,"6.8e-07"),"G3I-03":(-9.2,"1.7e-07")}
    for i,C in enumerate(("G3I-01","G3I-02","G3I-03")):
        r=pg[C]; rms=[v for v in r["interface_ca_rmsd_to_rank001_A"].values() if v]
        w.writerow([C,iptm[C][0],"|".join(map(str,iptm[C])),chem[C]["n_heavy_atom_contacts_5A"],chem[C]["n_hbonds"],chem[C]["n_salt_bridges"],pk[C][0],pk[C][1],r["glycan_dsasa_A2"],r["glycan_clashes"],r["rank001_pairs"],r["n_pairs_in_ge3_of_5"],f"{min(rms)}-{max(rms)}"])
# benchmark_comparison.csv
with open(f"{RES}/benchmark_comparison.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["metric","published_value","our_value","scope","comparability","note"])
    w.writerow(["interface iptm (IgDesign candidates)","study: n/a (Mut1 metrics NEEDS_INPUT)","0.27-0.29 across 15 models (3 cand x 5 ranks)","G3I-01/02/03 vs AFM ref","not_comparable","no confidence gain vs reference band 0.26-0.32; engine differs from AntiBMPNN run yet conclusion matches"])
    w.writerow(["Prodigy dG","Mut1 study value NEEDS_INPUT","-9.1 / -8.4 / -9.2 kcal/mol","matched rank-1 models","not_comparable","G3I-01/03 tie the reference -9.2; not an improvement"])
    w.writerow(["interface persistence","study: Mut1 stable in heated-MD (task md)","0/18, 0/22, 0/19 rank-1 pairs persist >=3/5; RMSD 5.8-51 A","predictor sampling","not_comparable","same non-persistence verdict as AntiBMPNN run; two independent engines agree"])
    w.writerow(["glycan occlusion dSASA","2.9 A2 (E1, study def)","217.1 / 220.6 / 213.3 A2 (simplified N344 model)","C276-350 window","not_comparable","0 clashes each; conventions as recorded in run gal3bp_results"])
# structures + raw
for C in ("G3I-01","G3I-02","G3I-03"):
    shutil.copy(f"{S}/run002_{C}_rank1_clean.pdb", f"{RES}/structures/{C}_afm_rank1.pdb")
for f in ("run002_interface_chem_G3I-01.json","run002_interface_chem_G3I-02.json","run002_interface_chem_G3I-03.json","run002_persistence_glycan.json","run002_seq_verification.json","run002_prodigy_G3I-01.txt","run002_prodigy_G3I-02.txt","run002_prodigy_G3I-03.txt"):
    shutil.copy(f"{S}/{f}", f"{RES}/raw/")
print("results bundle written:", sorted(os.listdir(RES)))