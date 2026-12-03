# Prepare agcdr sample1 as design input: H=VH 1-120, L=VL 1-107, A=antigen 1-115
src = 'agcdr_raw/extracted/generated_structures/generated_sample_1.pdb'
out = 'agcdr_sample1_design_input.pdb'
lines_out = []
seen = set()
for line in open(src):
    if line.startswith(('ATOM', 'HETATM')):
        ch = line[21]
        rs = int(line[22:26])
        if ch == 'A':  # VH, already 1-120
            nch, nrs = 'H', rs
        elif ch == 'B':  # VL 121-227 -> 1-107
            nch, nrs = 'L', rs - 120
        elif ch == 'C':  # antigen 228-342 -> 1-115
            nch, nrs = 'A', rs - 227
        else:
            continue
        key = (ch, rs, line[12:16], line[22:26].strip(), line[16])
        if key in seen: continue
        seen.add(key)
        lines_out.append(line[:21] + nch + f'{nrs:4d}' + line[26:].rstrip() + '\n')
    elif line.startswith('TER'):
        lines_out.append('TER\n')
    elif line.startswith('END'):
        continue
# dedupe by (chain, resseq, atom, altloc) properly: rebuild from scratch instead
aa3 = {}
import collections
residues = collections.OrderedDict()
for line in open(src):
    if line.startswith('ATOM'):
        ch = line[21]; rs = int(line[22:26])
        atom = line[12:16].strip(); alt = line[16]
        resn = line[17:20].strip()
        x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
        if ch == 'A': nch, nrs = 'H', rs
        elif ch == 'B': nch, nrs = 'L', rs - 120
        elif ch == 'C': nch, nrs = 'A', rs - 227
        else: continue
        key = (nch, nrs, resn)
        if key not in residues: residues[key] = []
        if atom in [a[0] for a in residues[key]]: continue
        residues[key].append((atom, alt, x, y, z))
out_lines = []
serial = 1
for (nch, nrs, resn), atoms in residues.items():
    for atom, alt, x, y, z in atoms:
        out_lines.append(f'ATOM  {serial:5d} {atom:>4s}{alt:1s}{resn:>3s} {nch:1s}{nrs:4d}    {x:8.3f}{y:8.3f}{z:8.3f}  1.00  0.00\n')
        serial += 1
    out_lines.append(f'TER   {serial:5d}      RES {nch:1s}{nrs:4d}\n'); serial += 1
out_lines.append('END\n')
open(out, 'w').writelines(out_lines)
print('wrote', out, len(out_lines), 'lines')
# verify
import sys
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein
st = parse_protein(out)
chains = {}
for key, r in st.items():
    ch, rs = key[0], key[1]
    chains.setdefault(ch, {})[rs] = r
print({c: (min(v), max(v), len(v)) for c, v in chains.items()})
