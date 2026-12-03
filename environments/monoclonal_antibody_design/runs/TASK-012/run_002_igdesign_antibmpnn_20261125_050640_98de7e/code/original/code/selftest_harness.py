#!/usr/bin/env python3
"""SN3 entrypoint: harness selftest re-verification (idempotent re-run of the selftest block)."""
import json, sys
from pathlib import Path
ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
sys.path.insert(0, str(ROOT/'code'))
import aar_v2, integrity_v2, scrmsd_v2
NATIVE_VH = integrity_v2.NATIVE_VH
r = aar_v2.pooled_aar(NATIVE_VH); assert r['aar'] == 1.0
chk = integrity_v2.check_sample(NATIVE_VH, integrity_v2.NATIVE_VL); assert chk['pass']
self_r = scrmsd_v2.scrmsd_regions(str(ROOT/'inputs/5ngv.pdb'), str(ROOT/'inputs/5ngv.pdb'))
for k in ('hcdr1','hcdr2','hcdr3','hcdr123','fv'):
    assert self_r[k] < 1e-3, (k, self_r[k])
out = {'selftest': 'pass', 'scrmsd_self_zero': {k: self_r[k] for k in ('hcdr1','hcdr2','hcdr3','hcdr123','fv')}}
print(json.dumps(out))
