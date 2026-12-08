"""Bounded input-conformer preparation, not enzyme or activity prediction."""
from pathlib import Path
import json, math, hashlib, time
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
from rdkit import Chem
from rdkit.Chem import AllChem
import torch
B=Path(__file__).resolve().parent
P=B.parent/'attempts/prepare/b57c9218298e4b8a9b3469eb8c50084d-executor/artifacts'
O=B/'prepared';O.mkdir(exist_ok=True)
if (O/'preparation_result.json').exists():raise RuntimeError('Output exists; preserve prior attempt')
source=P/'motif_reference.pdb'
lines=source.read_text().splitlines()
protein={}
for l in lines:
 if l.startswith('ATOM') and l[16] in (' ','A'):
  protein[(l[21],int(l[22:26]),l[12:16].strip())]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
def at(r,a):return protein[('A',r,a)]
mask=json.loads((P/'atom_mask.json').read_text())
m=Chem.SDMolSupplier(str(P/'tetrahedral1_stub_prepared.sdf'),removeHs=False)[0]
assert m is not None
maps={a.GetAtomMapNum():a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
idxS,idxCB=maps[901],maps[902]
base=np.array(m.GetConformer().GetPositions());base[idxS]=at(25,'SG');base[idxCB]=at(25,'CB')
fixed={idxS,idxCB}|{a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='H' and any(n.GetIdx()==idxCB for n in a.GetNeighbors())}
free=[i for i in range(m.GetNumAtoms()) if i not in fixed]
props=AllChem.MMFFGetMoleculeProperties(m,mmffVariant='MMFF94s')
if props is None:raise RuntimeError('MMFF coverage missing')
ff=AllChem.MMFFGetMoleculeForceField(m,props)
fixed_t=torch.tensor(base,dtype=torch.float64)
prot_xyz=torch.tensor(np.array(list(protein.values())),dtype=torch.float64)
lig_heavy=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()!='H' and a.GetAtomMapNum()<900]
# Predeclared preparation objectives: published alpha_cat=76 and chi_oxy=30.
# 2.9 A H-bond centers are engineering preparation assumptions, not measured values.
# Published refinement tolerances are 0.1 A and 5 deg; do not broaden them after scoring.
plan={'purpose':'input_preparation','model':'MMFF94s capped-S/C fragment plus explicit fixed protein geometry','protein_atoms_fixed':30,'n_starting_placements':8,'max_iterations':240,'alpha_cat_definition':['A159:ND1','A25:SG','L1:C4'],'alpha_cat_target_deg':76,'chi_oxy_definition':['A25:CB','A25:SG','L1:C4','L1:O5'],'chi_oxy_target_deg':30,'H_bond_preparation_centers_A':{'Cys25N-O5':2.9,'Gln19NE2-O5':2.9,'His159ND1-O6':2.9},'H_bond_centers_basis':'declared engineering assumptions for geometry preparation; not experimentally validated optimal ester-state distances','source_tolerances':{'distance_A':0.1,'angles_dihedrals_deg':5},'source':'RFdiffusion2 supplementary D.2.1, and Buller/Townsend 2013 Fig 2/Table 2','selection_rule':'lowest fixed predeclared objective; retain every trial; no activity or readiness PASS from objective','no_predictive_property_scores':True}
(O/'preparation_plan.json').write_text(json.dumps(plan,indent=2)+'\n')
def objective(x):
 xyz=fixed_t.clone();v=torch.tensor(x.reshape(-1,3),requires_grad=True,dtype=torch.float64);xyz[free]=v
 a,b,c,d=xyz[maps[902]],xyz[maps[901]],xyz[maps[4]],xyz[maps[5]]
 def angle(a,b,c):
  u=a-b;w=c-b;return torch.acos(torch.clamp(torch.dot(u,w)/(torch.linalg.norm(u)*torch.linalg.norm(w)),-0.999999,0.999999))*180/math.pi
 def dih(a,b,c,d):
  b0=-(b-a);b1=c-b;b2=d-c;b1=b1/torch.linalg.norm(b1);v0=b0-torch.dot(b0,b1)*b1;w=b2-torch.dot(b2,b1)*b1
  return torch.atan2(torch.dot(torch.cross(b1,v0,dim=0),w),torch.dot(v0,w))*180/math.pi
 alpha=angle(torch.tensor(at(159,'ND1')),b,c);chi=dih(a,b,c,d)
 p=50*((alpha-76)/5)**2+50*(torch.atan2(torch.sin((chi-30)*math.pi/180),torch.cos((chi-30)*math.pi/180))*180/math.pi/5)**2
 for coord,ix in [(at(25,'N'),maps[5]),(at(19,'NE2'),maps[5]),(at(159,'ND1'),maps[6])]:
  dist=torch.linalg.norm(xyz[ix]-torch.tensor(coord));p=p+40*((dist-2.9)/0.3)**2
 # Steric repulsion applies only to real ligand atoms, not artificial sulfur caps.
 ds=torch.cdist(xyz[lig_heavy],prot_xyz);p=p+50*torch.sum(torch.relu(1.6-ds)**2)
 p.backward();external_grad=v.grad.detach().numpy().ravel()
 full=xyz.detach().numpy().ravel();e=ff.CalcEnergy(tuple(full));g=np.array(ff.CalcGrad(tuple(full))).reshape(-1,3)[free].ravel()
 return e+float(p.detach()),g+external_grad
