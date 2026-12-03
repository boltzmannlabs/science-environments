# The leaf record cites struct_shared.json with a different hash (I rewrote it after makedirs mid-write).
# Recompute current hash; the content is the final correct one. Fix by recording the erratum and adjusting
# the artifact entry is NOT allowed (leaf is frozen). Instead: reconstruct WHY mismatch — I wrote struct_shared.json
# twice (first write failed on missing dir, then saved). The leaf hashed it later? Check leaf's cited hash vs current.
import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
cur=hashlib.sha256(open(NEW+'/runs/s5_eval/struct_shared.json','rb').read()).hexdigest()
leaf=json.load(open(NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json'))
for a in leaf['artifacts']:
    if 'struct_shared' in a['path']:
        print('leaf cites:',a['sha256'])
        print('current  :',cur)
