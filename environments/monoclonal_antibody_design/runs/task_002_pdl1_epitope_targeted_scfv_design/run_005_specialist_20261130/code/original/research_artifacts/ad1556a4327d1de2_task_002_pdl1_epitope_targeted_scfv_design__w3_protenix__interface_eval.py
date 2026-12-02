#!/usr/bin/env python3
"""W3.3 interface eval: matched protocol to W1.4 (same epitope, same contact rules).

For each Protenix-converted PDB (chains: A=PD-L1 115aa, B=scFv 242aa):
- epitope hotspot coverage (heavy-atom <5A to scFv) over {37,39,41,96,98}
- interface H-bonds (donor/acceptor heavy atoms <3.5A, crude)
- clashes (nonbonded heavy-atom pairs <2.2A across interface)
Outputs w3_protenix/interface_metrics.json + CSV.
"""
import json, csv, glob, os
import numpy as np

three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
EPI = [37, 39, 41, 96, 98]
root = '/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design'

def parse(f):
    ag, ab = [], []
    for line in open(f):
        if not line.startswith('ATOM'):
            continue
        ch = line[21]
        atom = line[12:16].strip()
        el = line[76:78].strip() if len(line) > 77 else atom[0]
        rec = (ch, int(line[22:26]), line[17:20].strip(), atom, el,
               float(line[30:38]), float(line[38:46]), float(line[46:54]))
        if ch == 'A':
            ag.append(rec)
        elif ch == 'B':
            ab.append(rec)
    return ag, ab

results = {}
for f in sorted(glob.glob(f'{root}/w3_protenix/structures_*.pdb')):
    name = os.path.basename(f).replace('structures_', '').replace('.pdb', '')
    ag, ab = parse(f)
    ax = np.array([[r[5], r[6], r[7]] for r in ag])
    bx = np.array([[r[5], r[6], r[7]] for r in ab])
    # heavy atoms only
    a_idx = [i for i, r in enumerate(ag) if not r[3].startswith('H')]
    b_idx = [i for i, r in enumerate(ab) if not r[3].startswith('H')]
    D = np.sqrt(((ax[a_idx][:, None, :] - bx[b_idx][None, :, :]) ** 2).sum(-1))
    A = [ag[i] for i in a_idx]; B = [ab[i] for i in b_idx]
    # hotspot coverage
    cov = set()
    for k, r in enumerate(A):
        if r[1] in EPI and D[k].min() < 5.0:
            cov.add(r[1])
    # clashes
    clashes = int((D < 2.2).sum())
    # H-bonds: N/O donors/acceptors <3.5A
    hb = 0
    for k in range(D.shape[0]):
        for j in np.where(D[k] < 3.5)[0]:
            e1, e2 = A[k][4], B[j][4]
            if e1 in ('N', 'O') and e2 in ('N', 'O'):
                hb += 1
    contacts = int((D < 5.0).sum())
    conf = json.load(open(f'{root}/w3_protenix/raw/{name}/seed_42/predictions/{name}_summary_confidence_sample_0.json'))
    results[name] = {
        'hotspots_covered': sorted(cov), 'n_hotspots': len(cov),
        'hbonds_cross': hb, 'clashes_lt2.2A': clashes, 'contacts_lt5A': contacts,
        'plddt': round(conf['plddt'], 2), 'ptm': round(conf['ptm'], 4),
        'iptm': round(conf['iptm'], 4), 'ranking_score': round(conf['ranking_score'], 4),
        'protocol': 'protenix-v2 local, seed 42, 1 sample, use_msa=False, cycle 4, step 60, bf16',
    }
    print(name, results[name])

json.dump(results, open(f'{root}/w3_protenix/interface_metrics.json', 'w'), indent=1)
with open(f'{root}/w3_protenix/interface_metrics.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate', 'iptm', 'ptm', 'plddt', 'n_hotspots', 'hotspots', 'hbonds', 'clashes', 'contacts'])
    for k, v in results.items():
        w.writerow([k, v['iptm'], v['ptm'], v['plddt'], v['n_hotspots'],
                    '|'.join(map(str, v['hotspots_covered'])), v['hbonds_cross'], v['clashes_lt2.2A'], v['contacts_lt5A']])
print('saved interface_metrics.{json,csv}')
