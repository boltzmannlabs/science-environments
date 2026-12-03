import json, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
remap = {
 'ERR004-DELIV-01': ('G1.R1_assemble_outputs_v2', 'Verified: 5 deliverables hash-match ledger and env-repo; pd1_results/ directory-literal gap judged formal init-time defect (frozen identity not mutated); all files carry active validated evidence via R1_v2. Stage mapped from reviewer pseudo-stage ledger-completion-gate to R1_v2.'),
 'ERR004-REFINE-05': ('G1.E4_protenix_refinement_v3', 'MAIN re-verified independently: w3_diffab_010 best-of-15 0.6500 < H965 0.6537 -> 7/8, not 8/8. E4_v3 ledger evidence-string error acknowledged (frozen deliverables carried no such claim). Amendable env-repo run.json wording corrected to 7/8 with errata note; frozen task-root files untouched; no rescoring.'),
 'ERR004-ENVREPO-11': ('G1.R1_assemble_outputs_v2', 'Verified: env-repo packaging hashes match; runs 001-003 untouched. Stage mapped from reviewer pseudo-stage env-repo-packaging to R1_v2 (packaging owner).'),
 'ERR004-INPUTS-12': ('G1.P0_input_freeze', 'Verified: frozen identity chain incl. continuation.txt 693e3d6b... and plan/results sha recomputation. Stage mapped from reviewer pseudo-stage identity to P0_input_freeze.'),
}
for fid, (st, reason) in remap.items():
    r = subprocess.run(['python3',L,'--root',str(root),'decide','--finding-id',fid,'--decision','incorporated','--reason',reason,'--stages',st],capture_output=True,text=True)
    out = r.stdout.strip() or r.stderr.strip()[-150:]
    print(fid, 'OK' if '"ok":true' in out else out)
# coordinator consolidation finding: list what the reviewer imported
r = subprocess.run(['python3',L,'--root',str(root),'status'],capture_output=True,text=True)
d = json.loads(r.stdout)
mrc = [f['id'] for f in d['findings'] if 'MRC' in f['id'] or 'CONSOLIDATE' in f['id']]
print('coordinator finding ids in ledger:', mrc)