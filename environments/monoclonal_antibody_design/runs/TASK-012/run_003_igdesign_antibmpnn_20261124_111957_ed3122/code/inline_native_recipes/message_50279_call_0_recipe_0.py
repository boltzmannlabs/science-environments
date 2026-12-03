import json,hashlib,glob
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
base=Path('run-artifacts/sn2_probe')
res={
 'probe':{'job_name':'AntiBMPNN','doc_id':'6b05b5b61715676d0340605a','experiment_name':'AntiBMPNN - 20261124-160508Z - 5e84fc',
  'submitted_encoding':{'H':'97-104'},'generation_count':3,'backend_seed':37,'sampling_temperature':0.1,'model_name':'antibmpnn_020',
  'input_sha256':'c3ad6c80916e99679a8db17b7a15b26278af7eafa316b70a044360b1899dfa67'},
 'evidence':{
  'fixed_pdbs_H_not_fixed_1based':[97,98,99,100,101,102,103,104],
  'observed_diff_positions_0based_in_113aa_H':[98,99,100],
  'interpretation':'residue_positions_to_design = 1-based indices into the parsed chain sequence (5NGV chain H parsed from resnum 2, 113 aa, no gaps)',
  'frozen_encoding':{'hcdr3_0based':[95,102],'hcdr3_1based_seqindex':'96-103',
   'hcdr1_0based':[24,31],'hcdr1_1based_seqindex':'25-32',
   'hcdr2_0based':[49,56],'hcdr2_1based_seqindex':'50-57',
   'hcdr123_1based_seqindex':'25-32,50-57,96-103'}},
 'policy':{'backend_fixed':{'seed':37,'sampling_temperature':0.1,'backbone_noise':0.0,'model':'antibmpnn_020'},'caveat':'No user-facing seed field in contract; record payload hashes + job ids (C6 partial)'},
 'artifacts':{'zip':'/home/boltzmann10/.sci/workspace/outputs/antibmpnn_results-16.zip','zip_sha256':h('/home/boltzmann10/.sci/workspace/outputs/antibmpnn_results-16.zip'),
  'extracted_dir':str(base)},
 'outcome':'success'}
Path('run-artifacts/mask_gate_results_v2.json').write_text(json.dumps(res,indent=1))
ev={'artifacts':[{'path':'run-artifacts/mask_gate_results_v2.json','sha256':h('run-artifacts/mask_gate_results_v2.json')}],
 'outcome':'success','job_id':'6b05b5b61715676d0340605a',
 'summary':'SN2 mask gate PASSED with corrected encoding: backend interprets residue_positions_to_design as 1-based chain-sequence indices (verified from fixed_pdbs H designed set [97-104] == requested span; observed diffs 0-based 98-100 within intended window). Frozen: hcdr3=96-103, hcdr123=25-32,50-57,96-103 (1-based seq-index). VL chain L and antigen A fully fixed. Seed/temperature backend-fixed (37/0.1) recorded as caveat.'}
Path('run-artifacts/sn2_v2_evidence.json').write_text(json.dumps(ev))
print('written')
