# s3-realize was blocked (WF-B negative) and its spec depends on the WF-B s2 output; the actual realization now
# consumes the CSP fold (s7 lane). The plan's s3 depends_on s2-agcdr-submit whose RESOLVED form (terminal-manifest)
# is completed, but s3 itself is blocked with a blocker. Per recovery rules: the blocked s3 (WF-B realization
# objective) gets a versioned replacement whose dependency is the CSP fold artifact, preserving operation/endpoints.
import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(NEW+'/execution/plan.json'))
s3=[s for s in plan['stages'] if s['id']=='s3-realize'][0]
rep=dict(s3)
rep['id']='s3-realize-csp'
rep['operation']=s3['operation']
rep['tool']='boltzmann_submit(AntiBMPNN)'
rep['version']='AntiBMPNN on CSP-folded backbone (route b); input 5bv7.pdb sha 8883c0f9 (fold output); window 96-114 one-based'
rep['inputs']=[{'path':NEW+'/runs/s7_csp/smoke/5bv7.pdb','sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7.pdb')}]
rep['parameters']={'job_name':'AntiBMPNN','experiment_data':{'chains_to_design':['C'],'generation_count':32,'input_path':'uploaded fold 8883c0f9','residue_positions_to_design':{'C':'96-114'}},
 'context':'WF-B lane terminated negative (no H3 in agcdr_diff outputs); this realization stage serves WF-C route b: AntiBMPNN H3-window design on the CSP single-fold backbone','seed_disclosure':20261123}
rep['depends_on']=['s2-agcdr-terminal-manifest']
rep['outputs']=[{'path':'runs/s3_realize/out_manifest.json'}]
json.dump(rep,open(NEW+'/execution/replacement_s3.json','w'),indent=1)
print('s3 replacement written')
