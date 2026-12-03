#!/usr/bin/env python3
"""REPORT_bundle entrypoint (declared command python3 code/build_bundle.py).

Assembles/refreshes the five canonical deliverables from the validated stage
outputs and verifies the complete bundle. Idempotent; does not rerun science.
"""
import subprocess, sys, json, hashlib
from pathlib import Path
ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
R = subprocess.run([sys.executable, str(ROOT/'code/build_bundle_parts.py')], cwd=ROOT, capture_output=True, text=True)
print(R.stdout.strip())
if R.returncode != 0:
    print(R.stderr[-2000:]); sys.exit(1)
# report.md is authored content (already in place); verify the full bundle
need = ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
out = {}
for n in need:
    p = ROOT/'acvr2b_results'/n
    assert p.is_file() and p.stat().st_size > 0, n
    out[n] = hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps({'bundle_verified': True, 'sha256': {k: v[:16] for k, v in out.items()}}))
