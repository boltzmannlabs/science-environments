"""Exercise frozen CDR observables on short pilot frames, never production/PMF."""
from pathlib import Path
import json,csv,re,subprocess,os,itertools,hashlib
import numpy as np
from openmm.app import PDBFile
from openmm import unit
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_stability_pilot';S=R/'software_validation/cph_w1_smoke';G=R/'tooling/gromacs_cph_install/bin/gmx'
selpath=R/'analysis/non_md/frozen_metric_selections.json';sel=json.loads(selpath.read_text());audit=json.loads((S/'topology_identity_audit.json').read_text())
resmap={(x['chain'],x['simulation_resnr']):x['polymer_position'] for x in audit['residue_map']};index={};offset=0
for ch in ['L','H']:
    section=None;count=0
    for line in (D/('topol_Protein_chain_'+ch+'.itp')).read_text().splitlines():
        line=line.split(';')[0].strip()
        if line.startswith('['):section=line.strip('[] ').strip();continue
        fields=line.split()
        if section=='atoms' and fields and not line.startswith('#'):
            local=int(fields[0]);count+=1;index[ch,resmap[ch,int(fields[2])],fields[4]]=offset+local
    offset+=count
keys={tuple(k) for field in ['RMSD_atom_keys','alignment_atom_keys','HCDR3_COM_atom_keys','LCDR3_COM_atom_keys'] for k in sel[field]};assert all(k in index for k in keys)
keys=sorted(keys,key=lambda k:index[k]);positions={k:i for i,k in enumerate(keys)};atoms=[index[k] for k in keys]
ndx=D/'frozen_observable_atoms.ndx';ndx.write_text('[ OBSERVABLE_ATOMS ]\n'+'\n'.join(' '.join(str(x) for x in atoms[i:i+15]) for i in range(0,len(atoms),15))+'\n')
align=np.array([positions[tuple(k)] for k in sel['alignment_atom_keys']]);cdr=np.array([positions[tuple(k)] for k in sel['RMSD_atom_keys']]);H=np.array([positions[tuple(k)] for k in sel['HCDR3_COM_atom_keys']]);L=np.array([positions[tuple(k)] for k in sel['LCDR3_COM_atom_keys']]);chL=np.array([i for i,k in enumerate(keys) if k[0]=='L']);hframe=np.array([i for i in align if keys[i][0]=='H']);lframe=np.array([i for i in align if keys[i][0]=='L'])
parent=PDBFile(str(R/'inputs/parent_HL.pdb'));xyz=np.array(parent.positions.value_in_unit(unit.angstrom));ref={(a.residue.chain.id,int(a.residue.id),a.name):xyz[a.index] for a in parent.topology.atoms()};reference=np.array([ref[k] for k in keys]);masses=sel['atomic_masses_Da'];element={'N':'N','CA':'C','C':'C','O':'O'};mass=np.array([masses[element[k[2]]] for k in keys])
def fit(A,B):
    ac=A.mean(0);bc=B.mean(0);u,_,vt=np.linalg.svd((A-ac).T@(B-bc));fix=np.eye(3);fix[-1,-1]=np.linalg.det(u@vt);return u@fix@vt,ac,bc
rot=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]]);test=reference@rot+np.array([5.,-3.,1.]);Q,ac,bc=fit(test[align],reference[align]);assert np.max(np.abs((test-ac)@Q+bc-reference))<1e-8
v=np.array([float(x) for x in (D/'min1.gro').read_text().splitlines()[-1].split()]);box=(np.array([[v[0],v[3],v[4]],[v[5],v[1],v[6]],[v[7],v[8],v[2]]]) if len(v)==9 else np.diag(v))*10;invbox=np.linalg.inv(box);neighbors=np.array(list(itertools.product([-1,0,1],repeat=3)))
rows=[];extract=[];E=os.environ.copy();E['OMP_NUM_THREADS']='4'
for phi,stem,W in [(6.,'pilot6',D),(7.4,'pilot74',D/'pH7_4')]:
    gate=json.loads((W/(stem+'_diagnostics.json')).read_text());assert gate['all_declared_short_pilot_screens_met']
    for label,args,stdin in [('whole',['trjconv','-f',stem+'.xtc','-s',stem+'.tpr','-o',stem+'_whole.xtc','-pbc','whole'],'System\n'),('extract',['traj','-f',stem+'_whole.xtc','-s',stem+'.tpr','-n',str(ndx),'-ox',stem+'_observable_coords.xvg','-fp','-nojump'],'0\n')]:
        p=subprocess.run([str(G),*args],cwd=W,env=E,input=stdin,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60);(W/(stem+'_'+label+'.stdout.log')).write_text(p.stdout);assert p.returncode==0,p.stdout[-3000:]
    data=np.array([[float(x) for x in line.split()] for line in (W/(stem+'_observable_coords.xvg')).read_text().splitlines() if line.strip() and not line.startswith(('#','@'))]);assert data.shape==(51,1+3*len(keys));assert np.isfinite(data).all()
    for i,row in enumerate(data):
        coord=row[1:].reshape(-1,3)*10
        delta=coord[lframe].mean(0)-coord[hframe].mean(0);base=np.rint(delta@invbox);shifts=(base+neighbors)@box;shift=shifts[np.argmin(np.sum((delta-shifts)**2,axis=1))];coord[chL]-=shift
        Q,ac,bc=fit(coord[align],reference[align]);aligned=(coord-ac)@Q+bc
        rms=float(np.sqrt(np.mean(np.sum((aligned[cdr]-reference[cdr])**2,axis=1))));distance=float(np.linalg.norm(np.average(coord[H],axis=0,weights=mass[H])-np.average(coord[L],axis=0,weights=mass[L])))
        rows.append({'stage':'PILOT_DIAGNOSTIC_ONLY','pH':phi,'trajectory':stem,'frame':i,'time_ps':float(row[0]),'CDR_backbone_RMSD_A':rms,'HCDR3_LCDR3_backbone_COM_distance_A':distance})
    extract.append({'pH':phi,'frames':len(data),'coordinate_extraction':str(W/(stem+'_observable_coords.xvg'))})
with (D/'pilot_coordinate_timeseries.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
record={'scope':'Exercise the previously frozen observable implementation on pilot trajectories only; no equilibrium inference, PMF or production result','frozen_selections':str(selpath),'frozen_selections_sha256':hashlib.sha256(selpath.read_bytes()).hexdigest(),'alignment_atom_count':len(align),'CDR_RMSD_atom_count':len(cdr),'extracted_atom_count':len(keys),'frames_total':len(rows),'per_pilot':extract,'periodic_handling':'Native whole-molecule reconstruction, no-jump extraction, then nearest triclinic H/L framework image before joint alignment','RMSD':'Original frozen unweighted backbone RMSD after joint variable framework fit to input parent','COM':'Original frozen loop backbone selections and explicit frozen atomic masses','rigid_transform_unit_test':True,'native_XTC_coordinate_precision_nm':.001,'unbiased_PMF_calculated':False}
(D/'pilot_observable_implementation.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
