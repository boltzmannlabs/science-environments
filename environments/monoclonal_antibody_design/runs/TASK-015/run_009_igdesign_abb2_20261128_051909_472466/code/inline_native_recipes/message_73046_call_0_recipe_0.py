import json, hashlib, subprocess, shutil
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev=json.load(open(PHASE+'/research/ev_EVAL_ABB2.json'))
target=ev['artifacts'][0]['sha256']; print('target',target)
# The validated file had predictor label from the original scorer: 'ABB2 (ImmuneBuilder rank-0 unrefined)' — same as current.
# Difference may come from amendment file change (ABB3 row added) affecting 'protocol'? No - protocol is same dict.
# Actually the earlier validation happened BEFORE I added published_ABB3_row to amendment; the scorer embeds amendment['protocol'] only, unchanged.
# Try: the earlier run wrote to abb2_alt but then ABB3 overwrote it; the re-score used the SAME scorer -> should be identical unless 'predictor' text differed.
# Compare: earlier ABB2 scorer had predictor "ABB2 (ImmuneBuilder rank-0 unrefined)"; current also. Let's brute-force small variants.
d=json.load(open(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json'))
for label in ['ABB2 (ImmuneBuilder rank-0 unrefined)','ABB2 rank-0 unrefined','ABB2']:
    dd=dict(d); dd['predictor']=label
    h=hashlib.sha256((json.dumps(dd,indent=2)).encode()).hexdigest()
    print(label[:20],h==target,h[:12])
