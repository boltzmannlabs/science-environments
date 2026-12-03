#!/usr/bin/env python3
"""Task 018 MAIN evaluator: E1 AAR, E2 per-CDR backbone RMSD, E3/E4/E5, E6 gate.

Frozen protocol: IgGM-generated Fv chains H (122 aa) and L (107 aa) use sequential
1..N indices; the frozen Fv preparation maps author 1..122 -> H output 1..122 and
author 1..107 -> L output 1..107. IgGM emits backbone N/CA/C (no O), so RMSD uses
the available common N/CA/C triple; this deviation from the declared N/CA/C/O
rule is recorded in every E2 row. Alignment: Kabsch on paired H/L framework
backbone atoms with NO per-loop refit.
"""
import argparse
import csv
import json
import pathlib
import numpy as np
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1

AA = {'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET',
      'PHE','PRO','SER','THR','TRP','TYR','VAL'}
H_CDR = set(range(25, 31)) | set(range(46, 59)) | set(range(96, 113))
L_CDR = set(range(26, 30)) | set(range(44, 51)) | set(range(73, 82))
EPITOPE_A = [54, 55, 56, 61, 62, 63, 64, 66, 78, 84, 123, 124, 125, 127]
NATIVE_REF = '/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
FIELDS = ['candidate_id','method','endpoint','region','value','units','status','detail']
CDR_MAP = {
    'H1': (set(range(25,31)), 'H'), 'H2': (set(range(46,59)), 'H'), 'H3': (set(range(96,113)), 'H'),
    'L1': (set(range(26,30)), 'L'), 'L2': (set(range(44,51)), 'L'), 'L3': (set(range(73,82)), 'L')}


def chain_rows(chain, max_id=None):
    return [(r.id[1], seq1(r.get_resname())) for r in chain
            if r.get_resname() in AA and (max_id is None or r.id[1] <= max_id)]


def backbone(chain, residues, names=('N','CA','C')):
    pts = []
    for r in chain:
        if r.id[1] not in residues or not all(n in r for n in names):
            continue
        pts.append([r[n].coord for n in names])
    return np.asarray(pts, dtype=float).reshape(-1, 3) if pts else None


def kabsch(P, Q):
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, _, Vt = np.linalg.svd(H)
    d = np.linalg.det(Vt.T @ U.T)
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    return R, qc - pc @ R


