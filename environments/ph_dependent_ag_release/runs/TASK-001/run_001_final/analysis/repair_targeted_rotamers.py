"""Targeted rotamer repair with fixed backbone and predeclared local clash guards."""
import os,json,math,time,csv,io
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'prepared/targeted_rotamers';OUT.mkdir(exist_ok=True)
os.environ['MMTBX_CCP4_MONOMER_LIB']=str(ROOT/'tooling/standard_monomers')
import iotbx.pdb
from cctbx.array_family import flex
from mmtbx.monomer_library import server
from mmtbx.rotamer.rotamer_eval import RotamerEval
from mmtbx.rotamer.sidechain_angles import SidechainAngles
from Bio.PDB.vectors import Vector,calc_dihedral
from scipy.spatial.transform import Rotation
from mmtbx.validation.rotalyze import rotalyze
from mmtbx.validation.ramalyze import ramalyze
from openmm.app import PDBFile
from openmm import unit
path=ROOT/'prepared/cctbx_refined/W1_geometry.pdb'
h=iotbx.pdb.input(file_name=str(path)).construct_hierarchy();h.atoms().reset_i_seq()
mon=server.server();rv=RotamerEval(mon_lib_srv=mon);angle_library=SidechainAngles(False)
def library_candidates(ag):
    atoms=list(ag.atoms());names={a.name.strip():i for i,a in enumerate(atoms)}
    original=np.array([a.xyz for a in atoms],dtype=float);aa=ag.resname.lower()
    modes=angle_library.get_rotamers(ag.resname) or {}
    for label,targets in sorted(modes.items()):
        positions=original.copy()
        for number,target in enumerate(targets,1):
            key=aa+'.chi'+str(number)
            quad=[names[a.strip()] for a in angle_library.atomsForAngle[key]]
            if key in angle_library.atomsMoveWithAngle:
                moving=[names[a.strip()] for a in angle_library.atomsMoveWithAngle[key] if a.strip() in names]
            else:
                # Some terminal chis (e.g. SER) lack explicit moving-atom lists.
                # Resolve their distal bonded component from the real topology.
                chain=ag.parent().parent().id.strip();pos=int(ag.parent().resseq)
                gi={j:keys[chain,pos,a.name.strip()] for j,a in enumerate(atoms)}
                root=gi[quad[2]];blocked={gi[quad[1]]};visited={root};front={root}
                while front:
                    front={k for j in front for k in adj[j]}-visited-blocked
                    visited|=front
                assert all(pa[j].residue.chain.id==chain and int(pa[j].residue.id)==pos for j in visited)
                moving=[j for j,g in gi.items() if g in visited]
            current=math.degrees(calc_dihedral(*[Vector(*positions[i]) for i in quad]))
            delta=(target-current+180)%360-180
            axis=positions[quad[2]]-positions[quad[1]];axis/=np.linalg.norm(axis)
            origin=positions[quad[2]].copy();before=positions.copy()
            positions[moving]=Rotation.from_rotvec(np.radians(delta)*axis).apply(positions[moving]-origin)+origin
            after=math.degrees(calc_dihedral(*[Vector(*positions[i]) for i in quad]))
            if abs((after-target+180)%360-180)>1e-4:
                # Verify convention explicitly; never accept a wrong rotation silently.
                positions=before
                positions[moving]=Rotation.from_rotvec(-np.radians(delta)*axis).apply(positions[moving]-origin)+origin
                after=math.degrees(calc_dihedral(*[Vector(*positions[i]) for i in quad]))
                assert abs((after-target+180)%360-180)<1e-4,(ag.resname,number,target,after)
        yield label,positions

p=PDBFile(str(path));pa=list(p.topology.atoms());px=np.asarray(p.positions.value_in_unit(unit.angstrom));keys={(a.residue.chain.id,int(a.residue.id),a.name):a.index for a in pa}
adj={i:set() for i in range(len(pa))}
for a,b in p.topology.bonds():adj[a.index].add(b.index);adj[b.index].add(a.index)
excluded={}
for i in range(len(pa)):
    visited={i};front={i}
    for d in range(3):front={k for j in front for k in adj[j]}-visited;visited|=front
    excluded[i]=visited
