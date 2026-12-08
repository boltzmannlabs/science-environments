"""Static coordinate/QC analysis with frozen prospective trajectory selections."""
import csv,json,math
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
from scipy.spatial import cKDTree
from Bio.PDB.vectors import calc_dihedral,Vector
from Bio.Data.PDBData import protein_letters_3to1
from Bio import SeqIO
from openmm import unit
from openmm.app import PDBFile,Modeller
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'analysis/structural_repair_final';OUT.mkdir(exist_ok=True)
sel=json.loads((ROOT/'analysis/non_md/numbering_and_selections.json').read_text())
parent=PDBFile(str(ROOT/'inputs/parent_HL.pdb'))
candidate=PDBFile(str(ROOT/'prepared/internal_relaxed_v3/W1_static_refined_with_H.pdb'))
# Store heavy-only candidate separately for downstream preparation.
heavy=Modeller(candidate.topology,candidate.positions);heavy.delete([a for a in heavy.topology.atoms() if a.element.symbol=='H'])
with (ROOT/'prepared/internal_relaxed_v3/W1_static_refined_heavy_atoms.pdb').open('w') as h:PDBFile.writeFile(heavy.topology,heavy.positions,h,keepIds=True)
def index(p):
    xyz=np.asarray(p.positions.value_in_unit(unit.angstrom))
    return {(a.residue.chain.id,int(a.residue.id),a.name):(a.index,xyz[a.index],a.element.symbol) for a in p.topology.atoms()}
pi=index(parent);ci=index(candidate)
def get(keys,idx):return np.asarray([idx[k][1] for k in keys])
backbone=sel['backbone_atoms']
align=[(ch,n,a) for ch,nums in sel['alignment_framework_residues'].items() for n in nums for a in backbone if (ch,n,a) in pi]
loops={loop:[(loop[0],n,a) for n in nums for a in backbone] for loop,nums in sel['CDR_RMSD_residues'].items()}
cdr=[k for ll in loops.values() for k in ll]
assert all(k in pi and k in ci for k in align+cdr)
def fit(A,B):
    ac=A.mean(0);bc=B.mean(0);u,s,vt=np.linalg.svd((A-ac).T@(B-bc));fix=np.eye(3);fix[-1,-1]=np.linalg.det(u@vt);return u@fix@vt,ac,bc
# Exercise alignment against a known rigid transform before applying it.
A=get(align,pi);R,ac,bc=fit(A+np.array([4.,-8.,2.]),A)
assert np.max(np.abs(((A+np.array([4.,-8.,2.])-ac)@R+bc)-A))<1e-9
R,ac,bc=fit(get(align,ci),A)
def rmsd(keys):return float(np.sqrt(np.mean(np.sum(((get(keys,ci)-ac)@R+bc-get(keys,pi))**2,axis=1))))
mass={'C':12.0107,'N':14.0067,'O':15.9994}
def com(keys,idx):
    m=np.array([mass[idx[k][2]] for k in keys]);return np.average(get(keys,idx),axis=0,weights=m)
