from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== W2 predictions_manifest score provenance ==='
/home/boltzmann10/anaconda3/bin/python -c "
import json;d=json.load(open('{ROOT}/runs_w2/eval_v2/predictions_manifest.json'));print('type',type(d).__name__);print(str(d)[:1200])"
echo '=== original shortlist order first 10 (W1) ==='
head -11 {ROOT}/chimera_cdr_results/shortlist.csv | cut -d, -f1-4
""", timeout=30)
print(r["output"][:3000])
