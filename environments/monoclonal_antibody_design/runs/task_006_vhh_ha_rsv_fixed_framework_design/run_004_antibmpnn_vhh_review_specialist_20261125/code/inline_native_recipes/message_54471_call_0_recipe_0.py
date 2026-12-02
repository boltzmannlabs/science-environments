from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
raw = f"{run}/evaluation/native/prodigy"
cmd = f"""
echo "=== a parse_failed sample ===";
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('{run}/evaluation/native/prodigy_results.csv')))
bad=[r for r in rows if r['status']=='parse_failed']
print('count',len(bad))
for r in bad[:8]: print(r['candidate_id'],r['campaign'],r['role'],r['native_stdout'],r['native_stderr'])
PY
echo "=== sample stdout full ===";
f=$(python3 -c "import csv;rows=list(csv.DictReader(open('{run}/evaluation/native/prodigy_results.csv')));print([r['native_stdout'] for r in rows if r['status']=='parse_failed'][0])");
cat "$f";
echo "=== sample stderr full ===";
f2=$(python3 -c "import csv;rows=list(csv.DictReader(open('{run}/evaluation/native/prodigy_results.csv')));print([r['native_stderr'] for r in rows if r['status']=='parse_failed'][0])");
cat "$f2";
"""
out = terminal(cmd, timeout=60)
print(out["output"][:6000])
