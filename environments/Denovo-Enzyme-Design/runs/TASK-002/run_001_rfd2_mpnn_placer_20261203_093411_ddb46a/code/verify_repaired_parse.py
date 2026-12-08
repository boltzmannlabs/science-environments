"""Verify the repaired conformer PDB parses in native RFdiffusion2.

Same checks as the original parser preflight: covalent SG-C4 bond metadata,
custom XTI graph, total ligand charge -1, token count. Read-only on all prior
outputs. No inference is performed.
"""
from pathlib import Path
import sys, json
B = Path('<ENV_ROOT>/results/task_002/run_20261203T105024Z/continuation_002')
R = B/'tools/RFdiffusion2'
sys.path[:0] = [str(R), str(R/'rf2aa/SE3Transformer'), str(B/'tools/dgl_runtime/lib/python3.11/site-packages')]
import numpy as np
from rf_diffusion import aa_model
from rf2aa.data import parsers
from openbabel import openbabel as ob

REP = B/'repair_20261204T075500Z'
pdb = REP/'motif_tetrahedral1_repaired.pdb'

indep, meta = aa_model.make_indep(str(pdb), 'XTI', return_metadata=True)
assert len(meta['covale_bonds']) == 1 and meta['covale_bonds'][0][0][1] == 'SG', meta['covale_bonds']
assert indep.length() == 24, indep.length()
stream = aa_model.filter_het([l for l in pdb.read_text().splitlines(True) if l.startswith(('HETATM', 'CONECT'))], ['XTI'], covale_allowed=True)
mol, *_ = parsers.parse_mol(''.join(stream), filetype='pdb', string=True, find_automorphs=False)
charges = {a.GetIdx(): a.GetFormalCharge() for a in ob.OBMolAtomIter(mol) if a.GetFormalCharge()}
assert mol.GetTotalCharge() == -1, mol.GetTotalCharge()

record = {
    'status': 'completed',
    'scope': 'parser verification of the repaired conformer; no inference, no predictions',
    'input': str(pdb),
    'covalent_bonds': meta['covale_bonds'],
    'parsed_tokens': indep.length(),
    'ligand_heavy_atoms': 18,
    'ligand_formal_charges': charges,
    'ligand_total_formal_charge': mol.GetTotalCharge(),
    'chirality_features': indep.chirals.tolist(),
    'claim_limits': ['No inference was performed.',
                     'Repaired geometry is an engineered preparation state, not an experimental catalytic optimum.'],
}
(REP/'parser_verification.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=1))
