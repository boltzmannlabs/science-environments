"""Additional source heavy-atom covalent audit; never a candidate-quality gate."""
from pathlib import Path
import json,math,hashlib
import numpy as np
O=Path(__file__).parent
P=Path('<ENV_ROOT>/inputs/task_003/motif_seed.pdb')
a={}
for l in P.read_text().splitlines():
 if l.startswith(('ATOM  ','HETATM')):a[(l[21],int(l[22:26]),l[12:16].strip())]=(l[17:20],np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]))
segments=[('A',56,60),('A',83,85),('A',113,115),('B',145,147)]
bonds={'ALA':[('CA','CB')],'GLY':[],'SER':[('CA','CB'),('CB','OG')],'HIS':[('CA','CB'),('CB','CG'),('CG','ND1'),('CG','CD2'),('ND1','CE1'),('CE1','NE2'),('NE2','CD2')],'ASP':[('CA','CB'),('CB','CG'),('CG','OD1'),('CG','OD2')]}
rows=[];volumes=[]
for c,s,e in segments:
 for r in range(s,e+1):
  name=a[c,r,'CA'][0]
  for n1,n2 in [('N','CA'),('CA','C'),('C','O')]+bonds[name]:
   rows.append({'chain':c,'residue':r,'resname':name,'atom1':n1,'atom2':n2,'angstrom':float(np.linalg.norm(a[c,r,n1][1]-a[c,r,n2][1])),'context':'protected_heavy_atom_bond'})
  if name!='GLY':
   ca=a[c,r,'CA'][1];v=[a[c,r,n][1]-ca for n in ['N','C','CB']]
   volumes.append({'chain':c,'residue':r,'triple_product_angstrom3':float(np.linalg.det(np.stack(v))),'definition':'det([N-CA,C-CA,CB-CA]); signed geometry diagnostic, no empirical L/D gate'})
 for r in range(s-1,e+1):
  if (c,r,'C') in a and (c,r+1,'N') in a:rows.append({'chain':c,'residue':r,'atom1':'C','next_residue':r+1,'atom2':'N','angstrom':float(np.linalg.norm(a[c,r,'C'][1]-a[c,r+1,'N'][1])),'context':'peptide_link_within_or_at_protected_boundary'})
# Native source donor identities: explicitly retain atom names without swapping OD1/OD2.
donors=[]
for c,s,e in segments:
 for r in range(s,e+1):
  d=np.linalg.norm(a[c,r,'N'][1]-a['X',1,'O1'][1]);donors.append({'chain':c,'residue':r,'donor':'N','acceptor':'X1:O1','distance_angstrom':float(d)})
donors.sort(key=lambda x:x['distance_angstrom'])
report={'input':{'path':str(P),'sha256':hashlib.sha256(P.read_bytes()).hexdigest()},'bonds':rows,'chirality_diagnostics':volumes,'oxyanion_donor_context_sorted':donors,'method':'NumPy Euclidean norms and determinant; source-only validation; no relaxed or predicted structure','scope':'All heavy-atom bonds for each protected residue plus internal and context-boundary peptide links. Hydrogen connectivity not assigned by proximity. No output-scaffold validity claim.'}
(O/'covalent_geometry_raw.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
print(json.dumps({'bond_count':len(rows),'bond_distance_range_angstrom':[min(x['angstrom'] for x in rows),max(x['angstrom'] for x in rows)],'nearest_backbone_donors':donors[:4],'chirality_diagnostics':volumes},indent=2))
