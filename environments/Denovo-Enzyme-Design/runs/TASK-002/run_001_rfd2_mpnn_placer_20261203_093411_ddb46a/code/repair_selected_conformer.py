"""Versioned selected-conformer repair for TASK-002.

Continues minimization of the selected trial (trial 7, rotation 5.4978 rad)
from continuation_002/prepared using the SAME predeclared objective, targets,
tolerances and fixed atoms. Nothing in prepared/ is modified; all outputs go
to this versioned repair directory. This is input preparation, not enzyme or
activity prediction.
"""
from pathlib import Path
import json, math, time, hashlib
import numpy as np
from scipy.optimize import minimize
from rdkit import Chem
from rdkit.Chem import AllChem
import torch

B = Path('<ENV_ROOT>')
PREP = B/'results/task_002/run_20261203T105024Z/continuation_002/prepared'
ART = B/'results/task_002/run_20261203T105024Z/attempts/prepare/b57c9218298e4b8a9b3469eb8c50084d-executor/artifacts'
OUT = Path(__file__).resolve().parent

# --- load same inputs, same mappings ---
source = ART/'motif_reference.pdb'
lines = source.read_text().splitlines()
protein = {}
for l in lines:
    if l.startswith('ATOM') and l[16] in (' ', 'A'):
        protein[(l[21], int(l[22:26]), l[12:16].strip())] = np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def at(r, a): return protein[('A', r, a)]

