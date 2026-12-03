import json, yaml, os
base = 'task_003_pd1_framework_guided_cdr_design'
print(f"{'run':8s} {'run.yaml':10s} {'config':10s} {'results':32s}")
for r in ['run_001','run_002','run_003','run_004']:
    y = yaml.safe_load(open(f'src/{base}/{r}/run.yaml'))
    c = json.load(open(f'configs/{base}/{r}.json'))
    rep = f"results/{base}/{r}/report.md"
    res = 'report.md' if os.path.exists(rep) else 'MISSING'
    extra = []
    for f in ['candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        if os.path.exists(f'results/{base}/{r}/{f}'): extra.append(f.split('.')[0][:4])
    print(f"{r:8s} {y['status']:10s} {c['status']:10s} {res:10s} artifacts: {', '.join(extra) if extra else 'none (per spec §6)'}")
# hash verification
import hashlib
for r in ['run_001','run_002','run_003','run_004']:
    y = yaml.safe_load(open(f'src/{base}/{r}/run.yaml'))
    h = hashlib.sha256(open(f'configs/{base}/{r}.json','rb').read()).hexdigest()
    ok = 'OK' if h == y['config_sha256'] else 'MISMATCH'
    print(r, 'config hash', ok)
