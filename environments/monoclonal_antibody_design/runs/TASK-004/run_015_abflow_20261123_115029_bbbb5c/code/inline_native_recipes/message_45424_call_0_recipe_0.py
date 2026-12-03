# Prepare route-b input: ONE complex PDB = bridged antibody (C/B) + antigen (A) in the same frame.
import json, os
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
NEW=OLD+'/alternatives_without_epitope_abgen_20261124'
os.makedirs(NEW+'/runs/s7_csp/input',exist_ok=True)
import hashlib
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
BR=OLD+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb'
AG=OLD+'/runs/s1_adapter/antigen_A.pdb'
# merge: antibody chains C,B then antigen A
lines_ab=[l for l in open(BR) if l.startswith('ATOM')]
lines_ag=[l for l in open(AG) if l.startswith('ATOM')]
# renumber serials for antigen
out=NEW+'/runs/s7_csp/input/bridge_complex_5bv7.pdb'
maxser=max(int(l[6:11]) for l in lines_ab)
with open(out,'w') as f:
    for l in lines_ab: f.write(l)
    f.write('TER\n')
    for i,l in enumerate(lines_ag):
        ser=maxser+1+i
        f.write(l[:6]+f'{ser:5d}'+l[11:])
    f.write('TER\nEND\n')
print('complex written:',out,'ab atoms',len(lines_ab),'ag atoms',len(lines_ag),'sha256:',sha(out))
# test set JSONL: name 5bv7? dataset.py uses pdb_name=cplx.pdb_id[:4] for pep lookup (we pass NO pep file) 
ts=NEW+'/runs/s7_csp/input/test_bridge_complex.jsonl'
with open(ts,'w') as f:
    f.write(json.dumps({'pdb_data_path':out,'heavy_chain':'C','light_chain':'B','antigen_chains':['A']})+'\n')
print('test set:',ts)
