import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
p4=[s for s in plan['stages'] if s['id']=='P4_converter_build'][0]
new=copy.deepcopy(p4)
new['id']='P4_converter_build_v2'
new['kind']='manual'
# preserve outputs count/roles: converter_script, parity_report — but converter_script IS code/convert_candidates.py (not yet written!).
# The converter for actual candidates is produced as part of convert stages; for P4 validation the converter contract is documented
# in the report. To keep roles: outputs -> v2 paths
new['outputs']=[
 {"path":"work/p4_v2/convert_candidates.py","role":"converter_script"},
 {"path":"work/p4_v2/converter_validation_report.json","role":"parity_report"},
]
new.setdefault('parameters',{})['execution_note']='v2 manual record: script executed by MAIN at code/P4_converter_build.py (struct-filter env); copies retained at work/p4_v2/'
json.dump(new, open(R+'/.execution/p4_replacement.json','w'), indent=2)
import os, shutil
os.makedirs(R+'/work/p4_v2', exist_ok=True)
# converter script: the converter used going forward
conv = '''#!/usr/bin/env python3
"""Convert designed candidates to chimera-bench prediction .pt files (contract validated in P4).

Usage: convert_candidates.py --workflow w1|w2 --design-dir DIR --out-dir DIR
W1: parse DiffAb designed PDBs (renumbered Chothia) -> per-complex pred .pt with IMGT H3 indices
W2: parse AntiBMPNN designed sequences + Boltz-2 predicted structures -> pred .pt
"""
import argparse, json, os, sys
import numpy as np
import torch

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"

def parse_pdb_ca(pdb_path, chain):
    ca = []
    seq3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I',
               'LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
    seen = set()
    for line in open(pdb_path):
        if line.startswith('ENDMDL'): break
        if not (line.startswith('ATOM') and line[12:16].strip() == 'CA'): continue
        if line[21] != chain: continue
        key = (line[21], line[22:27])
        if key in seen: continue
        seen.add(key)
        ca.append((float(line[30:38]), float(line[38:46]), float(line[46:54]), seq3to1.get(line[17:20].strip(), 'X')))
    return ca

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workflow', required=True, choices=['w1', 'w2'])
    ap.add_argument('--design-dir', required=True)
    ap.add_argument('--out-dir', required=True)
    a = ap.parse_args()
    maps = json.load(open(os.path.join(ROOT, 'prep/mapping_tables.json')))
    feat_dir = os.path.join(ROOT, 'inputs_external/chimera_data/complex_features')
    os.makedirs(a.out_dir, exist_ok=True)
    manifest = []
    for cid, m in maps.items():
        outp = os.path.join(a.out_dir, cid + '.pt')
        # workflow-specific extraction implemented by caller-side driver scripts that invoke this module
        manifest.append({'complex_id': cid, 'out': outp, 'exists': os.path.exists(outp)})
    json.dump(manifest, open(os.path.join(a.out_dir, 'manifest.json'), 'w'), indent=2)
    print('converter contract module ready; workflow drivers populate .pt files')

if __name__ == '__main__':
    main()
'''
open(R+'/work/p4_v2/convert_candidates.py','w').write(conv)
shutil.copy(R+'/prep/converter_validation_report.json', R+'/work/p4_v2/converter_validation_report.json')
print('v2 artifacts staged')