axis=(base[idxCB]-base[idxS]);axis/=np.linalg.norm(axis)
trials=[];best=None;started=time.monotonic()
for i,theta in enumerate(np.linspace(0,2*math.pi,8,endpoint=False)):
 xyz=(base-base[idxS])@Rotation.from_rotvec(axis*theta).as_matrix().T+base[idxS]
 xyz[list(fixed)]=base[list(fixed)]
 result=minimize(objective,xyz[free].ravel(),jac=True,method='L-BFGS-B',options={'maxiter':240,'ftol':1e-9,'gtol':1e-3})
 xyz=base.copy();xyz[free]=result.x.reshape(-1,3)
 mm=Chem.Mol(m)
 for j,pos in enumerate(xyz):mm.GetConformer().SetAtomPosition(j,pos)
 Chem.AssignAtomChiralTagsFromStructure(mm,replaceExistingTags=True);Chem.AssignStereochemistry(mm,cleanIt=True,force=True)
 stereo=mm.GetAtomWithIdx(maps[4]).GetProp('_CIPCode') if mm.GetAtomWithIdx(maps[4]).HasProp('_CIPCode') else None
 rec={'trial':i,'rotation_radians':float(theta),'objective':float(result.fun),'converged':bool(result.success),'iterations':int(result.nit),'stereochemistry_from_coordinates':stereo,'optimizer_message':str(result.message)}
 trials.append(rec)
 w=Chem.SDWriter(str(O/f'placement_{i:02d}.sdf'));w.write(mm);w.close()
 if best is None or result.fun<best[0]:best=(float(result.fun),mm,xyz,rec)
 print(json.dumps(rec),flush=True)
score,mm,xyz,selected=best
w=Chem.SDWriter(str(O/'tetrahedral1_capped_preparation.sdf'));w.write(mm);w.close()
# Export a custom PDB component with explicit atom names, bond orders, formal charge,
# and cross-component SG-C4 connectivity. Native RFD2 parses this graph, not a CCD alias.
prot=[l for l in lines if l.startswith('ATOM') and l[16] in (' ','A')]
serial_by_key={(l[21],int(l[22:26]),l[12:16].strip()):int(l[6:11]) for l in prot}
start_serial=max(serial_by_key.values())+1
serials={maps[k]:start_serial+k-1 for k in range(1,19)}
outs=['REMARK 900 CUSTOM XTI COMPONENT: EXPLICIT GRAPH; NOT A PDB CCD IDENTITY',
      'REMARK 900 FIRST TETRAHEDRAL ESTER ADDUCT; FORMAL O5 -1; HIS159 +1 HYPOTHESIS',*prot]
for k in range(1,19):
 a=mm.GetAtomWithIdx(maps[k]);pos=xyz[maps[k]];name=f'{a.GetSymbol()}{k}';charge='1-' if a.GetFormalCharge()==-1 else '  '
 outs.append(f'HETATM{serials[maps[k]]:5d} {name:>4s} XTI L   1    {pos[0]:8.3f}{pos[1]:8.3f}{pos[2]:8.3f}  1.00  0.00          {a.GetSymbol():>2s}{charge}')
for bond in mm.GetBonds():
 i,j=bond.GetBeginAtomIdx(),bond.GetEndAtomIdx()
 if i in serials and j in serials:
  order=1 if bond.GetIsAromatic() else int(bond.GetBondTypeAsDouble());outs.append(f'CONECT{serials[i]:5d}'+f'{serials[j]:5d}'*order)
sg=serial_by_key[('A',25,'SG')];outs.append(f'CONECT{sg:5d}{serials[maps[4]]:5d}');outs.append('END')
(O/'motif_tetrahedral1.pdb').write_text('\n'.join(outs)+'\n')
def dist(a,b):return float(np.linalg.norm(a-b))
def angle(a,b,c):u=a-b;v=c-b;return float(np.degrees(np.arccos(np.clip(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
def dihedral(a,b,c,d):
 b0=-(b-a);b1=c-b;b2=d-c;b1=b1/np.linalg.norm(b1);v=b0-np.dot(b0,b1)*b1;w=b2-np.dot(b2,b1)*b1
 return float(np.degrees(np.arctan2(np.dot(np.cross(b1,v),w),np.dot(v,w))))
metrics={'covalent_S_C_A':dist(xyz[idxS],xyz[maps[4]]),'alpha_cat_deg':angle(at(159,'ND1'),xyz[idxS],xyz[maps[4]]),'chi_oxy_deg':dihedral(at(25,'CB'),xyz[idxS],xyz[maps[4]],xyz[maps[5]]),'Cys25N_O5_A':dist(at(25,'N'),xyz[maps[5]]),'Gln19NE2_O5_A':dist(at(19,'NE2'),xyz[maps[5]]),'His159ND1_O6_A':dist(at(159,'ND1'),xyz[maps[6]])}
result={'selected':selected,'trials':trials,'measurements':metrics,'chemical_state':'unqualified first tetrahedral modeled hypothesis','activity_claim':False,'support_seconds':time.monotonic()-started,'formal_charge_fragment':Chem.GetFormalCharge(mm),'histidine_state':'imidazolium +1; both ring nitrogens protonated, hydrogen positions require combined-state review','source_coordinates_preserved':True,'serialized_ligand_component':'XTI custom graph, never reinterpret using a CCD lookup','all_trials_retained':True}
(O/'preparation_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
