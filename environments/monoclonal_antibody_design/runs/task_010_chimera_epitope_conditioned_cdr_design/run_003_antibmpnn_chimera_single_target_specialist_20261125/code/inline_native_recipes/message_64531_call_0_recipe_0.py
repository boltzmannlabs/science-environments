from sci_tools import terminal
import json, csv
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
rows=list(csv.DictReader(open(f"{NR}/runs/evaluation/per_candidate.csv")))
print("n:",len(rows),"distinct H3:",len(set(r["designed_h3"] for r in rows)))
print("native:",rows[0]["native_h3"])
print("AAR range:",min(float(r["aar"]) for r in rows),max(float(r["aar"]) for r in rows))
print("CAAR range:",min(float(r["caar"]) for r in rows),max(float(r["caar"]) for r in rows))
print("F1 values:",set(r["epitope_f1"] for r in rows))
print("RMSD values:",set(r["rmsd"][:8] for r in rows))
