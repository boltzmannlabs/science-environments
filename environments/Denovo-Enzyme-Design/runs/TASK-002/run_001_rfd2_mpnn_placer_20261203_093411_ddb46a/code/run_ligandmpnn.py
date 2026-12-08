"""LigandMPNN sequence design on the generated TASK-002 backbone.

Stage 2 of the pipeline. Uses the official fused_mpnn runner from the
RFdiffusion2 repo with the official s25_r010_t300_p weights. Fixes the six
catalytic motif residues (from the .trb contig mapping). 2 sequences requested
(scope: 1 backbone x 2 initial sequences). Ligand-aware, packs side chains,
zero-indexed. GPU available but CPU mode is standard for fused_mpnn.
Output only in this versioned directory.
"""
from pathlib import Path
import sys, os, json, subprocess, time, hashlib

B = Path('<ENV_ROOT>/results/task_002/run_20261203T105024Z/continuation_002')
R = B/'tools/RFdiffusion2'
PROD = B/'production_20261204T081000Z'
OUT = Path(__file__).resolve().parent

# 1. Parse the generated PDB with the official parser (fix motif residues from trb)
parse_script = R/'rf_diffusion/benchmark/util/parse_multiple_chains_v2.py'
input_list = OUT/'parse_input.list'
input_list.write_text(str(PROD/'backbone_0-atomized-bb-True.pdb')+'\n')

cmd_parse = [str(B/'.venv_rfd2/bin/python'), str(parse_script),
             '--input_files', str(input_list),
             '--datadir', str(PROD),
             '--output_parsed', str(OUT/'pdbs_parsed.jsonl'),
             '--output_fixed_pos', str(OUT/'pdbs_position_fixed.jsonl')]
env_parse = dict(os.environ)
env_parse['PYTHONPATH'] = f"{R}:{R/'rf2aa/SE3Transformer'}"
t0 = time.monotonic()
res = subprocess.run(cmd_parse, capture_output=True, text=True, timeout=600, env=env_parse)
print('parse exit', res.returncode)
if res.returncode != 0:
    print(res.stdout[-2000:]); print(res.stderr[-2000:]); raise SystemExit(1)

# 2. Run fused_mpnn LigandMPNN
mpnn_script = R/'fused_mpnn/run.py'
weights = R/'rf_diffusion/third_party_model_weights/ligand_mpnn/s25_r010_t300_p.pt'
cmd_mpnn = [str(B/'.venv_rfd2/bin/python'), str(mpnn_script),
            '--pdb_path_multi', str(OUT/'pdbs_position_fixed.jsonl'),
            '--fixed_residues_multi', str(OUT/'pdbs_position_fixed.jsonl'),
            '--model_type', 'ligand_mpnn',
            '--pack_side_chains', '1',
            '--out_folder', str(OUT/'mpnn_out'),
            '--temperature', '0.1',
            '--batch_size', '2',
            '--ligand_mpnn_use_side_chain_context', '1',
            '--zero_indexed', '1',
            '--packed_suffix', '',
            '--repack_everything', '0',
            '--force_hetatm', '1',
            '--checkpoint_ligand_mpnn', str(weights)]
env = dict(os.environ)
env['PYTHONPATH'] = f"{R}:{R/'rf2aa/SE3Transformer'}"
res2 = subprocess.run(cmd_mpnn, capture_output=True, text=True, timeout=3600, cwd=str(OUT), env=env)
print('mpnn exit', res2.returncode)
if res2.returncode != 0:
    print(res2.stdout[-3000:]); print(res2.stderr[-3000:]); raise SystemExit(1)
print(res2.stdout[-3000:])

elapsed = time.monotonic()-t0
# 3. Collect outputs
fa_files = sorted((OUT/'mpnn_out').rglob('*.fa')) if (OUT/'mpnn_out').exists() else []
pdb_files = sorted((OUT/'mpnn_out').rglob('*.pdb'))
seqs = []
for fa in fa_files:
    lines = fa.read_text().splitlines()
    header = lines[0]
    seq = ''.join(l for l in lines[1:] if not l.startswith('>'))
    seqs.append({'file': str(fa.relative_to(OUT)), 'header': header, 'sequence': seq, 'length': len(seq)})

record = {
    'status': 'completed',
    'scope': 'LigandMPNN sequence design on generated backbone; 2 sequences; catalytic residues fixed',
    'backbone': str(PROD/'backbone_0-atomized-bb-True.pdb'),
    'fixed_positions': 'six catalytic motif residues from trb contig mapping (A92 GLN, A19 SER, A20 CYS, A21 TRP, A55 HIS, A85 ASN)',
    'weights': 'official s25_r010_t300_p.pt',
    'n_sequences': len(seqs),
    'sequences': seqs,
    'packed_structures': [str(p.relative_to(OUT)) for p in pdb_files],
    'elapsed_seconds': elapsed,
    'claim_limits': ['Sequence design only; no folding or activity claim.'],
}
(OUT/'mpnn_record.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps({'n_sequences': len(seqs), 'elapsed': round(elapsed, 1), 'packed_pdbs': len(pdb_files)}, indent=1))
for s in seqs:
    print(s['header'], s['length'])
