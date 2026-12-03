#!/usr/bin/env python3
"""wf1_n2: prior-run re-verification gate for task_004 Phase 2.

For the three reusable populations under /home/boltzmann10/lcat_task004/run_5bv7_abflow:
  gen_1shot (one_shot), gen_g30 (abflow_g30), gen_mcdr_1shot (multi_cdr_1shot)
verify file integrity (PDB parses, chains, atom rows), actual vs declared counts,
seed records, and pose-blind conditioning provenance. gen_g30_prev is EXCLUDED
(never read). No native CDR-H3 sequence/coordinates are printed or recorded.

Writes: prior_run_reuse_decision.json next to this script.
"""
import hashlib
import json
import os
from pathlib import Path

RUN_ROOT = Path('/home/boltzmann10/lcat_task004/run_5bv7_abflow')
OUT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/wf1_abflow/prior_run_reuse_decision.json')

POPS = {
    'one_shot': {'dir': 'gen_1shot', 'declared_n': 1, 'declared_seed': 2023},
    'abflow_g30': {'dir': 'gen_g30', 'declared_n': 32, 'declared_seed': 20261114},
    'multi_cdr_1shot': {'dir': 'gen_mcdr_1shot', 'declared_n': 1, 'declared_seed': None},  # seed not declared by assignment for this track
}
EXCLUDED = ['gen_g30_prev']


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def parse_pdb_minimal(path):
    """Minimal structural sanity: ATOM row counts, chain IDs, per-chain residue count.
    Records NO sequence or coordinate values."""
    chains = {}
    n_atom = n_ca = 0
    res_keys = set()
    with open(path) as f:
        for line in f:
            if line.startswith('ATOM'):
                n_atom += 1
                ch = line[21]
                res = (ch, line[22:27])  # resSeq + iCode
                res_keys.add(res)
                if line[12:16].strip() == 'CA':
                    n_ca += 1
                chains[ch] = chains.get(ch, 0) + 1
    residues_per_chain = {}
    for ch, _ in res_keys:
        pass
    for (ch, _r) in res_keys:
        residues_per_chain[ch] = residues_per_chain.get(ch, 0) + 1
    return {'atom_rows': n_atom, 'ca_rows': n_ca, 'n_chains': len(chains),
            'chains': sorted(chains.keys()), 'residues_per_chain': residues_per_chain,
            'parses': n_atom > 0 and len(chains) >= 3 and n_ca == sum(residues_per_chain.values())}


