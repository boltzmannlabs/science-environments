from sci_tools import terminal, read_file
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== marker state ==='
echo -n '.done remaining: '; ls -1 {OUT}/*.done 2>/dev/null | wc -l
echo -n '.invalid_done: '; ls -1 {OUT}/*.invalid_done 2>/dev/null | wc -l
echo -n 'valid pilots: '; ls -1 {OUT}/boltz2_validated/*.valid 2>/dev/null | wc -l
echo -n 'cif: '; find {OUT}/boltz2_validated -name '*.cif' | wc -l
echo -n 'confidence json: '; find {OUT}/boltz2_validated -name 'confidence_*.json' | wc -l
echo '=== reconciliation tail ==='; tail -4 {OUT}/reconciliation.log
""", timeout=30)
print(r["output"][:1500])
# Verify bundle hashes unchanged
manifest=json.load(open(f"{ROOT}/work/result_review_manifest.json"))
changed=[]
for a in manifest["artifacts"]:
    h=hashlib.sha256(open(a["path"],'rb').read()).hexdigest()
    if h!=a["sha256"]: changed.append(a["path"])
print("bundle hash drift:", changed if changed else "NONE")
