#!/usr/bin/env python3
"""Build the task_012 run_001 execution plan in the ledger's strict schema."""
import json, hashlib, sys
from pathlib import Path

ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

PDB_H = sha(ROOT/'inputs/5ngv.pdb')
CSV_H = sha(ROOT/'inputs/Bimagrumab-ACVR2B.csv')
PORTFOLIO_H = sha(ROOT/'research/portfolio/workflow_portfolio_task_012.md')
PROTOCOL_H = sha(ROOT/'research/protocols/benchmark_protocol_task_012.md')

def stage(sid, wf, op, tool, version, params, inputs, deps, outputs, endpoints, kind='local',
          command=None, resources=None, cwd='.'):
    s = {'id': sid, 'workflow': wf, 'operation': op, 'tool': tool, 'version': version,
         'parameters': params, 'inputs': inputs, 'depends_on': deps, 'outputs': outputs,
         'required_endpoints': endpoints, 'kind': kind}
    if command: s['command'] = command
    if resources: s['resources'] = resources
    if cwd: s['cwd'] = cwd
    return s

def art(path, h=None, role=None, from_stage=None):
    a = {'path': path, 'sha256': h if h else sha(ROOT/path)}
    if role: a['role'] = role
    if from_stage: a['from_stage'] = from_stage
    return a

def out(path, role=None):
    o = {'path': path}
    if role: o['role'] = role
    return o

IG_REPO = '/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
IG_ENV = '/home/boltzmann10/anaconda3/envs/igdesign/bin/python'

