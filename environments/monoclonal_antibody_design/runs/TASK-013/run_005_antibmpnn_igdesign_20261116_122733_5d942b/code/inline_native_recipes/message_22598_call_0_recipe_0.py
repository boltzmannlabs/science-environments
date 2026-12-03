# Adapt the proven runner: new OUT, candidate set from selected_candidates.json
src = open('run_esmfold_all.py').read()
src = src.replace('OUT = "/home/boltzmann10/.sci/cache/scratch/task013_bench"',
                  'OUT = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/structures/esmfold"')
# replace hardcoded candidate dict with load from selected_candidates.json
import re
start = src.index('# the 6 evaluated candidates')
end = src.index('SEQS = {"native": REF_VH} | CANDS')
new_block = '''import json as _json
_sel = _json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json"))
CANDS = {c["candidate_id"]: c["vh"] for c in _sel}
'''
src = src[:start] + new_block + src[end:]
src = src.replace('import os, sys, time, json, gc', 'import os, sys, time, json, gc')
open('run_esmfold_all.py','w').write(src)
print("patched")
