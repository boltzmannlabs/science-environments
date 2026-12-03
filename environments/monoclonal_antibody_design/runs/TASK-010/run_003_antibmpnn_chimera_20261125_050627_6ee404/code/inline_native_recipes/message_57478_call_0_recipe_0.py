from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
echo '=== jobs table (pending/unknown?) ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
rows=list(db.execute('select id,stage,state from jobs'))
print('jobs:', [dict(r) for r in rows] if rows else 'NONE')
print('unresolved stage states:', [dict(r) for r in db.execute(\"select id,state from stages where state in ('launching','running','waiting_remote','validating')\")] or 'NONE')
PY
echo '=== live science procs ==='
ps aux | grep -cE '[b]oltz predict|[W]2_S2_boltz2'
echo '=== GPU ==='; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
echo '=== GPU lock holders ==='; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -3 || true
echo '=== Boltz marker state ==='
OUT={ROOT}/runs_w2/boltz2_predictions
echo -n '.done='; ls -1 $OUT/*.done 2>/dev/null | wc -l
echo -n '.invalid_done='; ls -1 $OUT/*.invalid_done 2>/dev/null | wc -l
echo -n 'valid='; ls -1 $OUT/boltz2_validated/*.valid 2>/dev/null | wc -l
echo -n 'cif='; find $OUT/boltz2_validated -name '*.cif' | wc -l
""", timeout=30)
print(r["output"][:2500])
# Verify bundle + review hashes against recorded manifest
man=json.load(open(f"{ROOT}/work/result_review_manifest.json"))
drift=[a["path"].split("/")[-1] for a in man["artifacts"]
       if hashlib.sha256(open(a["path"],'rb').read()).hexdigest()!=a["sha256"]]
rev=hashlib.sha256(open(f"{ROOT}/work/result_review/evidence_reviewer_record.json",'rb').read()).hexdigest()
print("bundle drift:", drift or "NONE")
print("review leaf sha:", rev[:12], "(expected 5835a0d03b7ec)")
