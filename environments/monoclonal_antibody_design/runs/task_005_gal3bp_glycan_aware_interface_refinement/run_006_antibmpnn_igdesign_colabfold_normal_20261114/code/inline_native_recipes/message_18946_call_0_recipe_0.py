import glob, json
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w3_candidate_eval"
for C in ("G3BPD-14","G3BPD-04","G3BPD-17"):
    scores={}
    for f in glob.glob(f"{B}/outputs_{C}/extracted/**/*scores_rank_0*.json", recursive=True):
        d=json.load(open(f))
        rk=f.split("scores_rank_")[1][:3]
        scores[rk]=(d.get("iptm"), d.get("ptm"))
    print(C, {k:(round(v[0],3),round(v[1],3)) for k,v in sorted(scores.items())})