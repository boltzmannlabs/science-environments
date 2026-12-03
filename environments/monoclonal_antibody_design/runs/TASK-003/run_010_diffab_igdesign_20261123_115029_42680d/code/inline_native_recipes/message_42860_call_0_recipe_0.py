import json, hashlib, difflib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
P = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design')
pairs = {
 'runs/EVAL/ev_prep.py': P/'runs/EVAL/ev_prep.py',
 'runs/EVAL/ev_gateseq.py': P/'runs/EVAL/ev_gateseq.py',
 'runs/EVAL/anarci/anarci_calls.py': P/'runs/EVAL/anarci/anarci_calls.py',
 'runs/EVAL/ev_protenix_prep.py': P/'runs/EVAL/ev_protenix_prep.py',
 'runs/EVAL/ev_iface.py': P/'runs/EVAL/ev_iface.py',
 'runs/EVAL/ev_scores.py': P/'runs/EVAL/ev_scores.py',
 'runs/EVAL/ev_seqmetrics.py': P/'runs/EVAL/ev_seqmetrics.py',
 'runs/EVAL/ev_select_frozen_copy.py': P/'runs/EVAL/ev_select.py',
 'runs/EVAL/bz_prep.py': P/'runs/EVAL/bz_prep.py',
 'runs/EVAL/boltz2/bz_collect.py': P/'runs/EVAL/boltz2/bz_collect.py',
 'runs/W2/w2_collect_run004.py': P/'runs/W2_igdesign/w2_collect.py',
 'runs/W2/w2_design_driver_run004.py': P/'runs/W2_igdesign/w2_design_driver.py',
 'runs/W3/w3_collect_run004.py': P/'runs/W3_diffab/w3_collect.py',
 'runs/W3/inputs/w3_h3l3_codesign.yml': P/'runs/W3_diffab/inputs/w3_h3l3_codesign.yml',
}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rec = {}
for new, old in pairs.items():
    a = Path(old).read_text(); b = (root/new).read_text()
    d = list(difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm='', fromfile=str(old), tofile=new))
    changed = [l for l in d if l.startswith(('+','-')) and not l.startswith(('+++','---'))]
    rec[new] = {'frozen_source': str(old), 'frozen_sha256': sha(old), 'run004_copy_sha256': sha(root/new),
                'n_changed_lines': len(changed), 'diff': d}
(root/'runs/recipe_rebase_diffs.json').write_text(json.dumps(rec, indent=1)+'\n')
for k, v in rec.items(): print(f"{k:45s} changed_lines={v['n_changed_lines']}")
print('written', sha(root/'runs/recipe_rebase_diffs.json')[:16])