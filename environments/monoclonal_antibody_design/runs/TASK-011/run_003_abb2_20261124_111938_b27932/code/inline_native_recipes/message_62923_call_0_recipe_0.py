import json, sqlite3, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
s=json.loads(con.execute("select spec from stages where id='S_matched_scrmsd_v1'").fetchone()[0])
s['id']='S_matched_scrmsd_v2'; s['version']='2'
s['depends_on']=['S_package_v2']
s['inputs']=[
 {'from_stage':'S_package_v2','path':'il17a_results/deliverable_manifest_v2.json'},
 {'path':'inputs/native_cdrs.json','sha256':'defc9987c6fbf5f029b71f7e769889aced4b8c446349cc14b76a2a88a5b1a31e'},
 {'path':'inputs/6ppg.pdb','sha256':'7f7a19d44452c1e5014586cd208b7c587af152af8fe7abbbfd161f79a512a93f'}]
s['outputs']=[{'path':'il17a_results/matched_scrmsd_v2.json'},{'path':'il17a_results/abb2_native_control_v2.pdb'}]
json.dump(s,open(REC+'/.execution/replacement_matched_v2.json','w'),indent=2)
# create versioned copies of the exact validated bytes
import shutil
shutil.copyfile(REC+'/il17a_results/matched_scrmsd_v1.json',REC+'/il17a_results/matched_scrmsd_v2.json')
shutil.copyfile(REC+'/il17a_results/abb2_native_control.pdb',REC+'/il17a_results/abb2_native_control_v2.pdb')
print('copies',sha(REC+'/il17a_results/matched_scrmsd_v2.json')[:12],sha(REC+'/il17a_results/abb2_native_control_v2.pdb')[:12])