stages = [
    stage('SN0_integrity', 'wf-shared', 'input integrity re-hash', 'sha256sum', 'coreutils-9',
          {'files': ['inputs/5ngv.pdb', 'inputs/Bimagrumab-ACVR2B.csv']},
          [art('inputs/5ngv.pdb', PDB_H, 'reference_structure'),
           art('inputs/Bimagrumab-ACVR2B.csv', CSV_H, 'released_reference_csv')],
          [],
          [out('run-artifacts/integrity_sn0.txt', 'integrity_record')],
          [], 'local',
          ['bash','-lc','cd {root} && sha256sum inputs/5ngv.pdb inputs/Bimagrumab-ACVR2B.csv > run-artifacts/integrity_sn0.txt && grep -c . run-artifacts/integrity_sn0.txt'],
          {'cpu':1,'ram_mb':200,'gpu':False}),
    stage('SN1_igdesign_qualification', 'wf-shared', 'IgDesign env + sample-knob qualification (pilot n=3)', 'IgDesign wrapper', '70431eef',
          {'repo': IG_REPO, 'env': '/home/boltzmann10/anaconda3/envs/igdesign',
           'ckpt_lmdesign': 'igdesign_acvr2b_holdout.ckpt', 'ckpt_pmpnn': 'igmpnn_acvr2b_holdout.ckpt sha256 5ead311d2d9da05ee412fef65cb448d09c1a6629b8c60c8cea80c2bc3177f5d6',
           'pilot_samples': 3, 'masks_0based': {'hcdr1': [24,31], 'hcdr2': [49,56], 'hcdr3': [95,102]},
           'structure': 'inputs/5ngv.pdb', 'chains': {'heavy':'H','light':'L','antigen':'A'}},
          [art('inputs/5ngv.pdb', PDB_H, 'conditioning_structure')],
          ['SN0_integrity'],
          [out('run-artifacts/sn1_qualification.json', 'knob_mapping_and_pilot')],
          [], 'local',
          ['bash','-lc', f'cd {{root}} && PYTHONPATH={IG_REPO}/src:{IG_REPO} {IG_ENV} code/probe_and_pilot.py'],
          {'cpu':2,'ram_mb':3000,'gpu':True,'gpu_mb':19000}),
    stage('SN3_harness', 'wf-shared', 'evaluation harness (AAR/integrity/scRMSD/provenance) + selftest', 'python3-stdlib harness', 'task012-v1',
          {'masks_0based': {'hcdr1': [24,31], 'hcdr2': [49,56], 'hcdr3': [95,102]},
           'native_cdrs': {'hcdr1':'GYTFTSSY','hcdr2':'INPVSGST','hcdr3':'ARGGWFDY'},
           'scrmsd': {'atoms':['N','CA','C','O'],'superposition':'framework outside HCDR123 union (VH+VL)','reference':'raw crystal 5NGV chains H+L'}},
          [art('inputs/5ngv.pdb', PDB_H, 'reference_structure'),
           art('inputs/Bimagrumab-ACVR2B.csv', CSV_H, 'native_cdr_source')],
          ['SN0_integrity'],
          [out('code/aar.py','aar_module'), out('code/integrity.py','integrity_module'),
           out('code/scrmsd.py','scrmsd_module'), out('run-artifacts/harness_selftest.json','selftest')],
          [], 'local',
          ['bash','-lc','cd {root} && python3 code/build_harness.py && python3 code/selftest_harness.py'],
          {'cpu':1,'ram_mb':500,'gpu':False}),
    stage('SN2_antibmpnn_mask_gate', 'wf-shared', 'AntiBMPNN mask-encoding validation probe (remote)', 'Boltzmann AntiBMPNN', 'plugin-deferred',
          {'generation_count': 3, 'chains_to_design': ['H'], 'candidate_encodings': ['seq-index-1based:hcdr3=96-103', 'resnum:hcdr3=97-104'],
           'acceptance': 'changed positions fall exactly inside intended CDR window'},
          [art('inputs/5ngv.pdb', PDB_H, 'design_structure')],
          ['SN0_integrity'],
          [out('run-artifacts/mask_gate_results.json', 'frozen_mask_encoding')],
          [], 'remote'),
    stage('SN4_boltz2_native_control', 'wf-shared', 'Boltz2 native Fv control (3 seeds) + tripwire', 'Boltzmann Boltz2', 'plugin-deferred',
          {'construct': 'Fv-only VH+VL from 5NGV, no antigen/template', 'seeds': [0,1,2],
           'tripwire_fv_scrmsd_A': 2.25},
          [art('inputs/5ngv.pdb', PDB_H, 'reference_structure')],
          ['SN0_integrity', 'SN3_harness'],
          [out('run-artifacts/sn4_native_control.json', 'native_control_metrics')],
          [], 'remote'),
    stage('WFA_gen', 'wf-a-hcdr3-igdesign', 'IgDesign HCDR3-only generation (1-shot + n=100)', 'IgDesign', '70431eef+acvr2b-holdout',
          {'region_order': ['hcdr3'], 'masks_0based': {'hcdr3': [95,102]},
           'sampling': {'1shot': '1/1/1', '100': 'SN1-frozen knob mapping'}, 'seed': 0,
           'condition_on_light_chain': True, 'condition_on_antigen': True, 'predict_light_chain': False,
           'temperatures': {'lm': 0.5, 'pmpnn': 0.5}},
          [art('inputs/5ngv.pdb', PDB_H, 'conditioning_structure', from_stage='SN0_integrity'),
           {'path': 'run-artifacts/sn1_qualification.json', 'from_stage': 'SN1_igdesign_qualification', 'role': 'knob_mapping', 'sha256': None}],
          ['SN1_igdesign_qualification'],
          [out('acvr2b_results/raw/hcdr3_igdesign_1shot.csv','one_sample'),
           out('acvr2b_results/raw/hcdr3_igdesign_100.csv','hundred_samples')],
          [], 'local',
          ['bash','-lc', f'cd {{root}} && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock bash code/run_wfa.sh'],
          {'cpu':2,'ram_mb':3000,'gpu':True,'gpu_mb':19000}),
    stage('WFB_gen', 'wf-b-hcdr123-igdesign', 'IgDesign HCDR123 generation (1-shot + n=100)', 'IgDesign', '70431eef+acvr2b-holdout',
          {'region_order': ['hcdr1','hcdr2','hcdr3'], 'masks_0based': {'hcdr1':[24,31],'hcdr2':[49,56],'hcdr3':[95,102]},
           'sampling': {'1shot': '1/1/1', '100': 'SN1-frozen knob mapping'}, 'seed': 0,
           'condition_on_light_chain': True, 'condition_on_antigen': True, 'predict_light_chain': False,
           'temperatures': {'lm': 0.5, 'pmpnn': 0.5}},
          [art('inputs/5ngv.pdb', PDB_H, 'conditioning_structure', from_stage='SN0_integrity')],
          ['SN1_igdesign_qualification', 'WFA_gen'],
          [out('acvr2b_results/raw/hcdr123_igdesign_1shot.csv','one_sample'),
           out('acvr2b_results/raw/hcdr123_igdesign_100.csv','hundred_samples')],
          [], 'local',
          ['bash','-lc', f'cd {{root}} && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock bash code/run_wfb.sh'],
          {'cpu':2,'ram_mb':3000,'gpu':True,'gpu_mb':19000}),
    stage('WFC_gen', 'wf-c-hcdr3-antibmpnn', 'AntiBMPNN HCDR3-only generation (remote, gc=1 + gc=100)', 'Boltzmann AntiBMPNN', 'plugin-deferred',
          {'chains_to_design': ['H'], 'residue_positions_to_design': 'SN2-frozen encoding', 'generation_counts': [1, 100]},
          [art('inputs/5ngv.pdb', PDB_H, 'design_structure', from_stage='SN0_integrity'),
           {'path': 'run-artifacts/mask_gate_results.json', 'from_stage': 'SN2_antibmpnn_mask_gate', 'role': 'frozen_mask_encoding', 'sha256': None}],
          ['SN2_antibmpnn_mask_gate'],
          [out('acvr2b_results/raw/hcdr3_antibmpnn_1.csv','one_sample'),
           out('acvr2b_results/raw/hcdr3_antibmpnn_100.csv','hundred_samples')],
          [], 'remote'),
    stage('WFD_gen', 'wf-d-hcdr123-antibmpnn', 'AntiBMPNN HCDR123 generation (remote, gc=1 + gc=100)', 'Boltzmann AntiBMPNN', 'plugin-deferred',
          {'chains_to_design': ['H'], 'residue_positions_to_design': 'SN2-frozen three-span union', 'generation_counts': [1, 100]},
          [art('inputs/5ngv.pdb', PDB_H, 'design_structure', from_stage='SN0_integrity'),
           {'path': 'run-artifacts/mask_gate_results.json', 'from_stage': 'SN2_antibmpnn_mask_gate', 'role': 'frozen_mask_encoding', 'sha256': None}],
          ['SN2_antibmpnn_mask_gate'],
          [out('acvr2b_results/raw/hcdr123_antibmpnn_1.csv','one_sample'),
           out('acvr2b_results/raw/hcdr123_antibmpnn_100.csv','hundred_samples')],
          [], 'remote'),
    stage('EVAL_cells', 'wf-shared', 'Evaluate all generator cells: integrity + AAR endpoints', 'python3 harness', 'task012-v1',
          {'endpoints': ['EP-AAR-1SHOT','EP-AAR-BO100-ORACLE','EP-AAR-BO100-SCORE','EP-AAR-H1','EP-AAR-H2','EP-AAR-H3','EP-AAR-AGG','EP-INTEGRITY-VL','EP-INTEGRITY-FW','EP-LEN','EP-DIV']},
          [art('inputs/Bimagrumab-ACVR2B.csv', CSV_H, 'native_cdr_source', from_stage='SN0_integrity'),
           {'path': 'acvr2b_results/raw/hcdr3_igdesign_1shot.csv', 'from_stage': 'WFA_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr3_igdesign_100.csv', 'from_stage': 'WFA_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr123_igdesign_1shot.csv', 'from_stage': 'WFB_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr123_igdesign_100.csv', 'from_stage': 'WFB_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr3_antibmpnn_1.csv', 'from_stage': 'WFC_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr3_antibmpnn_100.csv', 'from_stage': 'WFC_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr123_antibmpnn_1.csv', 'from_stage': 'WFD_gen', 'role': 'raw_generation', 'sha256': None},
           {'path': 'acvr2b_results/raw/hcdr123_antibmpnn_100.csv', 'from_stage': 'WFD_gen', 'role': 'raw_generation', 'sha256': None}],
          ['SN3_harness','WFA_gen','WFB_gen','WFC_gen','WFD_gen'],
          [out('acvr2b_results/metrics_aar.json','aar_metrics'), out('acvr2b_results/candidates.csv','candidate_table'),
           out('acvr2b_results/shortlist.csv','shortlist')],
          ['EP-AAR-1SHOT','EP-AAR-BO100-ORACLE','EP-AAR-BO100-SCORE','EP-AAR-H1','EP-AAR-H2','EP-AAR-H3','EP-AAR-AGG','EP-INTEGRITY-VL','EP-INTEGRITY-FW','EP-LEN','EP-DIV'],
          'local',
          ['bash','-lc','cd {root} && python3 code/evaluate_cells.py'],
          {'cpu':1,'ram_mb':500,'gpu':False}),
    stage('STRUCT_boltz2', 'wf-shared', 'Boltz2 structural subset: top-3 per cell x 3 seeds; scRMSD vs crystal + native-control deltas', 'Boltzmann Boltz2 + scrmsd.py', 'plugin-deferred',
          {'selection': 'top-3 non-duplicate per cell by generator score (pre-declared)', 'seeds': [0,1,2],
           'regions': ['hcdr1','hcdr2','hcdr3','hcdr123','fv']},
          [art('inputs/5ngv.pdb', PDB_H, 'reference_structure', from_stage='SN0_integrity'),
           {'path': 'acvr2b_results/shortlist.csv', 'from_stage': 'EVAL_cells', 'role': 'structural_subset', 'sha256': None},
           {'path': 'run-artifacts/sn4_native_control.json', 'from_stage': 'SN4_boltz2_native_control', 'role': 'native_control', 'sha256': None}],
          ['EVAL_cells','SN4_boltz2_native_control'],
          [out('acvr2b_results/raw/boltz2/','structural_predictions'), out('acvr2b_results/metrics_scrmsd.json','scrmsd_metrics')],
          ['EP-SCRMSD-BOLTZ2-H1','EP-SCRMSD-BOLTZ2-H2','EP-SCRMSD-BOLTZ2-H3','EP-SCRMSD-BOLTZ2-H123','EP-SCRMSD-BOLTZ2-FV'],
          'remote'),
    stage('REPORT_bundle', 'wf-shared', 'Assemble acvr2b_results bundle + env-tree packaging + benchmark comparison', 'python3 bundler', 'task012-v1',
          {'bundle_files': ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md'],
           'env_tree': 'configs/src/results per ENVIRONMENT_SPEC.md'},
          [art('research/protocols/benchmark_protocol_task_012.md', PROTOCOL_H, 'benchmark_protocol'),
           {'path': 'acvr2b_results/metrics_aar.json', 'from_stage': 'EVAL_cells', 'role': 'aar_metrics', 'sha256': None},
           {'path': 'acvr2b_results/metrics_scrmsd.json', 'from_stage': 'STRUCT_boltz2', 'role': 'scrmsd_metrics', 'sha256': None},
           {'path': 'run-artifacts/integrity_sn0.txt', 'from_stage': 'SN0_integrity', 'role': 'integrity_record', 'sha256': None}],
          ['EVAL_cells','STRUCT_boltz2'],
          [out('acvr2b_results/designed_sequences.fasta','sequences'), out('acvr2b_results/metrics.json','metrics'),
           out('acvr2b_results/benchmark_comparison.csv','benchmark_comparison'), out('acvr2b_results/report.md','report')],
          [], 'local',
          ['bash','-lc','cd {root} && python3 code/build_bundle.py'],
          {'cpu':1,'ram_mb':500,'gpu':False}),
]