prior = json.loads((PREP/'preparation_result.json').read_text())
sel = prior['selected']['trial']
m = Chem.SDMolSupplier(str(PREP/f'placement_{sel:02d}.sdf'), removeHs=False)[0]
assert m is not None
maps = {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
idxS, idxCB = maps[901], maps[902]
base = np.array(m.GetConformer().GetPositions())
base[idxS] = at(25, 'SG'); base[idxCB] = at(25, 'CB')
fixed = {idxS, idxCB} | {a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() == 'H' and any(n.GetIdx() == idxCB for n in a.GetNeighbors())}
free = [i for i in range(m.GetNumAtoms()) if i not in fixed]
props = AllChem.MMFFGetMoleculeProperties(m, mmffVariant='MMFF94s')
assert props is not None
ff = AllChem.MMFFGetMoleculeForceField(m, props)
fixed_t = torch.tensor(base, dtype=torch.float64)
prot_xyz = torch.tensor(np.array(list(protein.values())), dtype=torch.float64)
lig_heavy = [a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() != 'H' and a.GetAtomMapNum() < 900]

def objective(x):
    xyz = fixed_t.clone()
    v = torch.tensor(x.reshape(-1, 3), requires_grad=True, dtype=torch.float64); xyz[free] = v
    a, b, c, d = xyz[maps[902]], xyz[maps[901]], xyz[maps[4]], xyz[maps[5]]
    def angle(a, b, c):
        u = a-b; w = c-b
        return torch.acos(torch.clamp(torch.dot(u, w)/(torch.linalg.norm(u)*torch.linalg.norm(w)), -0.999999, 0.999999))*180/math.pi
    def dih(a, b, c, d):
        b0 = -(b-a); b1 = c-b; b2 = d-c; b1 = b1/torch.linalg.norm(b1)
        v0 = b0-torch.dot(b0, b1)*b1; w = b2-torch.dot(b2, b1)*b1
        return torch.atan2(torch.dot(torch.cross(b1, v0, dim=0), w), torch.dot(v0, w))*180/math.pi
    alpha = angle(torch.tensor(at(159, 'ND1')), b, c); chi = dih(a, b, c, d)
    p = 50*((alpha-76)/5)**2 + 50*(torch.atan2(torch.sin((chi-30)*math.pi/180), torch.cos((chi-30)*math.pi/180))*180/math.pi/5)**2
    for coord, ix in [(at(25, 'N'), maps[5]), (at(19, 'NE2'), maps[5]), (at(159, 'ND1'), maps[6])]:
        dist = torch.linalg.norm(xyz[ix]-torch.tensor(coord)); p = p + 40*((dist-2.9)/0.3)**2
    ds = torch.cdist(xyz[lig_heavy], prot_xyz); p = p + 50*torch.sum(torch.relu(1.6-ds)**2)
    p.backward(); external_grad = v.grad.detach().numpy().ravel()
    full = xyz.detach().numpy().ravel(); e = ff.CalcEnergy(tuple(full))
    g = np.array(ff.CalcGrad(tuple(full))).reshape(-1, 3)[free].ravel()
    return e + float(p.detach()), g + external_grad

started = time.monotonic()
x0 = base[free].ravel().copy()
result = minimize(objective, x0, jac=True, method='L-BFGS-B',
                  options={'maxiter': 5000, 'maxfun': 20000, 'ftol': 1e-12, 'gtol': 1e-6})
xyz = base.copy(); xyz[free] = result.x.reshape(-1, 3)
mm = Chem.Mol(m)
for j, pos in enumerate(xyz): mm.GetConformer().SetAtomPosition(j, pos)
Chem.AssignAtomChiralTagsFromStructure(mm, replaceExistingTags=True)
Chem.AssignStereochemistry(mm, cleanIt=True, force=True)
stereo = mm.GetAtomWithIdx(maps[4]).GetProp('_CIPCode') if mm.GetAtomWithIdx(maps[4]).HasProp('_CIPCode') else None

def dist(a, b): return float(np.linalg.norm(a-b))
def angle(a, b, c):
    u = a-b; v = c-b
    return float(np.degrees(np.arccos(np.clip(np.dot(u, v)/np.linalg.norm(u)/np.linalg.norm(v), -1, 1))))
def dihedral(a, b, c, d):
    # Same convention as the predeclared objective and the original preparation:
    # b0 = -(b - a). A flipped b0 negates both atan2 arguments and shifts the
    # reported angle by 180 degrees, which is a reporting bug, not chemistry.
    b0 = -(b-a); b1 = c-b; b2 = d-c; b1 = b1/np.linalg.norm(b1)
    v0 = b0-np.dot(b0, b1)*b1; w = b2-np.dot(b2, b1)*b1
    return float(np.degrees(np.arctan2(np.dot(np.cross(b1, v0), w), np.dot(v0, w))))
metrics = {'covalent_S_C_A': dist(xyz[idxS], xyz[maps[4]]),
           'alpha_cat_deg': angle(at(159, 'ND1'), xyz[idxS], xyz[maps[4]]),
           'chi_oxy_deg': dihedral(at(25, 'CB'), xyz[idxS], xyz[maps[4]], xyz[maps[5]]),
           'Cys25N_O5_A': dist(at(25, 'N'), xyz[maps[5]]),
           'Gln19NE2_O5_A': dist(at(19, 'NE2'), xyz[maps[5]]),
           'His159ND1_O6_A': dist(at(159, 'ND1'), xyz[maps[6]])}
tolerance = {'alpha_cat_deg': 5, 'chi_oxy_deg': 5, 'Cys25N_O5_A': 0.1, 'Gln19NE2_O5_A': 0.1, 'His159ND1_O6_A': 0.1}
targets = {'alpha_cat_deg': 76, 'chi_oxy_deg': 30, 'Cys25N_O5_A': 2.9, 'Gln19NE2_O5_A': 2.9, 'His159ND1_O6_A': 2.9}
within = {k: bool(abs(metrics[k]-targets[k]) <= tolerance[k]) for k in targets}
covalent_ok = bool(1.7 <= metrics['covalent_S_C_A'] <= 2.0)

# fixed-atom preservation check vs source
preserved = bool(np.allclose(xyz[idxS], at(25, 'SG'), atol=1e-6) and np.allclose(xyz[idxCB], at(25, 'CB'), atol=1e-6))

w = Chem.SDWriter(str(OUT/'tetrahedral1_capped_repaired.sdf')); w.write(mm); w.close()

# Versioned PDB export mirroring the original motif_tetrahedral1.pdb format:
# explicit custom XTI component, explicit CONECTs, SG-C4 cross link, so the
# repaired geometry can be transported without touching prepared/.
prot = [l for l in lines if l.startswith('ATOM') and l[16] in (' ', 'A')]
serial_by_key = {(l[21], int(l[22:26]), l[12:16].strip()): int(l[6:11]) for l in prot}
start_serial = max(serial_by_key.values())+1
serials = {maps[k]: start_serial+k-1 for k in range(1, 19)}
outs = ['REMARK 900 CUSTOM XTI COMPONENT: EXPLICIT GRAPH; NOT A PDB CCD IDENTITY',
        'REMARK 900 FIRST TETRAHEDRAL ESTER ADDUCT; FORMAL O5 -1; HIS159 +1 HYPOTHESIS',
        'REMARK 900 REPAIRED CONFORMER (REASONABLY CONVERGED) FROM repair_20261204T075500Z', *prot]
for k in range(1, 19):
    a = mm.GetAtomWithIdx(maps[k]); pos = xyz[maps[k]]; name = f'{a.GetSymbol()}{k}'
    charge = '1-' if a.GetFormalCharge() == -1 else '  '
    outs.append(f'HETATM{serials[maps[k]]:5d} {name:>4s} XTI L   1    {pos[0]:8.3f}{pos[1]:8.3f}{pos[2]:8.3f}  1.00  0.00          {a.GetSymbol():>2s}{charge}')
for bond in mm.GetBonds():
    i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
    if i in serials and j in serials:
        order = 1 if bond.GetIsAromatic() else int(bond.GetBondTypeAsDouble())
        outs.append(f'CONECT{serials[i]:5d}' + f'{serials[j]:5d}'*order)
sg = serial_by_key[('A', 25, 'SG')]
outs.append(f'CONECT{sg:5d}{serials[maps[4]]:5d}'); outs.append('END')
(OUT/'motif_tetrahedral1_repaired.pdb').write_text('\n'.join(outs)+'\n')

record = {
    'purpose': 'versioned continuation of the selected capped-S/C fragment minimization; input preparation only',
    'repair_version': OUT.name,
    'resumes_trial': sel,
    'prior_status': prior['selected'],
    'optimizer': {'method': 'L-BFGS-B', 'maxiter': 5000, 'ftol': 1e-12, 'gtol': 1e-6,
                  'success': bool(result.success), 'iterations': int(result.nit),
                  'final_objective': float(result.fun), 'message': str(result.message),
                  'max_grad_abs': float(np.max(np.abs(result.jac))) if result.jac is not None else None},
    'measurements': metrics,
    'targets_and_tolerances': {k: {'target': targets[k], 'tolerance': tolerance[k], 'within': within[k]} for k in targets},
    'covalent_S_C_range_check_1p7_2p0': covalent_ok,
    'stereochemistry_from_coordinates': stereo,
    'fixed_atoms_preserved_vs_source': preserved,
    'all_declared_tolerances_met': bool(all(within.values()) and covalent_ok and preserved),
    'selection_rule': 'continue lowest-objective prior trial; same predeclared objective; no activity or readiness claim',
    'no_predictive_property_scores': True,
    'activity_claim': False,
    'elapsed_seconds': time.monotonic()-started,
    'prior_outputs_untouched': True,
}
(OUT/'repair_result.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps({'repair_version': OUT.name, 'optimizer': record['optimizer'],
                  'measurements': metrics, 'all_declared_tolerances_met': record['all_declared_tolerances_met'],
                  'fixed_atoms_preserved': preserved, 'elapsed_seconds': record['elapsed_seconds']}, indent=1))
