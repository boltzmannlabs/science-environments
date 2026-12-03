from sci_tools import write_file
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
script = '''import json,hashlib
from pathlib import Path
root=Path("__ROOT__")
def sha(rel): return hashlib.sha256((root/rel).read_bytes()).hexdigest()
def A(rel,role): return {"path":rel,"sha256":sha(rel),"role":role}
plan=json.loads((root/".execution/plan_full.json").read_text())
endpoints={e["id"]:e for e in plan["endpoints"]}
# candidate stage
ev1={"outcome":"success","summary":"37 candidates extracted (20 PPIFlow, 16 AntiBMPNN, 1 parent); all framework edits confined to CDR spans; 95/95 framework preserved; CDR3 5-13 in PPIFlow; backbone-only CDR assessment models declared for sequence-only redesign.",
     "artifacts":[A("run_001_ppiflow_antibmpnn_boltz2/evaluation/candidates/candidate_table.json","candidate_table")]}
# aggregation stage
ep1=endpoints["EP1_aggregation_propensity"]
ev2={"outcome":"success","summary":"Aggrescan3D SAP computed for 37/37 candidates plus parent; exposure-filtered KD computed for all; native CSVs retained; parent SAP -0.5044 on A3D scale.",
     "artifacts":[A("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/aggregation_results.csv","aggregation_results")],
     "endpoints":[{"id":"EP1_aggregation_propensity","status":"computed","value":-0.5044,
                   "definition":ep1["definition"],"control_id":"parent_3eakA",
                   "evidence_path":"run_001_ppiflow_antibmpnn_boltz2/evaluation/native/aggregation_results.csv",
                   "units":"Aggrescan3D folded-state SAP (unitless native scale)"}]}
# humanness
ep2=endpoints["EP2_humanness"]
ev3={"outcome":"success","summary":"BioPhi OASis Identity computed for all 37 candidates with the full OASis DB (552,687,366 rows, 231 subjects, MD5 verified); parent identity 0.6134; full XLSX retained.",
     "artifacts":[A("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/humanness_results.csv","humanness_results")],
     "endpoints":[{"id":"EP2_humanness","status":"computed","value":0.6134453781512605,
                   "definition":ep2["definition"],"control_id":"parent_3eakA",
                   "evidence_path":"run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/humanness_results.csv",
                   "units":"fraction 0-1"}]}
# interface + specificity
ep3=endpoints["EP3_interface_interaction_energy"]; ep4=endpoints["EP4_cross_target_specificity"]
ev4={"outcome":"success","summary":"PRODIGY scored 108 complexes (54 on-target, 54 decoy); 100 valid affinities, 8 no-contact decoys retained as undefined; parent -17.1 kcal/mol (HA), -15.9 kcal/mol (RSV).",
     "artifacts":[A("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/prodigy_results.csv","prodigy_results")],
     "endpoints":[
       {"id":"EP3_interface_interaction_energy","status":"computed","value":-17.1,
        "definition":ep3["definition"],"control_id":"parent_3eakA",
        "evidence_path":"run_001_ppiflow_antibmpnn_boltz2/evaluation/native/prodigy_results.csv","units":"kcal/mol"},
       {"id":"EP4_cross_target_specificity","status":"computed","value":1.4,
        "definition":ep4["definition"],"control_id":"parent_3eakA",
        "evidence_path":"run_001_ppiflow_antibmpnn_boltz2/evaluation/native/prodigy_results.csv","units":"kcal/mol (D)"}]}
# bundle
arts=[A("run_001_ppiflow_antibmpnn_boltz2/bundle/"+f,"bundle_"+f.replace(".","_")) for f in ["designed_sequences.fasta","property_predictions.csv","specificity_predictions.csv","metrics.json","shortlist.csv","report.md"]]
ev5={"outcome":"success","summary":"Bundle assembled with 5 required deliverables + report; 52 per-campaign property/specificity rows; 10 shortlist rows (5 per campaign) under predeclared rank-based rule; all native artifacts linked.",
     "artifacts":arts}
for i,ev in enumerate([ev1,ev2,ev3,ev4,ev5],1):
    out=root/".execution"/f"evidence_s{i}.json"
    out.write_text(json.dumps(ev,indent=2))
    print(out)
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/mkev_t6.py",script)
