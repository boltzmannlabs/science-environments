"""Production backbone generation for TASK-002 using native RFdiffusion2.

Runs the actual denoising loop (sample()) — not just model setup — for the
repaired first-tetrahedral-intermediate motif. One design, deterministic
(seed 42 + offset), 200 denoising steps, length 103 (uniform draw from the
declared 95-185 range, campaign seed). GPU required. Output goes only to
this versioned production directory; no prior outputs are modified.
"""
from pathlib import Path
import os, sys, json, time, resource, hashlib

B = Path('<ENV_ROOT>/results/task_002/run_20261203T105024Z/continuation_002')
R = B/'tools/RFdiffusion2'
sys.path[:0] = [str(R), str(R/'rf2aa/SE3Transformer'), str(B/'tools/dgl_runtime/lib/python3.11/site-packages')]
OUT = Path(__file__).resolve().parent

from hydra import initialize_config_dir, compose
from omegaconf import OmegaConf
import torch, numpy as np
from rf_diffusion.run_inference import get_sampler
from rf_diffusion.import_pyrosetta import prepare_pyrosetta
from rf_diffusion import aa_model

REP = B/'repair_20261204T075500Z'
mask = json.loads((B.parent/'attempts/prepare/b57c9218298e4b8a9b3469eb8c50084d-executor/artifacts/atom_mask.json').read_text())
selectors = {}
for a in mask['fixed_atoms']:
    selectors.setdefault('A'+str(a['author_residue']), []).append(a['atom_name'])

with initialize_config_dir(config_dir=str(R/'rf_diffusion/config/inference'), version_base=None):
    conf = compose(config_name='aa')
conf.inference.ckpt_path = str(R/'rf_diffusion/model_weights/RFD_173.pt')
conf.inference.input_pdb = str(REP/'motif_tetrahedral1_repaired.pdb')
conf.inference.ligand = 'XTI'
conf.inference.num_designs = 1
conf.inference.seed_offset = 42
conf.inference.deterministic = True
conf.inference.contig_as_guidepost = True
conf.inference.guidepost_xyz_as_design_bb = [True]
conf.inference.idealize_sidechain_outputs = False
conf.inference.write_trb_indep = True
conf.inference.output_prefix = str(OUT/'backbone')
conf.diffuser.T = 200
length = int(np.random.default_rng(42).integers(95, 186))
assert length == 103, length
conf.contigmap.contigs = ['20,A19,20,A24-26,20,A159,20,A175,17']
conf.contigmap.length = '103-103'
conf.contigmap.contig_atoms = {k: ','.join(v) for k, v in selectors.items()}

OmegaConf.save(conf, str(OUT/'generation_requested.yaml'))

# Official origin token: the aa.yaml default transform stack uses
# CenterPostTransform with center_type 'all', which requires an ORI HETATM.
# Following the official mcsa.py preprocessing (move_ORI.center_pdb_on_atoms),
# the ORI is placed at the centroid of the specified contig_atoms (the fixed
# catalytic motif atoms). We compute that centroid from the repaired motif and
# emit a versioned input PDB containing the ORI token; the original repaired
# PDB is left untouched.
motif_pdb = REP/'motif_tetrahedral1_repaired.pdb'
centroid = np.zeros(3); n_cent = 0
for l in motif_pdb.read_text().splitlines():
    if l.startswith('ATOM') and l[16] in (' ', 'A'):
        key = ('A', int(l[22:26]), l[12:16].strip())
        sel = 'A'+str(key[1])
        if sel in selectors and key[2] in selectors[sel]:
            centroid += np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]); n_cent += 1
assert n_cent == 30, n_cent
centroid /= n_cent
ori_pdb = OUT/'motif_with_ORI.pdb'
lines = motif_pdb.read_text().splitlines()
max_serial = max(int(l[6:11]) for l in lines if l.startswith(('ATOM', 'HETATM')))
ori_line = (f'HETATM{max_serial+1:5d} ORI  ORI z   1    {centroid[0]:8.3f}{centroid[1]:8.3f}{centroid[2]:8.3f}'
            f'  0.00  0.00      z   OR  ')
# insert before first CONECT to keep HETATM block contiguous
first_conect = next(i for i, l in enumerate(lines) if l.startswith('CONECT'))
lines_out = lines[:first_conect] + [ori_line] + lines[first_conect:]
ori_pdb.write_text('\n'.join(lines_out)+'\n')
conf.inference.input_pdb = str(ori_pdb)
print('ORI token placed at motif centroid:', centroid.tolist(), flush=True)

start = time.monotonic()
prepare_pyrosetta(conf)
sampler = get_sampler(conf)
# Verify motif identity in production inputs
indep, meta = aa_model.make_indep(str(ori_pdb), 'XTI', return_metadata=True)
assert len(meta['covale_bonds']) == 1 and meta['covale_bonds'][0][0][1] == 'SG'
assert indep.length() == 24
print('model loaded; motif verified; device:', next(sampler.model.parameters()).device, flush=True)

from rf_diffusion.run_inference import sample
sample(sampler)

elapsed = time.monotonic()-start
cpu = resource.getrusage(resource.RUSAGE_SELF).ru_utime + resource.getrusage(resource.RUSAGE_SELF).ru_stime
files = sorted([str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file() and 'requested' not in p.name and 'record' not in p.name])
record = {
    'status': 'completed',
    'scope': 'actual RFdiffusion2 denoising (backbone generation); one design; length 103; seed 42+offset; 200 timesteps',
    'motif': str(REP/'motif_tetrahedral1_repaired.pdb'),
    'motif_sha256': hashlib.sha256((REP/'motif_tetrahedral1_repaired.pdb').read_bytes()).hexdigest(),
    'checkpoint_sha256': '590e126057f780afc1249d29545f0f90635562b1a3df5aff013afcfc39c3d3c3',
    'code_commit': 'd365cbf4db3958814a9f8e4f6f94fa309dfebc2b',
    'length': length,
    'num_designs': 1,
    'timesteps': 200,
    'generated_files': files,
    'n_backbone_outputs': sum(1 for f in files if f.endswith('.pdb')),
    'elapsed_seconds': elapsed,
    'cpu_core_seconds': cpu,
    'peak_cuda_bytes': torch.cuda.max_memory_allocated(),
    'claim_limits': ['Backbone generation only; no sequence design or activity claim.',
                     'Conditioned on the repaired engineered intermediate hypothesis, not validated catalysis.'],
}
(OUT/'generation_record.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps({k: record[k] for k in ('status', 'n_backbone_outputs', 'generated_files', 'elapsed_seconds', 'peak_cuda_bytes')}, indent=1))
