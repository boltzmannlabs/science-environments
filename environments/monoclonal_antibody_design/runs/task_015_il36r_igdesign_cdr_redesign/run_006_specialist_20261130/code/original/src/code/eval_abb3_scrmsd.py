#!/usr/bin/env python3
"""Task15-specific ABB2 structural-consistency evaluator.

Frozen amendment: research/amendment_E3_frozen.json.
- Predictor: ABodyBuilder2 rank-0 unrefined model (ImmuneBuilder, rl_structure env).
- Reference: experimental 6u6u.pdb, VH = first 119 resolved H-chain residues,
  VL = first 108 resolved L-chain residues.
- Atoms: backbone N, CA, C, O. Single Kabsch fit on VH+VL framework excluding
  VH CDRs (0-based 25-32/50-57/96-107) and VL 24-34/50-56/89-97 (1-based).
  Regions measured in the common frame without refit; units angstrom.
- Sequence echo: predicted VH/VL must match the submitted member exactly.
- Native control scored FIRST; gate against published ABB2 native row with the
  pre-frozen tolerance (per-CDR 0.50 A, Fv 0.30 A).
"""
import json, os, sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent   # code/ -> src/ -> phase root
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation')
from structural_metrics import superpose_all, regional_rmsds

T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
       'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
       'THR':'T','TRP':'W','TYR':'Y','VAL':'V','MSE':'M'}
BB = ('N','CA','C','O')
VH_CDR = [(25,32),(50,57),(96,107)]                 # 0-based inclusive
VL_CDR_1B = [(24,34),(50,56),(89,97)]               # 1-based inclusive (alignment exclusion)
REGIONS_0B = {'HCDR1':list(range(25,33)), 'HCDR2':list(range(50,58)),
              'HCDR3':list(range(96,108))}


def parse_backbone(path, chains=('H','L')):
    """Return {chain: {'seq':str, 'res':[{'aa':str,'atoms':{n:xyz}}]}} ordered by residue."""
    out = {}
    for line in Path(path).read_text().splitlines():
        if not line.startswith('ATOM') or line[21] not in chains:
            continue
        rn = line[17:20].strip()
        if rn not in T2O:
            continue
        ch = line[21]
        key = (int(line[22:26]), line[26].strip())
        atoms = {}
        d = out.setdefault(ch, {})
        r = d.setdefault(key, {'aa':T2O[rn], 'atoms':{}})
        name = line[12:16].strip()
        if name in BB:
            r['atoms'][name] = np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    result = {}
    for ch, residues in out.items():
        ordered = [residues[k] for k in sorted(residues)]
        result[ch] = {'seq':''.join(r['aa'] for r in ordered), 'res':ordered}
    return result


def atom_indices(residues, pos_list):
    """0-based positions -> backone atom indices in the flattened array."""
    return [4*i+j for i in pos_list for j in range(4)]


def flatten(residues, n_res):
    arr = [residues[i]['atoms'][a] for i in range(n_res) for a in BB]
    return np.asarray(arr, dtype=float)


def build_reference():
    p = parse_backbone(ROOT/'src/inputs/6u6u.pdb')
    vh, vl = p['H']['res'][:119], p['L']['res'][:108]
    return vh, vl


def score_member(pdb_path, member, ref_vh, ref_vl):
    pred = parse_backbone(pdb_path)
    got_vh, got_vl = pred['H'], pred['L']
    echo_vh = got_vh['seq'] == member['vh']
    echo_vl = got_vl['seq'] == member['vl']
    if not (echo_vh and echo_vl):
        return {'error':'sequence echo failed','vh_exact':echo_vh,'vl_exact':echo_vl,
                'got_vh':got_vh['seq'],'got_vl':got_vl['seq']}
    mh, ml = got_vh['res'][:119], got_vl['res'][:108]
    refseq_vh = ''.join(r['aa'] for r in ref_vh)
    refseq_vl = ''.join(r['aa'] for r in ref_vl)
    assert refseq_vh == member['vh'] if member['member_id']=='native_reference' else True
    mobile = np.vstack([flatten(mh,119), flatten(ml,108)])
    reference = np.vstack([flatten(ref_vh,119), flatten(ref_vl,108)])
    # fit set: framework only (exclude VH CDRs and VL CDRs)
    vh_fw = [i for i in range(119) if not any(a<=i<=b for a,b in VH_CDR)]
    # VL positions in prediction/reference numbering are 1..108; exclusion uses 1-based
    vl_fw = [i-1 for i in range(1,109) if not any(a<=i<=b for a,b in VL_CDR_1B)]
    fit_idx = atom_indices(mh,vh_fw) + [4*119+x for x in atom_indices(ml,vl_fw)]
    _, aligned = superpose_all(mobile, reference, fit_idx)
    regions = {'HCDR1':atom_indices(mh,REGIONS_0B['HCDR1']),
               'HCDR2':atom_indices(mh,REGIONS_0B['HCDR2']),
               'HCDR3':atom_indices(mh,REGIONS_0B['HCDR3'])}
    # union必须在same frame, no refit; Fv = all atoms
    rms = regional_rmsds(aligned, reference, regions, union_name='HCDR123')
    return {'vh_exact':True,'vl_exact':True,'scrmsd_A':{k:round(v,4) for k,v in rms.items()}}


