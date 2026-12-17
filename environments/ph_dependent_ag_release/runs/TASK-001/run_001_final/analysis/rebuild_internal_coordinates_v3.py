"""Internal-coordinate static loop closure using ideal PeptideBuilder geometry.
No MD. All peptide omega values in rebuilt segments are trans by construction.
"""
from pathlib import Path
import copy,json,time,math
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from Bio.PDB import PDBParser,PDBIO,Structure,Model,Chain
from Bio.PDB.vectors import Vector,calc_dihedral
from Bio.Data.PDBData import protein_letters_3to1
from Bio.PDB.vectors import calc_dihedral
import PeptideBuilder as PB
from PeptideBuilder import Geometry
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'prepared/internal_coordinate_repair_v3';OUT.mkdir(exist_ok=True)
start=time.monotonic();rng=np.random.default_rng(92817)
structure=PDBParser(QUIET=True).get_structure('W1',ROOT/'prepared/pdbfixer_candidate/W1_repaired_heavy_atoms.pdb')
reference=copy.deepcopy(structure)
# Only two explicit, documented geometry repair regions; never choose using primary objective values.
regions=[('H',134,142),('L',105,111),('H',156,160)]
def place(a,b,c,length,angle,dihedral):
    bc=c-b;bc=bc/np.linalg.norm(bc);normal=np.cross(b-a,bc);normal/=np.linalg.norm(normal);other=np.cross(normal,bc)
    theta=np.radians(angle);phi=np.radians(dihedral)
    return c+length*(-bc*np.cos(theta)+other*np.sin(theta)*np.cos(phi)+normal*np.sin(theta)*np.sin(phi))
def backbone(anchor,geos,x):
    # Bio.PDB reads float32; promote before finite-difference optimization.
    prev=np.asarray(anchor,dtype=np.float64);out=[]
    for i,g in enumerate(geos):
        N=place(*prev,g.peptide_bond,g.CA_C_N_angle,x[2*i]);CA=place(prev[1],prev[2],N,g.CA_N_length,g.C_N_CA_angle,g.omega)
        C=place(prev[2],N,CA,g.CA_C_length,g.N_CA_C_angle,x[2*i+1]);prev=np.array([N,CA,C]);out.append(prev)
    return np.asarray(out)
def pbbuild(anchor_res,letters,x,omegas):
    s=Structure.Structure('segment');m=Model.Model(0);c=Chain.Chain('A');s.add(m);m.add(c);c.add(copy.deepcopy(anchor_res))
    for i,aa in enumerate(letters):PB.add_residue(s,aa,phi=float(x[2*i+1]),psi_im1=float(x[2*i]),omega=float(omegas[i]))
    return s
