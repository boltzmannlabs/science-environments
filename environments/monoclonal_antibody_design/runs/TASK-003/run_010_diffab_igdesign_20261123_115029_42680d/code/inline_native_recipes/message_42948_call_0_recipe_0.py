import json, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
raw = root/'runs/out_h3l3_n32_raw'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
files = {str(p.relative_to(root)): sha(p) for p in sorted(raw.rglob('*')) if p.is_file()}
man = {'node':'G1.D1 DiffAb raw output manifest (declared output slot; raw directory relocated to runs/out_h3l3_n32_raw)',
       'raw_dir':'runs/out_h3l3_n32_raw','seed':20261123,'batch':8,'n_design_pdbs':sum(1 for k in files if k.endswith('.pdb') and '/MultipleCDRs/' in k and Path(k).stem.isdigit()),
       'files':files}
(root/'runs/out_h3l3_n32').write_text(json.dumps(man, indent=1)+'\n')
print('manifest entries:', len(files))
