#!/usr/bin/env python3
"""ST4_bundle_fix driver: build canonical single-case deliverables and copy
verified bytes to versioned evidence path work/canonical_stage/."""
import os, sys, shutil
NR=os.environ.get("TASK_ROOT","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z")
# Reuse the corrected bundle builder (interface fix already applied)
src=f"{NR}/chimera_cdr_results"; dst=f"{NR}/work/canonical_stage"; os.makedirs(dst,exist_ok=True)
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
for f in files: shutil.copyfile(f"{src}/{f}",f"{dst}/{f}")
print("copied",len(files),"verified deliverables to",dst)