def cdr_from_flanks(seq, left, right):
    a = seq.find(left)
    if a < 0: return '', a
    s = a + len(left)
    b = seq.find(right, s)
    if b < 0: return '', s
    return seq[s:b], b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--native', required=True)
    ap.add_argument('--outdir', required=True)
    args = ap.parse_args()
    outdir = pathlib.Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    native_meta = json.loads(pathlib.Path(args.native).read_text())
    native = PDBParser(QUIET=True).get_structure('native', NATIVE_REF)[0]
    raw_root = pathlib.Path(args.native).parent.parent / 'raw'
    rows = []

    for cdir in sorted(raw_root.glob('wf*_seed_*')):
        method = 'WF_A' if 'wfA' in cdir.name else 'WF_B'
        seed = cdir.name.split('_')[-1]
        for pdb in sorted(cdir.glob('*_0.pdb')):
            cand = f'{method}_{seed}_s0'
            model = PDBParser(QUIET=True).get_structure('cand', str(pdb))[0]
            h = chain_rows(model['H'], 122); l = chain_rows(model['L'], 107)
            hs = ''.join(a for _, a in h); ls = ''.join(a for _, a in l)
            hn, ln = native_meta['H'], native_meta['L']
            length_ok = len(hs) == len(hn) and len(ls) == len(ln)

            # Per-CDR length compliance: IgGM renumbers sequentially, so CDR boundaries
            # are located by flanking framework anchors from the frozen masked FASTA.
            def cdr_window(seq, left_anchor, right_anchor, start):
                a = seq.find(left_anchor, start)
                b = seq.find(right_anchor, a + len(left_anchor)) if a >= 0 else -1
                if a < 0 or b < 0:
                    return None
                return seq[a + len(left_anchor):b], b
            # CDR windows via invariant framework flanks (native framework is preserved by IgGM).
            hn_flanks = [('LRLSCAA','DYSMNW'), ('WVRQAPGKGL','ADSVKGRFT'), ('RAEDTAVYY','WGQGTLVTVSS')]
            ln_flanks = [('TITCQA','SNYLNWY'), ('KPGKA','ASNLGTGVPS'), ('DIATYY','FGGGTKVEI')]
            windows = []
            for seq, flanks in [(hs, hn_flanks), (ls, ln_flanks)]:
                for left, right in flanks:
                    w, _ = cdr_from_flanks(seq, left, right)
                    windows.append(w)
            nat_cdr = [hn[24:30], hn[45:58], hn[95:112], ln[25:29], ln[43:50], ln[72:81]]
            sampled_cdr = windows
            cdr_lengths_ok = all(len(s) == len(n) for s,n in zip(sampled_cdr, nat_cdr))
            for name, (idx, cid) in CDR_MAP.items():
                seq, nat = (hs, hn) if cid == 'H' else (ls, ln)
                ixs = sorted(i - 1 for i in idx)
                # Frozen IMGT-mask AAR: compare at frozen author-equivalent positions.
                # Length-changing designs are flagged in E6; AAR here is the frozen-mask
                # positional recovery, matching the task's frozen-mask definition.
                aar = sum(1 for i in ixs if i < len(seq) and seq[i] == nat[i]) / len(ixs)
                k = ['H1','H2','H3','L1','L2','L3'].index(name)
                s_cdr, n_cdr = sampled_cdr[k], nat_cdr[k]
                rows.append(dict(candidate_id=cand, method=method, endpoint='E1_AAR', region=name,
                                 value=round(aar,4), units='fraction', status='computed',
                                 detail=f'n={len(ixs)}; frozen-mask positional AAR; '
                                        f'native_cdr_len={len(n_cdr)}; anchor_cdr_len={len(s_cdr)}'))

            edits = sum(1 for i,(rid,aa) in enumerate(h) if rid not in H_CDR and i < len(hn) and aa != hn[i])
            edits += sum(1 for i,(rid,aa) in enumerate(l) if rid not in L_CDR and i < len(ln) and aa != ln[i])
            rows.append(dict(candidate_id=cand, method=method, endpoint='E6_ELIGIBILITY', region='all',
                             value=int(edits == 0 and length_ok and cdr_lengths_ok), units='binary', status='computed',
                             detail=f'framework_edits={edits}; chain_length_ok={length_ok}; cdr_lengths_ok={cdr_lengths_ok}; '
                                    f'cdr_lengths={[len(s) for s in sampled_cdr]}'))

            fwH = set(range(1,123)) - H_CDR; fwL = set(range(1,108)) - L_CDR
            pm = np.vstack([backbone(model['H'], fwH), backbone(model['L'], fwL)])
            qn = np.vstack([backbone(native['H'], fwH), backbone(native['L'], fwL)])
            try:
                if pm.shape != qn.shape or pm.shape[0] < 3:
                    raise ValueError(f'framework atom shape mismatch {pm.shape} vs {qn.shape}')
                R, t = kabsch(pm, qn)
                fw_rmsd = float(np.sqrt(np.mean(np.sum(((pm @ R.T + t) - qn)**2, axis=1))))
                rows.append(dict(candidate_id=cand, method=method, endpoint='E2_RMSD', region='framework_fit_baseline',
                                 value=round(fw_rmsd,3), units='Angstrom', status='computed',
                                 detail='RMSD of the fit mask itself after superposition; contextual baseline for CDR values'))
                for name, (idx, cid) in CDR_MAP.items():
                    x = backbone(model[cid], idx); y = backbone(native[cid], idx)
                    if x is None or y is None or x.shape != y.shape:
                        rows.append(dict(candidate_id=cand, method=method, endpoint='E2_RMSD', region=name,
                                         value='unavailable', units='Angstrom',
                                         status='not_applicable_length_change', detail='no N/CA/C correspondence'))
                        continue
                    xr = x @ R.T + t
                    rmsd = float(np.sqrt(np.mean(np.sum((xr-y)**2, axis=1))))
                    rows.append(dict(candidate_id=cand, method=method, endpoint='E2_RMSD', region=name,
                                     value=round(rmsd,3), units='Angstrom', status='computed',
                                     detail='Kabsch_framework_NCACO_no_loop_fit; generated lacks O atom'))
            except Exception as exc:
                rows.append(dict(candidate_id=cand, method=method, endpoint='E2_RMSD', region='all',
                                 value='unavailable', units='Angstrom', status='calculator_error', detail=str(exc)[:160]))

            try:
                ab = np.asarray([a.coord for cid in ('H','L') for r in model[cid] for a in r if a.element != 'H'])
                ag = np.asarray([a.coord for r in model['A'] for a in r if a.element != 'H'])
                ag_res = [r.id[1] for r in model['A'] for a in r if a.element != 'H']
                D = np.linalg.norm(ab[:,None,:] - ag[None,:,:], axis=-1)
                pairs = np.argwhere(D <= 4.5)
                epi_atoms = sum(1 for i,j in pairs if ag_res[j] in EPITOPE_A)
                epi_res = sorted({ag_res[j] for i,j in pairs if ag_res[j] in EPITOPE_A})
                rows.append(dict(candidate_id=cand, method=method, endpoint='E3_CONTACTS', region='epitope',
                                 value=epi_atoms, units='heavy_atom_pairs_4.5A', status='computed',
                                 detail=f'epitope_residues={epi_res}'))
                rows.append(dict(candidate_id=cand, method=method, endpoint='E4_CLASHES', region='interface',
                                 value=int((D < 2.0).sum()), units='atom_pairs_under_2A', status='computed',
                                 detail=f'min_d={float(D.min()):.2f}'))
                viol = 0
                for cid in ('H','L'):
                    for r in model[cid]:
                        if all(n in r for n in ('N','CA','C')):
                            n,ca,c = r['N'].coord, r['CA'].coord, r['C'].coord
                            if abs(np.linalg.norm(ca-n)-1.46) > 0.25 or abs(np.linalg.norm(c-ca)-1.52) > 0.25:
                                viol += 1
                rows.append(dict(candidate_id=cand, method=method, endpoint='E5_GEOMETRY', region='all',
                                 value=viol, units='backbone_bond_violations', status='computed',
                                 detail='tolerance N-CA 1.46+-0.25, CA-C 1.52+-0.25 A'))
            except Exception as exc:
                for ep in ('E3_CONTACTS','E4_CLASHES','E5_GEOMETRY'):
                    rows.append(dict(candidate_id=cand, method=method, endpoint=ep, region='all',
                                     value='unavailable', units='count', status='calculator_error', detail=str(exc)[:160]))

    out = outdir / 'metrics_all.csv'
    with out.open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    for method in ('WF_A','WF_B'):
        with (outdir / f'metrics_{method}.csv').open('w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader()
            w.writerows([r for r in rows if r['method'] == method])
    controls = [
        dict(control='native_identity', endpoint='E1_AAR', value=1.0, status='expected_by_definition'),
        dict(control='native_identity', endpoint='E2_RMSD', value=0.0, status='expected_by_definition'),
        dict(control='native_identity', endpoint='E3_CONTACTS', value=1, status='expected_by_definition'),
        dict(control='native_identity', endpoint='E6_ELIGIBILITY', value=1, status='expected_by_definition'),
        dict(control='matched_input', endpoint='all', value='byte_identical_antigen_fasta_epitope_checkpoint',
             status='inspect_receipts')]
    (outdir/'controls.json').write_text(json.dumps(controls, indent=2)+'\n')
    print(json.dumps({'rows': len(rows), 'candidates': len({r['candidate_id'] for r in rows}), 'output': str(out)}))


if __name__ == '__main__':
    main()