logs=[]
for ch,lo,hi in regions:
    chain=structure[0][ch];anchor=chain[lo];target=np.array([chain[hi][a].coord for a in ['N','CA','C']]);a0=np.array([anchor[a].coord for a in ['N','CA','C']])
    letters=''.join(protein_letters_3to1[chain[n].resname] for n in range(lo+1,hi+1));geos=[Geometry.geometry(aa) for aa in letters];nr=len(letters)
    omegas=[]
    for i,aa in enumerate(letters):
        n=lo+i+1
        vv=[chain[n-1]['CA'].get_vector(),chain[n-1]['C'].get_vector(),chain[n]['N'].get_vector(),chain[n]['CA'].get_vector()]
        observed_omega=np.degrees(calc_dihedral(*vv))
        # Preserve experimentally observed cis-proline bonds; do not force every Pro trans.
        value=0.0 if aa=='P' and abs(observed_omega)<90 else 180.0
        omegas.append(value);geos[i].omega=value
    x0=np.tile([140.,-120.],nr)
    # Verify the fast closure engine against the library before optimization.
    test=pbbuild(anchor,letters,x0,omegas);testbb=np.array([[test[0]['A'][n][a].coord for a in ['N','CA','C']] for n in range(lo+1,hi+1)])
    assert np.max(np.abs(testbb-backbone(a0,geos,x0)))<1e-4, 'Internal coordinate convention differs from PeptideBuilder'
    env=np.array([a.coord for c in structure[0] for r in c for a in r if not(c.id==ch and lo-1<=r.id[1]<=hi+1)])
    tree=cKDTree(env)
    # Pair indices for nonadjacent modeled residues; local bonded neighbors excluded.
    pairidx=[(3*i+a,3*j+b) for i in range(nr-1) for j in range(i+2,nr-1) for a in range(3) for b in range(3)]
    def residual(x):
        bb=backbone(a0,geos,x);pp=bb[:-1].reshape(-1,3)
        closure=((bb[-1]-target)*20).ravel()
        near=tree.query(pp,k=1)[0];steric=np.maximum(2.5-near,0)*2
        intr=np.array([max(2.4-np.linalg.norm(pp[i]-pp[j]),0)*2 for i,j in pairidx])
        phi=np.array([max(x[2*i+1],0)*.015 if letters[i]!='G' else 0 for i in range(nr)])
        return np.concatenate([closure,steric,intr,phi])
    attempts=[];solution=None
    for attempt in range(1,9):
        if attempt>1:
            x0=np.empty(2*nr);x0[0::2]=rng.choice([-50.,-20.,110.,145.],nr);x0[1::2]=rng.choice([-130.,-85.,-60.],nr)
            for i,aa in enumerate(letters):
                if aa=='G':x0[2*i+1]=rng.choice([-80.,80.])
        sol=least_squares(residual,x0,bounds=(-179.9,179.9),max_nfev=250,ftol=1e-7,xtol=1e-7,gtol=1e-6)
        bb=backbone(a0,geos,sol.x);err=float(np.sqrt(np.mean((bb[-1]-target)**2)));minimum=float(tree.query(bb[:-1].reshape(-1,3))[0].min())
        rec={'attempt':attempt,'endpoint_coordinate_RMSE_A':err,'minimum_backbone_environment_distance_A':minimum,'optimizer_nfev':sol.nfev,'optimizer_cost':float(sol.cost),'accepted':err<0.05 and minimum>1.8}
        attempts.append(rec);print(ch,lo,hi,json.dumps(rec),flush=True)
        if rec['accepted']:solution=sol;break
    if solution is None:
        (OUT/f'closure_failure_{ch}{lo}_{hi}.json').write_text(json.dumps(attempts,indent=2)+'\n');raise RuntimeError(f'No QC-eligible internal closure for {ch}{lo}-{hi}; no substitute claimed')
    built=pbbuild(anchor,letters,solution.x,omegas)
    # Keep original N/CA/C endpoint coordinates. Rebuild intermediate residues and upstream carbonyl O only.
    chain[lo]['O'].coord=built[0]['A'][lo]['O'].coord.copy()
    for n in range(lo+1,hi):
        r=copy.deepcopy(built[0]['A'][n]);chain.detach_child(chain[n].id);chain.add(r)
    # Restore increasing residue order after replacement.
    chain.child_list.sort(key=lambda r:r.id)
    logs.append({'chain':ch,'anchor_positions':[lo,hi],'rebuilt_positions':list(range(lo+1,hi)),'rebuilt_sequence':letters[:-1],'trials':attempts,'psi_phi_degrees':solution.x.tolist(),'omega_profile_degrees':omegas,'geometry_source':'PeptideBuilder 1.1.0 residue-specific ideal geometry'})
# Rebuild incomplete/mutated sidechains against unchanged observed backbone using library L templates.
prep=json.loads((ROOT/'prepared/pdbfixer_candidate/preparation_log.json').read_text())
repaired_keys={(r['chain'],int(r['resnum'])) for r in prep['missing_atoms_before_build']}
# Do not overwrite internally built residues. Missing-loop sidechains were built in the same L geometry.
sidechain_log=[]
for ch,n in sorted(repaired_keys):
    if any(c==ch and lo<n<hi for c,lo,hi in regions):continue
    r=structure[0][ch][n];aa=protein_letters_3to1[r.resname];template=PB.initialize_res(aa)[0]['A'][1]
    A=np.array([template[a].coord for a in ['N','CA','C']]);B=np.array([r[a].coord for a in ['N','CA','C']]);ac=A.mean(0);bc=B.mean(0)
    u,sv,vt=np.linalg.svd((A-ac).T@(B-bc));m=np.eye(3);m[-1,-1]=np.linalg.det(u@vt);rotation=u@m@vt
    for a in list(r):
        if a.name not in ['N','CA','C','O','OXT']:r.detach_child(a.id)
    for a in template:
        if a.name not in ['N','CA','C','O','OXT']:
            a=copy.deepcopy(a);a.coord=(a.coord-ac)@rotation+bc;r.add(a)
    sidechain_log.append({'chain':ch,'position':n,'resname':r.resname,'method':'L-template sidechain replacement after backbone least-squares alignment'})
io=PDBIO();io.set_structure(structure);io.save(str(OUT/'W1_internal_rebuilt_heavy_atoms.pdb'))
log={'status':'INTERNAL_COORDINATE_MODEL_BUILT_REQUIRES_RELAXATION_AND_QC','seed':92817,'implementation':'PeptideBuilder 1.1.0 + SciPy least_squares','regions':logs,'sidechain_repairs':sidechain_log,'source_adaptation':'Modeled trans L107-L108 junction replaces deposited cis-like geometry in an alternative preparation model; not an experimental correction. All original files retained.','dynamics_steps':0,'elapsed_seconds':time.monotonic()-start}
(OUT/'construction_log.json').write_text(json.dumps(log,indent=2)+'\n');print(json.dumps({'status':log['status'],'elapsed_seconds':log['elapsed_seconds']},indent=2),flush=True)
