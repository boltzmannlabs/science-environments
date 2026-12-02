from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal("""
echo '=== removed_invalid_marker lines ==='; grep -c 'removed_invalid_marker' """+OUT+"""/driver.log 2>/dev/null
echo '=== all summary lines ==='; grep -E 'summary:|rc=|removed_invalid' """+OUT+"""/driver.log | tail -30
echo '=== valid complex count from mapping_tables ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import json
m=json.load(open("""+ROOT+"""/prep/mapping_tables.json'))
print('n_complexes', len(m))
PY
""", timeout=30)
print(r["output"][:4000])
