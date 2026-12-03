# summarize chain content: lengths + first/last residue + sequence head
import os
for f in ["boltz_pdb/1_model_0.pdb","boltz_pdb/2_model_0.pdb"]:
    p=f"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w1_ref_complex/outputs/extracted/{f}"
    chains={}
    for line in open(p):
        if line.startswith("ATOM"):
            ch=line[21]; rs=line[22:27]
            chains.setdefault(ch,{})[rs]=line[17:20]
    print(f, {c:(len(r), list(r.values())[0], list(r.values())[-1]) for c,r in chains.items()})
