from pathlib import Path
import json, csv, hashlib, shutil
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
ARCH=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/.execution/history/pre_repair_bundle')
ARCH.mkdir(parents=True,exist_ok=True)
six=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','reference_comparison.csv','report.md']
for f in six:
    p=OUT/f
    if p.exists(): shutil.copy2(p,ARCH/f)
print('archived 6 originals to',ARCH)
def sha(p):
    h=hashlib.sha256()
    for b in iter(lambda:open(p,'rb').read(65536),b''):h.update(b)
    return h.hexdigest()
for f in six: print(f,sha(ARCH/f)[:16])
