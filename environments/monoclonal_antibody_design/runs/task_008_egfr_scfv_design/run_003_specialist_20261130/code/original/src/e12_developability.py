#!/usr/bin/env python3
"""Task 008 E12 developability endpoint — matched sequence-liability profile.

MAIN executes this under the SAME contract as the accepted run_001 screening
code (code/pep_calc.py and code/parse_screen.py):
  - whole scFv construct VH(1-119) + (G4S)3 linker(120-134) + VL(135-241)
  - pI and MW via Biopython peptides.Peptide (identical to run_001 pep_calc.py)
  - N-X-S/T N-linked glycosylation sequons with the same scan as parse_screen.py
  - noncanonical cysteines vs the run_001 canonical set [22,95,157,222]

The true reference is taken from the accepted run_002 files, the same construct
used for every accepted Boltz2/ESMFold/ProteinMPNN model. All seven sequences
are processed by this one code path, so the comparator is matched.

These are computational sequence-liability ESTIMATES, not experimental
developability, stability, aggregation or immunogenicity measurements.
"""
import json, sys
from pathlib import Path
from peptides import Peptide

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
RUN2 = ENV / 'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
RUN1 = ENV / 'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
CANON_CYS = json.load(open(
    ENV / 'src/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/shared/reference.json'
))['canonical_cys_scfv']
IDS = ['s02', 's06', 's08', 's14', 's15', 's18']


def fasta(path):
    d, cur = {}, None
    for line in open(path):
        line = line.strip()
        if line.startswith('>'):
            cur = line[1:].strip()
            d[cur] = ''
        elif cur:
            d[cur] += line
    return d


def nxst(seq):
    return sorted(i + 1 for i in range(len(seq) - 2)
                  if seq[i] == 'N' and seq[i + 1] != 'P' and seq[i + 2] in 'ST')


def profile(seq):
    p = Peptide(seq)
    sequons = nxst(seq)
    cys = [i + 1 for i, a in enumerate(seq) if a == 'C']
    noncanon = [c for c in cys if c not in CANON_CYS]
    return {
        'length': len(seq),
        'pI': round(p.isoelectric_point(), 10),
        'MW_da': round(p.molecular_weight(), 8),
        'n_glycosylation_sequons_NXST': len(sequons),
        'glycosylation_sequon_positions': sequons,
        'n_noncanonical_cysteines': len(noncanon),
        'noncanonical_cysteine_positions': noncanon,
    }


def main():
    f2 = fasta(RUN2 / 'sequences.fasta')
    ref = f2['reference_cetuximab_scFv']
    assert len(ref) == 241 and ref[119:134] == 'GGGGSGGGGSGGGGS'
    seqs = {'reference': ref}
    for sid in IDS:
        seq = f2[f'cet_008_r1_{sid}']
        assert len(seq) == 241
        seqs[sid] = seq
    out = {
        'endpoint': 'E12_developability',
        'scope': 'whole scFv sequence-liability estimate (pI, MW, N-glycosylation sequons, noncanonical cysteines)',
        'contract': 'same code path as accepted run_001 code/pep_calc.py + code/parse_screen.py; Biopython peptides.Peptide; whole 241-residue scFv; identical for reference and candidates',
        'units': {'pI': 'pH', 'MW_da': 'Da', 'counts': 'number of motifs/residues', 'positions': '1-based scFv numbering'},
        'canonical_cysteines_scfv': CANON_CYS,
        'interpretation_limit': 'computational sequence-liability estimates only; not experimental developability, stability, aggregation or immunogenicity',
        'profiles': {name: profile(seq) for name, seq in seqs.items()},
        'matched_differences_vs_reference': {},
    }
    refp = out['profiles']['reference']
    for sid in IDS:
        p = out['profiles'][sid]
        out['matched_differences_vs_reference'][sid] = {
            'delta_pI': round(p['pI'] - refp['pI'], 10),
            'delta_MW_da': round(p['MW_da'] - refp['MW_da'], 8),
            'delta_n_glycosylation_sequons': p['n_glycosylation_sequons_NXST'] - refp['n_glycosylation_sequons_NXST'],
            'delta_n_noncanonical_cysteines': p['n_noncanonical_cysteines'] - refp['n_noncanonical_cysteines'],
        }
    target = Path(sys.argv[1])
    target.parent.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(target, 'w'), indent=2)
    print('E12 written to', target)
    for name, p in out['profiles'].items():
        print(name, 'pI=', p['pI'], 'MW=', p['MW_da'], 'NXST=', p['n_glycosylation_sequons_NXST'], 'noncanonCys=', p['n_noncanonical_cysteines'])


if __name__ == '__main__':
    main()