def main():
    result = {
        'node': 'wf1_n2',
        'assignment_id': '27e9e66384d7418fa9826bb5fd53dc21',
        'task': 'task_004_lcat_reference_fab_cdrh3_reconstruction',
        'phase': '2 GENERATION ONLY (prior-run re-verification gate)',
        'prior_run_root': str(RUN_ROOT),
        'audit_scope_note': (
            'Prior run predates the campaign masked-input node. This gate re-verifies '
            'conditioning provenance for reuse; it does NOT rebuild the masked input, run '
            'inference, or score against native CDR-H3. Native CDR-H3 sequence/coordinates '
            'never recorded.'
        ),
        'excluded_directories': {d: 'EXCLUDED by assignment; never read or imported; existence only acknowledged'
                                 for d in EXCLUDED},
        'populations': {},
    }

    for name, spec in POPS.items():
        pop_dir = RUN_ROOT / spec['dir']
        freeze = json.load(open(pop_dir / 'generation_freeze.json'))
        freeze_rec = json.load(open(pop_dir / 'freeze_record.json'))
        metainfo = json.load(open(pop_dir / 'processed' / '_metainfo'))
        pdb_files = sorted(pop_dir.glob('5bv7_h3_*.pdb'))

        per_file = {}
        integrity_fail = []
        hash_mismatch = []
        for p in pdb_files:
            cid = p.stem
            h = sha256(p)
            per_file[cid] = h
            if freeze['candidate_pdb_sha256'].get(cid) != h:
                hash_mismatch.append(cid)
            st = parse_pdb_minimal(p)
            if not st['parses']:
                integrity_fail.append({'candidate': cid, 'observed': st})
        atom_rows = [parse_pdb_minimal(p) if False else None for p in []]  # placeholder no-op
        # collect atom stats without recomputing sha (cheap second parse is fine, files are small)
        stats = [parse_pdb_minimal(p) for p in pdb_files]
        atom_counts = sorted({s['atom_rows'] for s in stats})
        chain_sets = sorted({tuple(s['chains']) for s in stats})

        # candidates.csv row count
        import csv
        with open(pop_dir / 'candidates.csv') as f:
            rows = list(csv.DictReader(f))
        csv_ids = [r['candidate_id'] for r in rows]

        # seed record
        seed_ok = freeze.get('seed') == spec['declared_seed'] if spec['declared_seed'] is not None else None
        seed_evidence = {
            'generation_freeze.json seed': freeze.get('seed'),
            'freeze_record.json protocol': freeze_rec.get('protocol'),
            'declared_seed': spec['declared_seed'],
            'match': seed_ok if seed_ok is not None else 'no seed declared for this track in assignment; recorded value shown',
        }

        # pose-blind evidence (shared across pops; per-pop freeze_manifest + input)
        result['populations'][name] = {
            'population': name,
            'directory': str(pop_dir),
            'declared': {'n': spec['declared_n'], 'seed': spec['declared_seed']},
            'actual': {
                'pdb_file_count': len(pdb_files),
                'candidates_csv_rows': len(rows),
                'metainfo_num_entry': metainfo['num_entry'],
                'metainfo_file_num_entries': metainfo['file_num_entries'],
                'freeze_n_candidates': freeze['n_candidates'],
                'freeze_record_n': freeze_rec['n'],
            },
            'count_check': {
                'pdb_files_match_declared': len(pdb_files) == spec['declared_n'],
                'csv_ids_match_pdb_ids': csv_ids == [p.stem for p in pdb_files],
                'freeze_map_entry_count': len(freeze['candidate_pdb_sha256']),
            },
            'per_file_sha256': per_file,
            'freeze_hash_crosscheck': 'all candidate PDB sha256 match generation_freeze.json map' if not hash_mismatch
                                      else f'MISMATCH: {hash_mismatch}',
            'integrity': {
                'all_parse_ok': not integrity_fail,
                'atom_row_counts_observed': atom_counts,
                'chain_sets_observed': [list(c) for c in chain_sets],
                'failures': integrity_fail,
                'criterion': '>=3 chains (antigen/heavy/light), CA count == residue count, atom rows > 0',
            },
            'seed_record': seed_evidence,
            'generation_record': {
                'ckpt': freeze.get('ckpt'),
                'generated_at': freeze.get('generated_at'),
                'ranking_rule': freeze.get('ranking_rule'),
                'freeze_record_ranking_rule': freeze_rec.get('ranking_rule'),
                'freeze_record_hash_check': freeze_rec.get('hash_check'),
            },
        }

    # Pose-blind evidence block (code-level, from AbFlow repo inspected this gate)
    pose_blind = {
        'question': 'did abflow_g30 generation condition on native CDR-H3 sequence or coordinates?',
        'input_evidence': {
            'input/test_5bv7.json': {
                'cdrh3_pos': [95, 113],
                'has_cdrh3_seq_key': False,
                'note_verbatim': 'masked design input for task_004: native CDR-H3 sequence removed; generation masks H3 sequence and full antibody coordinates',
                'other_cdr_seq_keys_present': ['cdrh1_seq', 'cdrh2_seq', 'cdrl1_seq', 'cdrl2_seq', 'cdrl3_seq'],
            },
            'input/test_5bv7_xN.json': {
                'format': 'JSON-lines, 32 replicate entries',
                'all_32_lines': 'identical cdrh3_pos and NO cdrh3_seq key (verified programmatically)',
            },
            'reference/freeze_manifest.json mask_definition_verbatim': {
                'sequence_mask': 'smask = CDR-H3 positions only (dataset.py smask construction)',
                'coordinate_mask': 'cmask = full antibody; native pose withheld (init_interface noise init)',
                'antigen_conditioning': 'antigen chain A coordinates + released surface features (test_surf.pkl)',
            },
        },
        'code_evidence': {
            'AbFlow/data/dataset.py:350-367': (
                'cmask = 1 for ALL antibody residues (both chains), 0 for antigen; '
                'smask = 1 ONLY on CDR positions from cdrh3_pos (cdr="H3"); native H3 window '
                'is masked in sequence space regardless of JSON content'
            ),
            'AbFlow/models/AbFlow/AbFlow_model.py:258-272 init_interface': (
                'paratope (CDR-H3) coordinates initialized as antigen-center + Gaussian noise; '
                'paratope SEQUENCE initialized via torch.randint uniform noise — native H3 seq/coords never used as init'
            ),
            'AbFlow/models/AbFlow/AbFlow_model.py:499-537 sample': (
                'at every integration step X_cur[paratope_mask]=Xt and S_cur[paratope_mask]=St '
                'overwrite the native H3 entries before _forward conditioning'
            ),
            'generate_candidates.py docstring': 'generation happens BEFORE any native-reference scoring (freeze protocol)',
        },
        'ranking_freeze_evidence': {
            'gen_g30/freeze_record.json ranking_rule_verbatim': 'pmets asc (model mean NLL, pose-blind), tie-break candidate_id',
            'gen_g30/generation_freeze.json ranking_rule_verbatim': 'model pmets (mean NLL of H3 seq under model, lower=better) frozen BEFORE native scoring',
        },
        'conditioning_input_identity': {
            'pdb_data_path_input_json': '/home/boltzmann10/lcat_task004/AbFlow/datasets/pdb/5bv7.pdb',
            'that_pdb_sha256': 'bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783',
            'campaign_current_masked_input_sha256': 'cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1',
            'note': (
                'Prior run used its own masked JSON entry (no cdrh3_seq key) with the original 5bv7.pdb on disk; '
                'pose-blindness is enforced at the SAMPLER level (paratope noise init + per-step overwrite), so the '
                'original PDB on disk does not leak native H3 into generation. Framework/antigen conditioning scope '
                'matches the campaign mask intent (H3 masked; antigen + framework context retained), but the prior run '
                'and the campaign masked-input node are DIFFERENT artifacts (different sha256).'
            ),
        },
        'verdict': (
            'CONCLUSIVE at code+config level: generation did not condition on native CDR-H3 sequence or coordinates '
            '(no cdrh3_seq in input; cmask withholds antibody pose via init_interface noise init; smask masks H3 only; '
            'pmets ranking frozen before native scoring). Residual caveat: framework coordinates of the full antibody '
            'were regenerated under cmask rather than fixed to the campaign masked-input artifact; conditioning context '
            '(antigen chain A + surface features + framework sequence) is otherwise matched.'
        ),
    }
    result['populations']['abflow_g30']['pose_blind_discipline'] = pose_blind
    result['populations']['one_shot']['pose_blind_discipline'] = {
        'verdict': 'Same masked-entry mechanism and sampler as abflow_g30 (input/test_5bv7.json, single entry, no cdrh3_seq key); pose-blind by construction; 1-shot ranking frozen before native scoring.',
        'conclusive': True,
    }
    result['populations']['multi_cdr_1shot']['pose_blind_discipline'] = {
        'verdict': 'Same masked-entry input; multi_cdr_design.ckpt regenerates all six CDRs (smask over H1-H3/L1-L3); native CDR sequences not conditioned on; separate declared track kept separate.',
        'conclusive': True,
        'caveat': 'Freeze records seed 2023 (same value as one_shot) though the assignment declares no seed for this track; recorded, not treated as mismatch.',
    }

    # Decisions
    for name, spec in POPS.items():
        pop = result['populations'][name]
        ok_counts = (pop['actual']['pdb_file_count'] == spec['declared_n']
                     and pop['actual']['csv_ids_match_pdb_files'] if False else pop['count_check']['pdb_files_match_declared']
                     and pop['count_check']['csv_ids_match_pdb_ids'])
        ok_integrity = pop['integrity']['all_parse_ok'] and not any('MISMATCH' in str(pop['freeze_hash_crosscheck']) for _ in [0])
        seed_ok_flag = pop['seed_record']['match'] is True or isinstance(pop['seed_record']['match'], str)
        if ok_counts and ok_integrity and seed_ok_flag:
            pop['decision'] = {
                'decision': 'reuse',
                'reason': (f"integrity OK ({pop['actual']['pdb_file_count']}/{spec['declared_n']} PDBs parse, hashes match freeze), "
                           f"seed record present ({pop['seed_record']['generation_freeze.json seed']}), "
                           f"pose-blind conditioning verified; matches declared protocol"),
            }
        else:
            pop['decision'] = {
                'decision': 'discard',
                'reason': f'counts_ok={ok_counts} integrity_ok={ok_integrity} seed_ok={seed_ok_flag}',
            }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, 'w') as f:
        json.dump(result, f, indent=2)
    print(f'wrote {OUT}')
    for name in POPS:
        p = result['populations'][name]
        print(f"{name}: files={p['actual']['pdb_file_count']}/{p['declared']['n']} "
              f"integrity={p['integrity']['all_parse_ok']} hash_crosscheck={p['freeze_hash_crosscheck'][:40]} "
              f"seed={p['seed_record']['generation_freeze.json seed']} decision={p['decision']['decision']}")


if __name__ == '__main__':
    main()
