import json, shutil, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
src=NEW+'/runs/s7_csp/input/bridge_complex_5bv7.pdb'
dst_dir=NEW+'/runs/s7_csp/input'
dst=dst_dir+'/5bv7.pdb'
shutil.copyfile(src,dst)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
print('copied to 5bv7.pdb, sha:',sha(dst),'(source a4dad73b...)')
ts=dst_dir+'/test_bridge_complex_5bv7key.jsonl'
with open(ts,'w') as f:
    f.write(json.dumps({'pdb_data_path':dst,'heavy_chain':'C','light_chain':'B','antigen_chains':['A']})+'\n')
print('test set rewritten:',ts)
# check surf cache key present
import pickle
surf=pickle.load(open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test_surf.pkl','rb'))
print('surf has 5bv7:','5bv7' in surf, '| n entries:',len(surf))
