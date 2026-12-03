from sci_tools import terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
run=root+"/run_001_ppiflow_antibmpnn_boltz2"
cmd=f"""
echo "=== required bundle files ===";
ls -la {run}/bundle/;
echo "=== row counts ===";
for f in designed_sequences.fasta property_predictions.csv specificity_predictions.csv shortlist.csv; do echo -n "$f: "; wc -l < {run}/bundle/$f; done;
echo "=== metrics.json top keys ===";
python3 -c "import json;m=json.load(open('{run}/bundle/metrics.json'));print(list(m.keys()));print('validity',m['validity'])";
echo "=== OASis screen/log presence ===";
ls {run}/logs/ | head -20;
echo "=== monitor check (ledger complete?) ===";
python3 -c "import subprocess,json;o=subprocess.run(['/home/boltzmann10/anaconda3/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','{root}','check-complete'],capture_output=True,text=True);print(json.loads(o.stdout)['complete'])";
"""
out=terminal(cmd,timeout=120)
print(out["output"][:6000])
