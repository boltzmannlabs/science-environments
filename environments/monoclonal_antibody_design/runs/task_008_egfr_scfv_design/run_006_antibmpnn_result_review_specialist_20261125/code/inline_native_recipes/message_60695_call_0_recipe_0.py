from pathlib import Path
import hashlib, shutil
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
ARCH=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/.execution/history/pre_repair_bundle')
ARCH.mkdir(parents=True,exist_ok=True)
six=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','reference_comparison.csv','report.md']
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()
for f in six:
    p=OUT/f
    if p.exists(): shutil.copy2(p,ARCH/f)
for f in six: print(f,sha(ARCH/f)[:16])
