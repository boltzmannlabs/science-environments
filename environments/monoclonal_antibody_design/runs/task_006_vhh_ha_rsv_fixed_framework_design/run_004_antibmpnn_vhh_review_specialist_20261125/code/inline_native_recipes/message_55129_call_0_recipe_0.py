from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
script = '''import csv, json, hashlib, statistics
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL=RUN/"evaluation"
tabs=json.loads((EVAL/"candidates/candidate_table.json").read_text())
cands={c["candidate_id"]:c for c in tabs["candidates"]}
print("cands[antibmpnn_11].branch =",cands["antibmpnn_11"]["branch"])
hum={r["candidate_id"]:r for r in csv.DictReader(open(EVAL/"native/humanness/humanness_results.csv"))}
print("hum keys sample",list(hum)[:3])
agg={r["candidate_id"]:r for r in csv.DictReader(open(EVAL/"native/aggregation_results.csv"))}
print("agg[antibmpnn_11].sap",agg["antibmpnn_11"]["sap_total"])
'''
write_file("/home/boltzmann10/.sci/cache/scratch/dbg_t6.py", script)
