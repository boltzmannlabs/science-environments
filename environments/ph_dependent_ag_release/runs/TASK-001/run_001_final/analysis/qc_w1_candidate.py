"""Independent bounded QC of prepared heavy-atom candidate; not a production gate alone."""
import json,math,csv
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.spatial import cKDTree
from Bio.PDB import PDBParser
from openmm.app import PDBFile
from openmm import unit
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'prepared'/'pdbfixer_candidate'
p=PDBFile(str(P/'W1_repaired_heavy_atoms.pdb'))
atoms=list(p.topology.atoms());xyz=p.positions.value_in_unit(unit.angstrom)
def aid(a):return f'{a.residue.chain.id}:{a.residue.id}:{a.name}'
adj=defaultdict(set); bonds=[]
for a,b in p.topology.bonds():
    adj[a.index].add(b.index);adj[b.index].add(a.index)
    d=math.dist(xyz[a.index],xyz[b.index]);is_ss=a.name==b.name=='SG'
    lo,hi=(1.8,2.3) if is_ss else (1.0,1.9)
    bonds.append(dict(atom1=aid(a),atom2=aid(b),distance_A=d,broad_length_flag=not lo<=d<=hi))
with (P/'bond_geometry_qc.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(bonds[0]));w.writeheader();w.writerows(bonds)
# Report heavy-atom pairs closer than 1.2 A excluding covalent 1-2 and 1-3 neighbors.
clashes=[]
for i,j in sorted(cKDTree(np.asarray(xyz)).query_pairs(1.2)):
    if j in adj[i] or adj[i].intersection(adj[j]):continue
    clashes.append({'atom1':aid(atoms[i]),'atom2':aid(atoms[j]),'distance_A':math.dist(xyz[i],xyz[j])})
loop_junctions=[]
rr={(r.chain.id,int(r.id)):r for r in p.topology.residues()}
for i in range(134,142):
    a={a.name:a for a in rr['H',i].atoms()}['C'];b={a.name:a for a in rr['H',i+1].atoms()}['N']
    loop_junctions.append({'residues':[i,i+1],'C_N_distance_A':math.dist(xyz[a.index],xyz[b.index]),'bond_present':b.index in adj[a.index]})
orig=PDBParser(QUIET=True).get_structure('parent',ROOT/'inputs'/'parent_HL.pdb')[0]
new=PDBParser(QUIET=True).get_structure('candidate',P/'W1_repaired_heavy_atoms.pdb')[0]
backbone_moves=[]
for c in orig:
    for r in c:
        if r.id not in new[c.id]:continue
        nr=new[c.id][r.id]
        for name in ['N','CA','C','O']:
            if name in r and name in nr:backbone_moves.append(float(np.linalg.norm(r[name].coord-nr[name].coord)))
result={'status':'PREPARATION_QC_ONLY','bond_count':len(bonds),'broad_length_flag_count':sum(b['broad_length_flag'] for b in bonds),'flagged_bonds':[b for b in bonds if b['broad_length_flag']],'severe_nonbonded_heavy_pairs_under_1_2_A':clashes,'loop_peptide_junctions':loop_junctions,'max_observed_backbone_displacement_A':max(backbone_moves),'production_ready':False,'remaining_gates':['Full stereochemical and side-chain clash QC','CDR numbering and metric selections','Validated coupled constant-pH/GaMD physical model and estimator','Protonation/tautomer and terminal charge model','Matched solvation, physical minimization/equilibration, runtime pilot']}
(P/'candidate_qc.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(x['bond_present'] for x in loop_junctions)
print(json.dumps(result,indent=2))
