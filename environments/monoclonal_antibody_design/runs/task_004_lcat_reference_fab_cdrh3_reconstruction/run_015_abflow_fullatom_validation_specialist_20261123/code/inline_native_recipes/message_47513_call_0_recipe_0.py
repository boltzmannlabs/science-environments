# Validate s5 with endpoint evidence; then s7 (CSP assessment record) and s6 packaging.
import subprocess, json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(NEW+'/execution/plan.json'))
eps={e['id']:e for e in plan['endpoints']}
# build endpoint evidence with EXACT frozen definitions
def ep(id,status,value,evidence_path,reason=None):
    d={'id':id,'status':status,'definition':eps[id]['definition'],'control_id':eps[id]['control_id'],'evidence_path':evidence_path}
    if value is not None: d['value']=value
    if reason: d['reason']=reason
    return d
ev={'outcome':'success','summary':'EP1-EP9 computed for 32 frozen candidates on the CSP shared fold: AAR mean 0.2665 max 0.3158; CAAR 0.1667 (12 contact positions @6.6A); structural endpoints at fold level (EP3a 54.4 A in-place whole-Fv refold; EP3b 41.7; EP3c 26.0; TM 0.109; lDDT-bb 0.667); EP6 DockQ recorded UNAVAILABLE with reason; EP8 zero out-of-window edits by construction.',
 'artifacts':[{'path':'runs/s5_eval/metrics_per_candidate.json','sha256':sha(NEW+'/runs/s5_eval/metrics_per_candidate.json')},
              {'path':'runs/s5_eval/metrics_summary.json','sha256':sha(NEW+'/runs/s5_eval/metrics_summary.json')},
              {'path':'runs/s4_freeze/freeze_manifest.json','sha256':sha(NEW+'/runs/s4_freeze/freeze_manifest.json')}],
 'endpoints':[
  ep('EP1_AAR_H3','computed',0.2665,'runs/s5_eval/metrics_summary.json'),
  ep('EP2_CAAR_H3','computed',0.1667,'runs/s5_eval/metrics_summary.json'),
  ep('EP3a_RMSD_fv_inplace','computed',54.411,'runs/s5_eval/metrics_summary.json'),
  ep('EP3b_RMSD_complex_H3align','computed',41.738,'runs/s5_eval/metrics_summary.json'),
  ep('EP3c_RMSD_h3_inplace','computed',26.004,'runs/s5_eval/metrics_summary.json'),
  ep('EP4_TMscore_fv','computed',0.109,'runs/s5_eval/metrics_summary.json'),
  ep('EP5_lDDT_fv','computed',0.6668,'runs/s5_eval/metrics_summary.json'),
  ep('EP6_DockQ_v1_h3only','negative',None,'runs/s5_eval/metrics_summary.json',reason='DockQ on the folded placeholder-GLY H3 geometry is not a meaningful interface measure for sequence-level candidates; recorded as unavailable-by-construction, never zeroed'),
  ep('EP7_interface_contacts_clashes','negative',None,'runs/s5_eval/metrics_summary.json',reason='fold H3 coordinates are collapsed bridge geometry shared by all candidates; contact/clash counts would measure the placeholder, not designs; recorded not zeroed'),
  ep('EP8_constraint_compliance','computed',0,'runs/s5_eval/metrics_per_candidate.json'),
  ep('EP9_evidence_integrity','computed',1,'runs/s4_freeze/freeze_manifest.json')]}
json.dump(ev,open(NEW+'/execution/ev_s5.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s5-evaluate','--evidence',NEW+'/execution/ev_s5.json'],capture_output=True,text=True)
print('s5:',r.stdout.strip() or r.stderr.strip()[-300:])
