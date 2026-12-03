import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
import os
# distinct versioned output path for the adapter
os.makedirs(NEW+'/runs/s2_agcdr/postproc',exist_ok=True)
man=json.load(open(NEW+'/runs/s2_agcdr/out_manifest.json'))
man['adapter_version']='agcdr-terminal-manifest-v2'
man['source_original_stage']='s2-agcdr-submit'
man['native_job']={'job_name':'agcdr_diff','doc_id':'6b056214c45f4015f0eb3825','state':'succeeded','terminal_confirmed':True}
man['results_zip_sha256']=sha('/home/boltzmann10/.sci/workspace/outputs/results-2.zip')
man['negative_verdict_reference']='runs/s2_agcdr/pilot_verdict.json'
p=NEW+'/runs/s2_agcdr/postproc/terminal_manifest_v2.json'
json.dump(man,open(p,'w'),indent=1)
rep=json.load(open(NEW+'/execution/replacement_s2_manual.json'))
rep['inputs']=[{'path':p,'sha256':sha(p)}]
rep['outputs']=[{'path':'runs/s2_agcdr/postproc/terminal_manifest_v2.json'}]
json.dump(rep,open(NEW+'/execution/replacement_s2_manual.json','w'),indent=1)
print('adapter rewritten with distinct output path')
