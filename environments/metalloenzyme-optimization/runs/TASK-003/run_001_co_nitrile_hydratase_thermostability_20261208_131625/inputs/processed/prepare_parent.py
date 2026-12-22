"""TASK-003 parent preparation: identity mapping, assembly cleanup, Co-site analysis."""
import json, os, hashlib, sys
import numpy as np
from Bio.PDB import MMCIFParser, PDBIO, Select
from Bio.SeqUtils import seq1

RUN = os.environ['RUN']
RAW = RUN + '/inputs/raw'
PROC = RUN + '/inputs/processed'

p = MMCIFParser(QUIET=True)
s = p.get_structure('1IRE', RAW + '/1IRE_assembly1.cif')
model = s[0]

# --- 1. chain mapping and sequence extraction ---
def chain_seq(chain):
    res = [r for r in chain if r.id[0] == ' ' and 'CA' in r]
    return ''.join(seq1(r.get_resname()) for r in res), res

uniprot = {}
for acc in ['Q7SID2', 'Q7SID3']:
    seq = ''.join(l.strip() for l in open(f'{RAW}/{acc}.fasta') if not l.startswith('>'))
    uniprot[acc] = seq

chains = {c.id: c for c in model}
mapA = {}
for cid in ['A', 'B']:
    seq, res = chain_seq(chains[cid])
    mapA[cid] = seq
    print(cid, 'len', len(seq))

# alignment of PDB chains to UniProt
from Bio import pairwise2
for cid, acc in [('A', 'Q7SID2'), ('B', 'Q7SID3')]:
    seq, res = chain_seq(chains[cid])
    aln = pairwise2.align.globalms(uniprot[acc], seq, 2, -1, -10, -0.5, one_alignment_only=True)[0]
    a, b = aln.seqA, aln.seqB
    ident = sum(1 for x, y in zip(a, b) if x == y and x != '-')
    print(acc, 'aligned', ident, '/', min(len(uniprot[acc]), len(seq)), 'gaps:', a.count('-'), b.count('-'))
    # residue mapping pdb_num -> uniprot_num
    ui = 0; pi = 0; rmap = {}
    for x, y in zip(a, b):
        if x != '-': ui += 1
        if y != '-':
            rmap[res[pi].id[1]] = ui
            pi += 1
    json.dump({str(k): v for k, v in rmap.items()}, open(f'{PROC}/{cid}_pdb2uniprot.json', 'w'), indent=1)
    # missing uniprot residues
    modeled = set(rmap.values())
    missing = [i for i in range(1, len(uniprot[acc]) + 1) if i not in modeled]
    print(acc, 'missing uniprot residues:', missing)

# --- 2. Co site geometry (chain A) ---
def get(chain_id, resnum, name=None):
    for r in chains[chain_id]:
        if r.id[1] == resnum:
            if name is None: return r
            return r[name] if name in r else None
    return None

co = get('A', 301)
atoms = [a for a in co]
print('CO residue atoms:', [(a.get_name(), a.get_occupancy()) for a in atoms])
Co = atoms[0]
print('Co coord:', Co.get_coord())
# ligands within 3.0 A
import itertools
lig = []
for chain in ['A', 'B']:
    for r in chains[chain]:
        for a in r:
            if a.element == 'H': continue
            d = np.linalg.norm(a.coord - Co.coord)
            if d < 3.0 and a is not Co:
                lig.append((chain, r.get_resname(), r.id[1], a.get_name(), round(float(d), 2)))
print('Co ligands <3.0 A:')
for l in sorted(lig, key=lambda x: x[4]): print(' ', l)

# --- 3. write cleaned protein-only assembly (no waters), keeping CSD/CSO/CO ---
class ProtSelect(Select):
    def accept_atom(self, atom):
        r = atom.get_parent()
        if r.id[0] != ' ':  # het: keep only CSD CSO CO
            return r.get_resname() in ('CSD', 'CSO', 'CO')
        return True

io = PDBIO()
io.set_structure(s)
# rename chains to single-char ids for PDB output: A,B,C,D
rename = {'A': 'A', 'B': 'B', 'A-2': 'C', 'B-2': 'D'}
for old, new in rename.items():
    model[old].id = new
io.save(PROC + '/parent_assembly1_protein.pdb', ProtSelect())
print('wrote parent_assembly1_protein.pdb, chains:', [c.id for c in model])
