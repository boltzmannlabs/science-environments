from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== removed_invalid_marker lines ==='; grep -c 'removed_invalid_marker' {OUT}/driver.log 2>/dev/null
echo '=== all summary lines ==='; grep -E 'summary:|rc=|removed_invalid' {OUT}/driver.log | tail -30
echo '=== valid complex count from mapping_tables ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import json
m=json.load(open('{ROOT}/prep/mapping_tables.json'))
print('n_complexes', len(m))
print('sample keys', list(m.keys())[:5])
PY
echo '=== MMSeqs2 server reachability ==='
timeout 15 curl -s -o /dev/null -w '%{{http_code}}\\n' https://search2.msa.belt.{} 2>&1 | head -2 || true
timeout 15 curl -s -o /dev/null -w '%{{http_code}}\\n' 'https://a3m.msa.com/' 2>&1 | head -2 || true
""", timeout=60)
print(r["output"][:4000])
