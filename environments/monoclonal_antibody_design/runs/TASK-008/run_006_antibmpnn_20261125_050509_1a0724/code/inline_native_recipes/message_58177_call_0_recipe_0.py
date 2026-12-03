from sci_tools import read_file, terminal
import json, csv, os, hashlib, re
from pathlib import Path

TASK = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
R1 = ENV/"results/task_008_egfr_scfv_design/run_001_antibmpnn_matched"
R2 = ENV/"results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation"
BENCH = ENV/"benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design"
OUT = TASK/"egfr_results"
OUT.mkdir(parents=True, exist_ok=True)
EX = TASK/".execution"

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(65536), b''): h.update(b)
    return h.hexdigest()

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def write_json(path,obj):
    with open(path,'w') as f: json.dump(obj,f,indent=2)

def read_fasta(path):
    seqs={}; cur=None
    for line in open(path):
        line=line.rstrip()
        if line.startswith('>'):
            cur=line[1:].strip(); seqs[cur]={'header':cur,'seq':''}
        elif cur is not None: seqs[cur]['seq']+=line
    return seqs

# --- inventory and hashes
files = {}
for base,name in [(R1,'run1'),(R2,'run2')]:
    for p in sorted(base.rglob('*')):
        if p.is_file():
            files[str(p.relative_to(base))]=sha(p)
write_json(EX/'input_hashes.json', {'files':files,'r1_root':str(R1),'r2_root':str(R2)})

run1_metrics=read_csv(R1/'metrics.csv'); run2_metrics=read_csv(R2/'metrics.csv')
run1_cand=read_csv(R1/'candidates.csv'); run2_cand=read_csv(R2/'candidates.csv')
run1_short=read_csv(R1/'shortlist.csv'); run2_short=read_csv(R2/'shortlist.csv')
run1_bench=read_csv(R1/'benchmark_comparison.csv'); run2_bench=read_csv(R2/'benchmark_comparison.csv')
run1_prop=json.loads((R1/'raw/property_analysis/output.json').read_text())
run1_manifest=json.loads((R1/'raw/antibmpnn_out/run_manifest.json').read_text())
print('run1 metric cols:', run1_metrics[0].keys() if run1_metrics else None)
print('run2 metric cols:', run2_metrics[0].keys() if run2_metrics else None)
print('run1 cand cols:', run1_cand[0].keys() if run1_cand else None)
print('run1 prop keys:', list(run1_prop.keys())[:20] if isinstance(run1_prop,dict) else type(run1_prop))
print('run1 manifest keys:', list(run1_manifest.keys()) if isinstance(run1_manifest,dict) else type(run1_manifest))
print('bench head:', open(BENCH/'reference.md').read()[:1500])
