# Quick fix run of the H5 control analysis against the v2 single-sample output
import sys
sys.path.insert(0,'.')
import h5_reconstruction_control as m
m.SCRIPT = None
# monkeypatch paths: pred file & conf file
import json, numpy as np
from collections import OrderedDict
from prep_design_inputs import parse_protein, THREE2ONE, kabsch
SCRATCH='/home/boltzmann10/.sci/cache/scratch/task002'
exp = parse_protein(f'{SCRATCH}/35TL.pdb')
pred = parse_protein(f'{SCRATCH}/h5_control_v2_raw/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
seq = lambda residues: ''.join(THREE2ONE[r['resn']] for r in residues.values())
exp_ag=OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='A')
exp_vh=OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='B')
exp_vl=OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='C')
pred_a=OrderedDict((k[1],r) for k,r in pred.items() if k[0]=='A')
pred_b=OrderedDict((k[1],r) for k,r in pred.items() if k[0]=='B')
link='AGGGGSGGGGSGGGS'
scfv_pred = seq(pred_b)
print('pred B is scFv (VH+link+VL)?', scfv_pred == seq(exp_vh)+link+seq(exp_vl), 'len', len(scfv_pred))
# local numbering for pred scFv: 1..242; VH 1..120, VL 136..242