def self_test():
    """Invariant: scoring the reference structure against itself gives ~0 on all regions."""
    ref_vh, ref_vl = build_reference()
    member = {'member_id':'reference','vh':''.join(r['aa'] for r in ref_vh),
              'vl':''.join(r['aa'] for r in ref_vl)}
    # save reference as a temp PDB-like structure in memory isn't possible with this API;
    # instead assert the coordinate helper gives identity on ref vs ref.
    arr = np.vstack([flatten(ref_vh,119),flatten(ref_vl,108)])
    fit = atom_indices(ref_vh,[i for i in range(119) if not any(a<=i<=b for a,b in VH_CDR)])
    _, aligned = superpose_all(arr,arr,fit)
    rms = regional_rmsds(aligned,arr,
        {'HCDR1':atom_indices(ref_vh,REGIONS_0B['HCDR1']),
         'HCDR2':atom_indices(ref_vh,REGIONS_0B['HCDR2']),
         'HCDR3':atom_indices(ref_vh,REGIONS_0B['HCDR3'])},union_name='HCDR123')
    assert all(v < 1e-6 for v in rms.values()), rms
    print('self_test PASS: reference-vs-identity scRMSD ~0 on all regions', {k:round(v,6) for k,v in rms.items()})
    return True


def main():
    self_test()
    amendment = json.load(open(ROOT/'research/amendment_E3_frozen.json'))
    panel = json.load(open(ROOT/'results/il36r_results/raw/alt_panel.json'))
    structs = ROOT/'raw/structures/abb3'
    ref_vh, ref_vl = build_reference()
    out = {'predictor':'ABB3 (ABodyBuilder3 onehot, plddt-loss checkpoint)','protocol':amendment['protocol'],
           'native_control':{},'candidates':{},'tolerance':amendment['native_control']['tolerance'],
           'published_row':amendment['native_control']['published_ABB2_row']}
    # NATIVE CONTROL FIRST
    refmember = panel[0]
    refpdb = structs/'native_reference.pdb'
    if not refpdb.exists():
        print('native control structure missing:',refpdb); sys.exit(2)
    native = score_member(refpdb, refmember, ref_vh, ref_vl)
    out['native_control'] = native
    if 'error' in native:
        print('native control ERROR',native); json.dump(out,open(ROOT/'results/il36r_results/raw/abb3_alt_scrmsd.json','w'),indent=2); sys.exit(3)
    tol = amendment['native_control']['tolerance']
    pub = amendment['native_control']['published_ABB3_row']
    deviations = {k:abs(native['scrmsd_A'][k]-pub[k]) for k in pub}
    gate = all(deviations[k] <= (tol['Fv_angstrom'] if k=='Fv' else tol['per_CDR_angstrom']) for k in pub)
    out['native_control']['deviations'] = deviations
    out['native_control']['gate_pass'] = gate
    print('native control',native['scrmsd_A'],'deviations',deviations,'GATE','PASS' if gate else 'FAIL')
    if not gate:
        print('native control gate FAIL -> candidates reported as within-run candidate-vs-local-control only; no paper-equivalence')
    for m in panel:
        if m['member_id']=='native_reference': continue
        pdb = structs/(m['member_id']+'.pdb')
        if not pdb.exists():
            out['candidates'][m['member_id']] = {'error':'structure missing'}
            continue
        out['candidates'][m['member_id']] = score_member(pdb,m,ref_vh,ref_vl)
        print(m['member_id'],out['candidates'][m['member_id']].get('scrmsd_A',out['candidates'][m['member_id']]))
    json.dump(out,open(ROOT/'results/il36r_results/raw/abb3_alt_scrmsd.json','w'),indent=2)
    print('wrote abb3_alt_scrmsd.json')


if __name__=='__main__':
    main()