# deferred-input artifacts get sha256 None -> strip key (ledger resolves via from_stage)
for s in stages:
    for a in s['inputs']:
        if a.get('sha256') is None:
            a.pop('sha256')

plan = {
  'workflows': [
    {'id':'wf-shared','objective':'Shared preparation, evaluation and reporting stages serving all four design workflows'},
    {'id':'wf-a-hcdr3-igdesign','objective':'HCDR3-only masked native reconstruction/redesign on the fixed 5NGV backbone with the ACVR2B-holdout IgDesign generator; VL and framework fully preserved; 1-shot and best-of-100 AAR endpoints'},
    {'id':'wf-b-hcdr123-igdesign','objective':'HCDR123 union (24-position) redesign with the same IgDesign conditioning; distinct editable-scope hypothesis; per-CDR + aggregate AAR endpoints'},
    {'id':'wf-c-hcdr3-antibmpnn','objective':'HCDR3-only fixed-backbone redesign by remote AntiBMPNN under the SN2-validated mask encoding; distinct generator-family hypothesis'},
    {'id':'wf-d-hcdr123-antibmpnn','objective':'HCDR123 union redesign by remote AntiBMPNN; generator x scope cell completing the four-cell matrix'}
  ],
  'endpoints': [
    {'id':'EP-AAR-H1','required':True,'control_id':'C1','definition':{'metric':'per-CDR amino-acid recovery HCDR1','units':'fraction','direction':'higher','protocol':'index-wise matches over native length 8 within mask 0-based 24-31'}},
    {'id':'EP-AAR-H2','required':True,'control_id':'C1','definition':{'metric':'per-CDR amino-acid recovery HCDR2','units':'fraction','direction':'higher','protocol':'index-wise matches over native length 8 within mask 0-based 49-56'}},
    {'id':'EP-AAR-H3','required':True,'control_id':'C1','definition':{'metric':'per-CDR amino-acid recovery HCDR3','units':'fraction','direction':'higher','protocol':'index-wise matches over native length 8 within mask 0-based 95-102'}},
    {'id':'EP-AAR-AGG','required':True,'control_id':'C1','definition':{'metric':'pooled recovery over HCDR123 union','units':'matches/24','direction':'higher','protocol':'pooled positions over the 24-position union mask'}},
    {'id':'EP-AAR-1SHOT','required':True,'control_id':'C6','definition':{'metric':'1-shot AAR per CDR + aggregate','units':'fraction','direction':'higher','protocol':'sample index 0 of the seeded stream; seed recorded'}},
    {'id':'EP-AAR-BO100-ORACLE','required':True,'control_id':'C1','definition':{'metric':'best-of-100 AAR, oracle rule','units':'fraction','direction':'higher','protocol':'max per-CDR/aggregate AAR over the same n=100 seeded samples'}},
    {'id':'EP-AAR-BO100-SCORE','required':True,'control_id':'C6','definition':{'metric':'best-of-100 AAR, model-score selection','units':'fraction','direction':'higher','protocol':'AAR of the sample selected by generator score (IgDesign argmin summed ce_loss; AntiBMPNN pre-declared score direction)'}},
    {'id':'EP-INTEGRITY-VL','required':True,'control_id':'C2','definition':{'metric':'VL byte-exact preservation','units':'pass/fail per sample','direction':'higher','protocol':'exact string compare vs input VL; fail rejects sample'}},
    {'id':'EP-INTEGRITY-FW','required':True,'control_id':'C3','definition':{'metric':'framework byte-exact preservation','units':'pass/fail per sample','direction':'higher','protocol':'exact compare outside declared mask both chains'}},
    {'id':'EP-LEN','required':True,'control_id':'C4','definition':{'metric':'CDR length conformance','units':'pass/fail per sample','direction':'higher','protocol':'designed CDR length 8/8/8 under fixed backbone'}},
    {'id':'EP-DIV','required':False,'control_id':'C1','definition':{'metric':'CDR sequence diversity','units':'distinct/n','direction':'higher','protocol':'distinct CDR tuples per cell; optional descriptor'}},
    {'id':'EP-SCRMSD-BOLTZ2-H1','required':True,'control_id':'C5','definition':{'metric':'Boltz2 HCDR1 scRMSD','units':'A','direction':'lower','protocol':'backbone N/CA/C/O RMSD over HCDR1 after Kabsch on framework; 3 seeds mean/sd; within-Boltz2 deltas valid, cross-predictor context-only'}},
    {'id':'EP-SCRMSD-BOLTZ2-H2','required':True,'control_id':'C5','definition':{'metric':'Boltz2 HCDR2 scRMSD','units':'A','direction':'lower','protocol':'as H1 over HCDR2 mask'}},
    {'id':'EP-SCRMSD-BOLTZ2-H3','required':True,'control_id':'C5','definition':{'metric':'Boltz2 HCDR3 scRMSD','units':'A','direction':'lower','protocol':'as H1 over HCDR3 mask'}},
    {'id':'EP-SCRMSD-BOLTZ2-H123','required':True,'control_id':'C5','definition':{'metric':'Boltz2 HCDR123 scRMSD','units':'A','direction':'lower','protocol':'as H1 over HCDR123 union mask'}},
    {'id':'EP-SCRMSD-BOLTZ2-FV','required':True,'control_id':'C5','definition':{'metric':'Boltz2 Fv scRMSD','units':'A','direction':'lower','protocol':'as H1 over full VH+VL variable domains'}}
  ],
  'stages': stages
}
(ROOT/'plan_run001_v1.json').write_text(json.dumps(plan, indent=1))
print('plan written; workflows:', len(plan['workflows']), 'stages:', len(stages), 'endpoints:', len(plan['endpoints']))
