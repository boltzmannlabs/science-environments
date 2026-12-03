from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== which SAP failed ===";
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('{run}/evaluation/native/aggregation_results.csv')))
print([r['candidate_id'] for r in rows if r['sap_total'] in ('','None')])
PY
echo "=== A3D error for antibmpnn_00 ===";
cat {run}/evaluation/native/aggrescan3d/workdir/antibmpnn_00/Aggrescan.error 2>/dev/null | tail -20;
echo "=== A3D output files antibmpnn_00 ===";
ls -la {run}/evaluation/native/aggrescan3d/workdir/antibmpnn_00/;
echo "=== canonical antibmpnn_00 head ===";
head -4 {run}/evaluation/structures/canonical/antibmpnn_00_canonical.pdb;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:4000])