radii={'C':1.7,'N':1.55,'O':1.52,'S':1.8};rad=np.array([radii[a.element.symbol] for a in pa])
xyz=px.copy();groups={(c.id.strip(),int(rg.resseq)):rg.atom_groups()[0] for m in h.models() for c in m.chains() for rg in c.residue_groups()}
# All original outliers are declared before repair; no MD or pH objective is consulted.
initial=rotalyze(pdb_hierarchy=h,outliers_only=True,out=io.StringIO(),quiet=True)
targets=sorted((x.chain_id.strip(),int(x.resseq)) for x in initial.results)
policy={'candidate_library':'CCTBX embedded SidechainAngles named rotamers; exact chi-axis rotations, verified against target dihedrals','validation':'CCTBX Top8000 rotamer evaluator; only non-outlier candidates eligible','backbone':'Every N/CA/C/O/OXT atom held exactly fixed','residues':targets,'passes':2,'heavy_vdw_radii_A':radii,'soft_overlap_cutoff_A':0.4,'hard_overlap_cutoff_A':0.7,'covalent_exclusions':'Pairs separated by up to three bonds excluded','selection':'Reject any increase in hard overlap count; for equal hard count reject increased squared soft overlap; choose minimum displacement among equivalent packing scores. Retain original if no eligible candidate.','scope':'Static sidechain repair only; no affinity, pH, MD or free-energy inference'}
(OUT/'selection_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
logs=[];start=time.monotonic()
for pass_id in range(1,3):
    changed=0
    for key in targets:
        ag=groups[key]
        if rv.evaluate_residue(ag)!='OUTLIER':continue
        atoms=list(ag.atoms());names=[a.name.strip() for a in atoms];indices=np.array([keys[key[0],key[1],n] for n in names]);original=np.array([a.xyz for a in atoms],dtype=float)
        side=[j for j,n in enumerate(names) if n not in ['N','CA','C','O','OXT']];back=[j for j,n in enumerate(names) if n in ['N','CA','C','O','OXT']]
        env=[j for j,a in enumerate(pa) if (a.residue.chain.id,int(a.residue.id))!=key];env=np.array(env)
        valid=np.array([[j not in excluded[int(indices[i])] for j in env] for i in side])
        def pack(positions):
            d=np.sqrt(np.sum((positions[side,None,:]-xyz[env][None,:,:])**2,axis=-1));overlap=rad[indices[side]][:,None]+rad[env][None,:]-d
            hard=int(np.sum((overlap>.7)&valid));soft=float(np.sum(np.maximum(overlap-.4,0)**2*valid));return hard,soft
        origpack=pack(original);best=None;total=0;eligible=0
        iterator=library_candidates(ag)
        for label,sites in iterator:
            total+=1;candidate=np.array(list(sites),dtype=float)
            # Always preserve the exact input backbone, even if the library rounds it.
            candidate[back]=original[back]
            for a,coord in zip(atoms,candidate):a.xyz=tuple(coord)
            if rv.evaluate_residue(ag) in (None,'OUTLIER'):continue
            score=pack(candidate)
            if score[0]>origpack[0] or (score[0]==origpack[0] and score[1]>origpack[1]+1e-6):continue
            eligible+=1;displacement=float(np.mean(np.sum((candidate[side]-original[side])**2,axis=1)))
            ranking=(score[0],score[1],displacement,str(label))
            if best is None or ranking<best[0]:best=(ranking,candidate.copy(),str(label))
        for a,coord in zip(atoms,original):a.xyz=tuple(coord)
        entry={'pass':pass_id,'chain':key[0],'position':key[1],'resname':ag.resname,'candidates_tested':total,'candidates_eligible':eligible,'packing_before':list(origpack)}
        if best is None:entry['status']='RETAINED_NO_QC_ELIGIBLE_ALTERNATIVE'
        else:
            for a,coord in zip(atoms,best[1]):a.xyz=tuple(coord)
            xyz[indices]=best[1];changed+=1;entry.update({'status':'REPAIRED','rotamer':best[2],'packing_after':list(pack(best[1])),'mean_squared_sidechain_shift_A2':best[0][2]})
        logs.append(entry);print(json.dumps(entry),flush=True)
    if changed==0:break
output=OUT/'W1_targeted_rotamers.pdb';h.write_pdb_file(file_name=str(output))
final=rotalyze(pdb_hierarchy=h,outliers_only=True,out=io.StringIO(),quiet=True);rama=ramalyze(pdb_hierarchy=h,outliers_only=True,out=io.StringIO(),quiet=True)
# Verify exact backbone preservation against the input PDB at serialized precision.
reread=PDBFile(str(output));rr={(a.residue.chain.id,int(a.residue.id),a.name):np.array(reread.positions[a.index].value_in_unit(unit.angstrom)) for a in reread.topology.atoms()}
maxshift=max(float(np.linalg.norm(rr[k]-px[i])) for k,i in keys.items() if k[2] in ['N','CA','C','O','OXT']);assert maxshift<.001
result={'status':'TARGETED_STATIC_REPAIR_EXECUTED_REQUIRES_INDEPENDENT_VALIDATION','input':str(path),'output':str(output),'before_rotamer_outliers':len(initial.results),'after_rotamer_outliers':len(final.results),'remaining_rotamer_positions':[(x.chain_id.strip(),int(x.resseq)) for x in final.results],'ramachandran_outliers':len(rama.results),'maximum_backbone_shift_A':maxshift,'logs':logs,'elapsed_seconds':time.monotonic()-start,'dynamics_steps':0}
(OUT/'targeted_repair_log.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='logs'},indent=2),flush=True)