def sep(idx):return float(np.linalg.norm(com(loops['HCDR3'],idx)-com(loops['LCDR3'],idx)))
rows=[{'structure':'parent_4NYL_HL','evidence_stage':'STATIC_REFERENCE','pH':'not_assigned','CDR_RMSD_A':0.0,'HCDR3_LCDR3_backbone_COM_distance_A':sep(pi)}, {'structure':'W1_internal_coordinate_repair_v3','evidence_stage':'STATIC_PREPARATION_QC','pH':'not_assigned','CDR_RMSD_A':rmsd(cdr),'HCDR3_LCDR3_backbone_COM_distance_A':sep(ci)}]
with (OUT/'static_geometry.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Check topology and local stereochemistry; these broad diagnostics are not MolProbity.
atoms=list(candidate.topology.atoms());xyz=np.asarray(candidate.positions.value_in_unit(unit.angstrom));adj=defaultdict(set);bonds=[]
def aid(a):return f'{a.residue.chain.id}:{a.residue.id}:{a.name}'
for a,b in candidate.topology.bonds():
    adj[a.index].add(b.index);adj[b.index].add(a.index)
    if a.element.symbol=='H' or b.element.symbol=='H':continue
    d=float(np.linalg.norm(xyz[a.index]-xyz[b.index]));lo,hi=(1.8,2.3) if a.name==b.name=='SG' else (1.0,1.9)
    bonds.append({'atom1':aid(a),'atom2':aid(b),'distance_A':d,'broad_length_flag':not lo<=d<=hi})
heavyatoms=[a for a in atoms if a.element.symbol!='H'];hp=np.array([xyz[a.index] for a in heavyatoms]);clashes=[]
for i,j in sorted(cKDTree(hp).query_pairs(1.2)):
    a,b=heavyatoms[i],heavyatoms[j]
    if b.index in adj[a.index] or adj[a.index].intersection(adj[b.index]):continue
    clashes.append({'atom1':aid(a),'atom2':aid(b),'distance_A':float(np.linalg.norm(xyz[a.index]-xyz[b.index]))})
rr={(r.chain.id,int(r.id)):r for r in candidate.topology.residues()}
fixed={r.id:str(r.seq) for r in SeqIO.parse(ROOT/'inputs/fixed_sequences.fasta','fasta')}
assert all(protein_letters_3to1[r.name]==fixed[ch][n-1] for (ch,n),r in rr.items())
ss=[(aid(a),aid(b)) for a,b in candidate.topology.bonds() if a.name==b.name=='SG'];assert len(ss)==4
for n in range(134,142):
    a=ci['H',n,'C'][0];b=ci['H',n+1,'N'][0];assert b in adj[a]
def signed_chiral(idx,ch,n):
    if not all((ch,n,a) in idx for a in ['CA','N','C','CB']):return None
    origin=idx[ch,n,'CA'][1]
    return float(np.linalg.det(np.array([idx[ch,n,a][1]-origin for a in ['N','C','CB']])))
reference_chirals=[signed_chiral(pi,ch,n) for ch,n,_ in pi if _=='CA'];reference_chirals=[v for v in reference_chirals if v is not None]
expected_sign=1 if np.median(reference_chirals)>0 else -1
chiral_flags=[]
for ch,n in rr:
    v=signed_chiral(ci,ch,n)
    if v is not None and v*expected_sign<=0:chiral_flags.append({'chain':ch,'position':n,'signed_volume_A3':v})
# Independent C-beta stereochemistry check against ideal amino-acid templates.
from pdbfixer import PDBFixer
pf=PDBFixer(filename=str(ROOT/'inputs/parent_HL.pdb'))
beta_flags=[]
for (ch,n),r in rr.items():
    if r.name not in ('ILE','THR'):continue
    names=['CB','CA','CG1','CG2'] if r.name=='ILE' else ['CB','CA','OG1','CG2']
    t=pf._getTemplate(r.name);tx=np.asarray(t.positions.value_in_unit(unit.angstrom));ti={a.name:a.index for a in t.topology.atoms()}
    expected=np.linalg.det(np.array([tx[ti[a]]-tx[ti[names[0]]] for a in names[1:]]))
    observed=np.linalg.det(np.array([ci[ch,n,a][1]-ci[ch,n,names[0]][1] for a in names[1:]]))
    if observed*expected<=0:beta_flags.append({'chain':ch,'position':n,'center':'CB','resname':r.name,'signed_volume_A3':float(observed)})
omega=[]
for (ch,n),r in rr.items():
    if (ch,n+1) not in rr:continue
    keys=[(ch,n,'CA'),(ch,n,'C'),(ch,n+1,'N'),(ch,n+1,'CA')]
    vals=[Vector(*ci[k][1]) for k in keys];deg=math.degrees(calc_dihedral(*vals))
    previous=[k for k in keys if k not in pi]
    old=None if previous else math.degrees(calc_dihedral(*[Vector(*pi[k][1]) for k in keys]))
    omega.append({'chain':ch,'position':n,'next_position':n+1,'omega_deg':deg,'next_resname':rr[ch,n+1].name,'deviation_from_trans_deg':180-abs(deg),'parent_omega_deg':old,'parent_already_flagged':None if old is None else 180-abs(old)>30})
for name,data in [('prepared_bonds.csv',bonds),('prepared_peptide_omega.csv',omega)]:
    with (OUT/name).open('w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
prospective={'status':'METRIC_SELECTIONS_FROZEN_NO_PRODUCTION','numbering_scheme':'Kabat','CDR_definition':'Kabat','RMSD_atom_keys':cdr,'alignment_atom_keys':align,'HCDR3_COM_atom_keys':loops['HCDR3'],'LCDR3_COM_atom_keys':loops['LCDR3'],'alignment':'Single least-squares fit of joint VH/VL framework backbone to original supplied parent, excluding all six CDRs','RMSD':'Unweighted backbone RMSD in angstrom after framework alignment','COM':'Mass weighted N,CA,C,O atoms with explicit element masses; heavy atoms only','atomic_masses_Da':mass,'reference':'inputs/parent_HL.pdb','coordinate_frame':'Deposited parent H/L frame','periodic_imaging':'For future trajectories, first reconstruct whole covalently connected chains and place paired H/L in common periodic image; then align. Not applicable to these nonperiodic static coordinates.','native_vs_interpolated':'No histograms or interpolated estimates calculated','pH_specific_results_available':False}
(OUT/'frozen_metric_selections.json').write_text(json.dumps(prospective,indent=2)+'\n')
qc={'status':'STATIC_QC_SCREEN_ONLY','static_geometry':rows,'alignment_atom_count':len(align),'CDR_RMSD_atom_count':len(cdr),'per_loop_RMSD_A':{n:rmsd(k) for n,k in loops.items()},'severe_heavy_pairs_under_1_2_A':clashes,'broad_bond_length_flags':[b for b in bonds if b['broad_length_flag']],'chiral_sign_flags':chiral_flags,'beta_chirality_flags':beta_flags,'nonproline_peptide_deviation_from_trans_over_30deg':[v for v in omega if v['next_resname']!='PRO' and v['deviation_from_trans_deg']>30],'disulfide_bonds':ss,'H135_N_O_distance_A':float(np.linalg.norm(ci['H',135,'N'][1]-ci['H',135,'O'][1])),'limitations':['Not full MolProbity validation','Static refinement is a modeled preparation change; it is not pH response','No trajectories, PMF, populations, error bars, convergence or protonation ensemble','Production simulation readiness remains unestablished; MD deliberately deferred']}
(OUT/'static_qc_and_geometry.json').write_text(json.dumps(qc,indent=2)+'\n')
print(json.dumps(qc,indent=2))
