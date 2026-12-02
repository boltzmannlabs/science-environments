import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
stage={'id':'EVAL_AAR_manual','workflow':'wf_hcdr3_only','operation':'compute_per_cdr_aar','tool':'local_python','version':'1.0',
 'parameters':{'scopes':['hcdr3','hcdr123'],'rules':['1-shot','best-of-100'],'atoms':'n/a','units':'fraction',
               'launch':'MAIN ran compute_aar.py with explicit CSV+scope arguments; scheduler command in frozen plan omitted arguments and failed; verified JSON outputs registered unchanged.'},
 'inputs':[{'path':'runs/hcdr3_only/results_manual.csv','from_stage':'GEN_HCDR3_manual','role':'samples'},
           {'path':'runs/hcdr123/results_manual.csv','from_stage':'GEN_HCDR123_manual','role':'samples'},
           {'path':'code/compute_aar.py','sha256':sha(root+'/code/compute_aar.py'),'role':'calculator'}],
 'depends_on':['GEN_HCDR3_manual','GEN_HCDR123_manual'],
 'outputs':[{'path':'raw/hcdr3_only_aar.json'},{'path':'raw/hcdr123_aar.json'}],
 'required_endpoints':['E03','E04'],'kind':'manual','command':[],'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False}}
p=root+'/research/replacement_EVAL_AAR.json'; write_file(p,json.dumps(stage,indent=2)+'\n')
# evidence for new stage
E03='Native per-CDR amino-acid recovery, 1-shot: AAR = matched editable positions / editable positions, reported separately from best-of-100; native editable sequence retained in evaluator.'
E04='Native per-CDR amino-acid recovery, best-of-100: max AAR over 100 samples, separate from 1-shot; mean/max/n/n_full_recovery.'
ev={'outcome':'success','summary':'Per-CDR AAR computed from genuine 100-sample CSVs under frozen protocol; 1-shot and best-of-100 kept separate.',
 'artifacts':[{'path':'raw/hcdr3_only_aar.json','sha256':sha(root+'/raw/hcdr3_only_aar.json'),'size':len(open(root+'/raw/hcdr3_only_aar.json','rb').read())},
              {'path':'raw/hcdr123_aar.json','sha256':sha(root+'/raw/hcdr123_aar.json'),'size':len(open(root+'/raw/hcdr123_aar.json','rb').read())}],
 'endpoints':[
   {'id':'E03','status':'computed','definition':E03,'control_id':'native_sequence','evidence_path':'raw/hcdr3_only_aar.json','value':'hcdr3 1-shot 0.889; hcdr123 1-shot 0.75/1.0/0.778 (total 0.84)'},
   {'id':'E04','status':'computed','definition':E04,'control_id':'native_sequence','evidence_path':'raw/hcdr123_aar.json','value':'hcdr3 bo100 0.889; hcdr123 per-CDR max 0.875/1.0/0.889, best single sample total 0.88'}]}
p2=root+'/research/evidence_EVAL_AAR_manual.json'; write_file(p2,json.dumps(ev,indent=2)+'\n')
print('stage sha',sha(p),'evidence sha',sha(p2))
