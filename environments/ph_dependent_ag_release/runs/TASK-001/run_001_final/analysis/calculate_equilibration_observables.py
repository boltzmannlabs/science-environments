"""Stream frozen CDR metrics from whole preparation XTC, using each frame's box."""
from pathlib import Path
import argparse,csv,hashlib,itertools,json
import numpy as np
from MDAnalysis.coordinates.XTC import XTCReader
from openmm.app import PDBFile
from openmm import unit
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_stability_pilot';S=R/'software_validation/cph_w1_smoke'
a=argparse.ArgumentParser();a.add_argument('--trajectory',required=True);a.add_argument('--output',required=True);a.add_argument('--phase',required=True);a.add_argument('--pH',type=float,required=True);args=a.parse_args()
selpath=R/'analysis/non_md/frozen_metric_selections.json';sel=json.loads(selpath.read_text());audit=json.loads((S/'topology_identity_audit.json').read_text());resmap={(x['chain'],x['simulation_resnr']):x['polymer_position'] for x in audit['residue_map']};index={};offset=0
for ch in ['L','H']:
    section=None;count=0
    for line in (D/('topol_Protein_chain_'+ch+'.itp')).read_text().splitlines():
        line=line.split(';')[0].strip()
        if line.startswith('['):section=line.strip('[] ').strip();continue
        fields=line.split()
        if section=='atoms' and fields and not line.startswith('#'):
            count+=1;index[ch,resmap[ch,int(fields[2])],fields[4]]=offset+int(fields[0])-1
    offset+=count
keys={tuple(k) for field in ['RMSD_atom_keys','alignment_atom_keys','HCDR3_COM_atom_keys','LCDR3_COM_atom_keys'] for k in sel[field]};assert all(k in index for k in keys)
keys=sorted(keys,key=lambda k:index[k]);positions={k:i for i,k in enumerate(keys)};atoms=np.array([index[k] for k in keys])
align=np.array([positions[tuple(k)] for k in sel['alignment_atom_keys']]);cdr=np.array([positions[tuple(k)] for k in sel['RMSD_atom_keys']]);H=np.array([positions[tuple(k)] for k in sel['HCDR3_COM_atom_keys']]);L=np.array([positions[tuple(k)] for k in sel['LCDR3_COM_atom_keys']]);chL=np.array([i for i,k in enumerate(keys) if k[0]=='L']);hframe=np.array([i for i in align if keys[i][0]=='H']);lframe=np.array([i for i in align if keys[i][0]=='L'])
parent=PDBFile(str(R/'inputs/parent_HL.pdb'));xyz=np.array(parent.positions.value_in_unit(unit.angstrom));ref={(x.residue.chain.id,int(x.residue.id),x.name):xyz[x.index] for x in parent.topology.atoms()};reference=np.array([ref[k] for k in keys]);element={'N':'N','CA':'C','C':'C','O':'O'};mass=np.array([sel['atomic_masses_Da'][element[k[2]]] for k in keys])
def fit(A,B):
    ac=A.mean(0);bc=B.mean(0);u,_,vt=np.linalg.svd((A-ac).T@(B-bc));fix=np.eye(3);fix[-1,-1]=np.linalg.det(u@vt);return u@fix@vt,ac,bc
rot=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]]);test=reference@rot+np.array([5.,-3.,1.]);Q,ac,bc=fit(test[align],reference[align]);assert np.max(np.abs((test-ac)@Q+bc-reference))<1e-8
neighbors=np.array(list(itertools.product([-1,0,1],repeat=3)));output=Path(args.output);count=0;first=None;last=None
with output.open('w',newline='') as f,XTCReader(args.trajectory) as reader:
    assert reader.n_atoms==84956
    writer=csv.writer(f);writer.writerow(['stage','pH','frame','time_ps','CDR_backbone_RMSD_A','HCDR3_LCDR3_backbone_COM_distance_A'])
    for ts in reader:
        coord=np.asarray(ts.positions[atoms],dtype=np.float64);box=np.asarray(ts.triclinic_dimensions,dtype=np.float64);assert np.linalg.det(box)>0
        delta=coord[lframe].mean(0)-coord[hframe].mean(0);base=np.rint(delta@np.linalg.inv(box));shifts=(base+neighbors)@box;shift=shifts[np.argmin(np.sum((delta-shifts)**2,axis=1))];coord[chL]-=shift
        Q,ac,bc=fit(coord[align],reference[align]);aligned=(coord-ac)@Q+bc;rms=float(np.sqrt(np.mean(np.sum((aligned[cdr]-reference[cdr])**2,axis=1))));distance=float(np.linalg.norm(np.average(coord[H],axis=0,weights=mass[H])-np.average(coord[L],axis=0,weights=mass[L])));assert np.isfinite([rms,distance]).all()
        writer.writerow([args.phase+'_PREPARATION_ONLY',args.pH,count,float(ts.time),rms,distance]);count+=1;first=float(ts.time) if first is None else first;last=float(ts.time)
record={'scope':'Preparation metrics only; no PMF, equilibrium pH comparison or production inference','pH':args.pH,'phase':args.phase,'frames':count,'first_time_ps':first,'last_time_ps':last,'frozen_selections_sha256':hashlib.sha256(selpath.read_bytes()).hexdigest(),'alignment_atom_count':len(align),'CDR_RMSD_atom_count':len(cdr),'whole_trajectory_required':True,'per_frame_box_used':True,'periodic_image':'Nearest triclinic H/L framework image on each native whole-molecule frame','rigid_transform_test':True,'output_csv':str(output),'GaMD':False}
output.with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
