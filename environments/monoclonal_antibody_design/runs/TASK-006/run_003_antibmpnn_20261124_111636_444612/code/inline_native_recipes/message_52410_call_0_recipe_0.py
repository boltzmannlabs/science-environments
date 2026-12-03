import csv, json
from pathlib import Path
RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
parent = json.load(open(RUN/"shared/prep/position_map.json"))["parent_sequence_127"]
CDR = set(range(26,36)) | set(range(55,61)) | set(range(102,118))
fw_idx = [i for i in range(127) if i+1 not in CDR]
rows = list(csv.DictReader(open(RUN/"wfB/antibmpnn_platform/extracted/antibmpnn_results.csv")))
print(f"{'seq':>3} {'len':>4} {'fw_match':>9} {'cdr_edits':>10} unique")
seqs = []
for i, r in enumerate(rows):
    s = r["heavy_chain"]
    fw_ok = all(s[j] == parent[j] for j in fw_idx)
    edits = sum(1 for k in range(127) if (k+1 in CDR) and s[k] != parent[k])
    seqs.append(s)
    print(f"{i:>3} {len(s):>4} {str(fw_ok):>9} {edits:>10} {'-'}")
print("unique sequences:", len(set(seqs)), "/", len(seqs))
