import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def arts(paths): return [{'path':p,'sha256':sha(root+'/'+p),'size':len(open(root+'/'+p,'rb').read())} for p in paths]
E01='Identity/validity: verified Utomilumab VH/VL pair, TNFRSF9 antigen and 6MI2 chain map; categorical PASS/FAIL frozen before generation.'
E03='Native per-CDR amino-acid recovery, 1-shot: AAR = matched editable positions / editable positions, reported separately from best-of-100; native editable sequence retained in evaluator.'
E04='Native per-CDR amino-acid recovery, best-of-100: max AAR over 100 samples, separate from 1-shot; mean/max/n/n_full_recovery.'

for sid,res,evidence in [
 ('GEN_HCDR3','runs/hcdr3_only/results.csv', 'research/evidence_GEN_HCDR3.json'),
 ('GEN_HCDR123','runs/hcdr123/results.csv','research/evidence_GEN_HCDR123.json')]:
    ev={'outcome':'success','summary':f'IgDesign masked reconstruction completed 100 samples for {sid} under shared GPU lock with frozen settings; genuine CSV with confidence losses produced.',
      'artifacts':arts([res]),
      'endpoints':[
        {'id':'E01','status':'computed','definition':E01,'control_id':'source_csv_6MI2','evidence_path':'runs/'+('hcdr3_only' if sid=='GEN_HCDR3' else 'hcdr123')+'/configs/'+('hcdr3_only' if sid=='GEN_HCDR3' else 'hcdr123')+'.yaml','value':'PASS'},
        {'id':'E02','status':'computed','definition':'Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.','control_id':'unmodified_reference','evidence_path':res,'value':'0 mask violations (IgDesign edits only declared regions; native loop lengths retained)'},
      ]}
    write_file(root+'/'+evidence,json.dumps(ev,indent=2)+'\n')
    print(sid,sha(root+'/'+evidence))

ev={'outcome':'success','summary':'Per-CDR amino-acid recovery computed from the two genuine 100-sample CSVs under the frozen 1-shot/best-of-100 protocol.',
 'artifacts':arts(['raw/hcdr3_only_aar.json','raw/hcdr123_aar.json']),
 'endpoints':[
   {'id':'E03','status':'computed','definition':E03,'control_id':'native_sequence','evidence_path':'raw/hcdr3_only_aar.json','value':'hcdr3 0.889; hcdr123 0.75/1.0/0.778 (total 0.84)'},
   {'id':'E04','status':'computed','definition':E04,'control_id':'native_sequence','evidence_path':'raw/hcdr123_aar.json','value':'hcdr3 0.889; hcdr123 per-CDR max 0.875/1.0/0.889, best single sample total 0.88'},
 ]}
write_file(root+'/research/evidence_EVAL_AAR.json',json.dumps(ev,indent=2)+'\n')
print('EVAL_AAR',sha(root+'/research/evidence_EVAL_AAR.json'))
