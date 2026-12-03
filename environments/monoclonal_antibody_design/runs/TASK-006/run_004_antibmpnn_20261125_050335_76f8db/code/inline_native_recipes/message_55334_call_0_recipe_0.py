from sci_tools import terminal, write_file
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
# write manifest of current validated results for reviewer
script = '''import json,hashlib
from pathlib import Path
root=Path("__ROOT__")
plan_sha=json.loads((root/".execution/plan_full.json").read_text())
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
import subprocess
st=json.loads(subprocess.run([PY,LDG,"--root",str(root),"check-complete"],capture_output=True,text=True).stdout)
bundle=root/"run_001_ppiflow_antibmpnn_boltz2/bundle"
files={}
for p in sorted(bundle.iterdir()):
    if p.is_file(): files[str(p.relative_to(root))]=hashlib.sha256(p.read_bytes()).hexdigest()
manifest={"task":"task_006_vhh_ha_rsv_fixed_framework_design","run_id":"run_001_ppiflow_antibmpnn_boltz2",
 "plan_sha256":st["plan_sha256"],"results_sha256":st["results_sha256"],
 "bundle_files":files,
 "review_scope":"Verify bundle files against native raw outputs; check units/scales, per-campaign scope, framework validity, no-contact handling, predeclared selection rule, and report limitations. Do not repeat scientific computation."
}
out=root/"run_001_ppiflow_antibmpnn_boltz2/evaluation/review_manifest.json"
out.write_text(json.dumps(manifest,indent=2))
print(json.dumps({"manifest":str(out),"files":len(files),"plan_sha256":manifest["plan_sha256"],"results_sha256":manifest["results_sha256"]},indent=2))
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/mkmanifest_t6.py",script)
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/mkmanifest_t6.py",timeout=60)
print(out["output"][:1500])
