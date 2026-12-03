#!/usr/bin/env python3
"""S04R prep: build split-entity Boltz-2 yamls for the 16 parent-faithful candidates
plus the parent control (declared negative control: unedited parent must not show
epitope engagement). Frozen E-chain convention from the prior verified campaign:
matched single-sequence (msa empty), id A=target, B=VH, C=VL.
"""
import json, hashlib
from pathlib import Path

ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
TARGET = 'AFTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA'

def sha(s): return hashlib.sha256(s.encode()).hexdigest()

def yaml_for(name, vh, vl, role, note=''):
    return (f'# Boltz-2 input | task2 run_004 WF-1 | {name} | {role} {note}\n'
            'version: 1\nsequences:\n'
            f'  - protein:\n      id: A\n      sequence: "{TARGET}"\n      msa: empty\n'
            f'  - protein:\n      id: B\n      sequence: "{vh}"\n      msa: empty\n'
            f'  - protein:\n      id: C\n      sequence: "{vl}"\n      msa: empty\n')

def main():
    out = ROOT / 'execution/S04R'
    (out / 'cands').mkdir(parents=True, exist_ok=True)
    man = {'protocol': 'matched single-sequence Boltz-2 (msa empty), seed 37, recycling 3, sampling 200, '
                       'diffusion_samples 1, pdb + full PAE/PDE; one candidate per launch under shared GPU lock; '
                       'split entity convention A=target(115) B=VH(120) C=VL(107)',
           'target_seq_sha256': sha(TARGET), 'candidates': []}
    # parent control
    parent = None
    recs = json.load(open(ROOT / 'execution/S02R3/out/extraction_manifest.json'))['records']
    # authoritative parent sequences
    aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
              'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W',
              'TYR':'Y','VAL':'V'}
    seqs, seen = [], set()
    for l in open(ROOT / 'research/antigen_researcher/germinal_repo_main_pdbs_scfv.pdb'):
        if l.startswith('ATOM') and l[12:16].strip() == 'CA':
            key = l[22:27]
            if key in seen: continue
            seen.add(key)
            seqs.append(aa3to1.get(l[17:20].strip(), 'X'))
    full = ''.join(seqs)
    vh_p, vl_p = full[:120], full[135:]
    pc = yaml_for('parent_control', vh_p, vl_p, 'declared-negative-control', '(unedited study parent)')
    (out / 'cands' / 'parent_control.yaml').write_text(pc)
    man['candidates'].append({'name': 'parent_control', 'yaml': str((out / 'cands' / 'parent_control.yaml').relative_to(ROOT)),
                              'yaml_sha256': sha(pc), 'role': 'parent_control_declared_negative'})
    for r in recs:
        y = yaml_for(r['candidate_id'], r['vh'], r['vl'], 'candidate')
        p = out / 'cands' / f"{r['candidate_id']}.yaml"
        p.write_text(y)
        man['candidates'].append({'name': r['candidate_id'], 'yaml': str(p.relative_to(ROOT)),
                                  'yaml_sha256': sha(y), 'role': 'candidate'})
    (out / 'input_manifest.json').write_text(json.dumps(man, indent=2) + '\n')
    print('yamls written:', len(man['candidates']))

if __name__ == '__main__':
    main()
