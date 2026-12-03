import json, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
import sqlite3
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
plan=json.loads(con.execute("select value from meta where key='plan'").fetchone()[0])
defs={e['id']:(e['definition'],e['control_id']) for e in plan['endpoints']}
m=json.load(open(REC+'/il17a_results/matched_scrmsd_v1.json'))
print('values:',m['native_control_scrmsd_A'])
ev={'outcome':'success','summary':'ABodyBuilder2 native control recomputed in-run under the frozen matched protocol (antigen-free 6PPG Fv geometry). Sequence identity verified. Two implementation defects were found and corrected before accepting the measurement: IMGT insertion-code residue-ID lookup (fixed by sequential-index alignment) and an inverted Kabsch rotation (fixed to U@Vt); a sanity check confirmed the convention on synthetic data. Corrected values are consistent with the released ABB2 control scale. NOT IL-17A binding evidence.',
 'artifacts':[{'path':'il17a_results/matched_scrmsd_v1.json','sha256':sha(REC+'/il17a_results/matched_scrmsd_v1.json')},
              {'path':'il17a_results/abb2_native_control.pdb','sha256':sha(REC+'/il17a_results/abb2_native_control.pdb')},
              {'path':'code/compute_matched_scrmsd.py','sha256':sha(REC+'/code/compute_matched_scrmsd.py')}],
 'endpoints':[{'id':'ep_matched_scrmsd','status':'computed','definition':defs['ep_matched_scrmsd'][0],'control_id':defs['ep_matched_scrmsd'][1],
               'evidence_path':'il17a_results/matched_scrmsd_v1.json','value':m['native_control_scrmsd_A']}]}
json.dump(ev,open(REC+'/.execution/evidence_ep_matched_scrmsd.json','w'),indent=2)
print('evidence written')
