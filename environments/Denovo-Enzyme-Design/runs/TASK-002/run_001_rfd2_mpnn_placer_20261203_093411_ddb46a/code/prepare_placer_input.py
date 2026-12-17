"""Build PLACER input for the des0 refined complex: designed protein + covalent XTI ligand.

Maps the designed sequence (des0) onto the generated backbone coordinates,
transfers the XTI ligand pose from the generated PDB (chain B) into the
designed protein frame (same coordinates as the backbone, since des0 was
designed on it), and prepares a residue_json for the custom XTI component
with an explicit SG-C4 bond via --bonds.

Task requirement: substrate-bound ensemble (50 samples), acyl-enzyme ensemble
prepared as the covalent cysteine modification with complete atom mappings.
This script prepares the input and definition; sampling is done by PLACER.
"""
from pathlib import Path
import json

B = Path('<ENV_ROOT>/results/task_002/run_20261203T105024Z/continuation_002')
OUT = Path(__file__).resolve().parent
PROD = B/'production_20261204T081000Z'
MPNN = B/'sequence_design_20261204T120000Z'

seq_line = [l for l in (MPNN/'mpnn_out/seqs/backbone_0-atomized-bb-True.fa').read_text().splitlines()]
des0 = None
for i, l in enumerate(seq_line):
    if l.startswith('>backbone_0-atomized-bb-True, id=0'):
        des0 = seq_line[i+1].strip()
assert des0 and len(des0) == 103, (des0, len(des0))

three = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS',
         'I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}

# residue mapping generated->designed numbering from the trb (hal indices):
# A92->1, A19->2, A20->3, A21->4, A55->5, A85->6 ... i.e. designable residues renumbered 1..103 in PDB order
# Parse generated backbone in order to establish full 1..103 hal-index -> design-index map
order = []
for l in (PROD/'backbone_0-atomized-bb-True.pdb').read_text().splitlines():
    if l.startswith('ATOM') and l[21] == 'A':
        key = int(l[22:26])
        if key not in order: order.append(key)
assert len(order) == 103, len(order)
hal2des = {h: i+1 for i, h in enumerate(order)}
# sanity: catalytic positions
assert des0[hal2des[19]-1] == 'S' and des0[hal2des[20]-1] == 'C' and des0[hal2des[21]-1] == 'W'
assert des0[hal2des[55]-1] == 'H' and des0[hal2des[85]-1] == 'N' and des0[hal2des[92]-1] == 'Q'

# Write designed protein PDB: take ATOM lines from generated backbone (which are
# correctly column-aligned), replace only resname and residue number in place,
# preserving all other columns exactly (PLACER parses strict PDB columns).
out_lines = []
serial = 0
for l in (PROD/'backbone_0-atomized-bb-True.pdb').read_text().splitlines():
    if l.startswith('ATOM') and l[21] == 'A':
        serial += 1
        h = int(l[22:26]); d = hal2des[h]
        resname = three[des0[d-1]]
        newline = l[:6] + f'{serial:5d} ' + l[12:17] + resname + l[20:22] + f'{d:4d}' + l[26:]
        out_lines.append(newline.rstrip())
# ligand: XTI chain B res 330 -> keep as is (HETATM + CONECT), rename chain to L
for l in (PROD/'backbone_0-atomized-bb-True.pdb').read_text().splitlines():
    if l.startswith('HETATM'):
        out_lines.append(l[:21] + 'L' + l[22:].rstrip())
ifile_lines = ['REMARK 300 TASK-002 des0 designed protein with XTI first tetrahedral intermediate'] + out_lines
# CONECT: copy from generated PDB, remap chain-independent serials are unchanged
for l in (PROD/'backbone_0-atomized-bb-True.pdb').read_text().splitlines():
    if l.startswith('CONECT'):
        ifile_lines.append(l.rstrip())
ifile_lines.append('END')
(OUT/'des0_xti_complex.pdb').write_text('\n'.join(ifile_lines)+'\n')

# ligand_file SDF: reuse the repaired tetrahedral intermediate SDF for XTI atom typing
import shutil
shutil.copy(B/'repair_20261204T075500Z/tetrahedral1_capped_repaired.sdf', OUT/'XTI.sdf')

print('wrote', OUT/'des0_xti_complex.pdb', len(ifile_lines), 'lines')
print('des0 length', len(des0))
print('catalytic design indices:', {r: hal2des[h] for h, r in [(19,'S'),(20,'C'),(21,'W'),(55,'H'),(85,'N'),(92,'Q')]})
