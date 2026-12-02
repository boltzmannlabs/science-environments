import json, shutil, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for old,new in [('raw/hcdr3_only_aar.json','raw/hcdr3_only_aar_manual.json'),('raw/hcdr123_aar.json','raw/hcdr123_aar_manual.json')]:
    shutil.copyfile(root+'/'+old,root+'/'+new)
p=root+'/research/replacement_EVAL_AAR.json'; d=json.load(open(p))
d['outputs']=[{'path':'raw/hcdr3_only_aar_manual.json'},{'path':'raw/hcdr123_aar_manual.json'}]
write_file(p,json.dumps(d,indent=2)+'\n')
E03='Native per-CDR amino-acid recovery, 1-shot: AAR = matched editable positions / editable positions, reported separately from best-of-100; native editable sequence retained in evaluator.'
E04='Native per-CDR amino-acid recovery, best-of-100: max AAR over 100 samples, separate from 1-shot; mean/max/n/n_full_recovery.'
ev={'outcome':'success','summary':'Per-CDR AAR computed from genuine 100-sample CSVs under frozen protocol; 1-shot and best-of-100 kept separate; verified JSON registered at versioned paths.',
 'artifacts':[{'path':'raw/hcdr3_only_aar_manual.json','sha256':sha(root+'/raw/hcdr3_only_aar_manual.json'),'size':len(open(root+'/raw/hcdr3_only_aar_manual.json','rb').read())},
              {'path':'raw/hcdr123_aar_manual.json','sha256':sha(root+'/raw/hcdr123_aar_manual.json'),'size':len(open(root+'/raw/hcdr123_aar_manual.json','rb').read())}],
 'endpoints':[
   {'id':'E03','status':'computed','definition':E03,'control_id':'native_sequence','evidence_path':'raw/hcdr3_only_aar_manual.json','value':'hcdr3 1-shot 0.889; hcdr123 1-shot 0.75/1.0/0.778 (total 0.84)'},
   {'id':'E04','status':'computed','definition':E04,'control_id':'native_sequence','evidence_path':'raw/hcdr123_aar_manual.json','value':'hcdr3 bo100 0.889; hcdr123 per-CDR max 0.875/1.0/0.889, best single sample total 0.88'}]}
p2=root+'/research/evidence_EVAL_AAR_manual.json'; write_file(p2,json.dumps(ev,indent=2)+'\n')
print('ok',sha(p),sha(p2))
