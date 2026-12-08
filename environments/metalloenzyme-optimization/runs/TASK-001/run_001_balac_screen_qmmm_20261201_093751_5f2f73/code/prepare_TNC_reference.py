"""Prepare a bounded WT trinuclear electronic preflight after T1 stationarity.
Imidazole-ring fragments reduce cost. This is not a fitted or validated TNC model.
"""
from pathlib import Path
import json,hashlib
import numpy as np
BASE=Path(__file__).resolve().parents[2];C=BASE/'continuation_chemistry';OUT=C/'TNC_reference_preflight_v1';OUT.mkdir(exist_ok=True)
if (OUT/'model.json').exists():raise SystemExit('TNC input exists; inspect/reuse.')
t1=json.loads((C/'T1_embedded_v3/WT_reference_resume/result.json').read_text());assert t1['T1_conditional_stationarity_accepted']
source=C/'bonded_ro_v1/baLAC_TCCC11368_WT'
lines=[v for v in (source/'prepared.pdb').read_text().splitlines() if v.startswith(('ATOM  ','HETATM'))];p=np.load(source/'prepared_positions.npz')['positions_nm']*10
lookup={(v[21],int(v[22:26]),v[12:16].strip()):i for i,v in enumerate(lines) if v[21] in {'A','M'} and v[22:26].strip().isdigit()}
sites=next(v for v in json.loads((BASE/'raw_outputs/metallation_metrics.json').read_text()) if v['seq_id']=='baLAC_TCCC11368_WT')['sites'][1:]
record=[];donors=[]
for site in sites:
 for d in site['donors']:
    r=d['target_residue']
    names=['CG','ND1','CD2','CE1','NE2','HD2','HE1']+(['HE2'] if d['atom']=='ND1' else ['HD1'])
    for name in names:
        i=lookup[('A',r,name)];v=lines[i]
        record.append({'element':v[76:78].strip().title(),'xyz_A':p[i].tolist(),'chain':'A','residue':r,'atom':name,'source_index':i,'cap':False})
    cg=p[lookup[('A',r,'CG')]];cb=p[lookup[('A',r,'CB')]]
    record.append({'element':'H','xyz_A':(cg+1.09*(cb-cg)/np.linalg.norm(cb-cg)).tolist(),'chain':'A','residue':r,'atom':'HCGCAP','source_index':None,'cap':True})
    donors.append({'site':site['site'],'residue':r,'atom':d['atom'],'ligand_index':next(i for i,a in enumerate(record) if a['residue']==r and a['atom']==d['atom']),'reference_homolog_distance_A':d['template_distance_A']})
for r,names in [(602,['CU']),(603,['CU']),(604,['CU']),(605,['O1','H1']),(606,['O1','H1'])]:
 for name in names:
    i=lookup[('M',r,name)];v=lines[i];record.append({'element':v[76:78].strip().title(),'xyz_A':p[i].tolist(),'chain':'M','residue':r,'atom':name,'source_index':i,'cap':False})
Z={'H':1,'C':6,'N':7,'O':8,'Cu':29};ne=sum(Z[a['element']] for a in record)-4
assert ne%2==1 and len(donors)==8
xyz=np.array([a['xyz_A'] for a in record]);dist=np.linalg.norm(xyz[:,None]-xyz[None,:],axis=-1);np.fill_diagonal(dist,np.inf);assert dist.min()>.65
cu={r:next(i for i,a in enumerate(record) if a['residue']==r and a['atom']=='CU') for r in [602,603,604]}
for d in donors:
 r={'T3a':602,'T3b':603,'T2':604}[d['site']];d['copper_index']=cu[r];d['initial_distance_A']=float(np.linalg.norm(xyz[d['ligand_index']]-xyz[cu[r]]))
model={'model_id':'WT_TNC_imidazole_electronic_preflight_v1','atoms':record,'atom_count':len(record),'charge':4,'electron_count':ne,'spin_2S_preflight':3,'multiplicity_preflight':4,'donors':donors,'copper_indices':cu,'preflight_scope':'One high-spin quartet single point on explicitly capped TNC; does not select the physical resting spin state or produce a force field','chemical_hypothesis':'Three Cu(II), eight neutral imidazole donors with original donor-compatible H tautomer, one T3 bridging hydroxide and one terminal T2 hydroxide','state_alternatives_not_resolved':['Antiferromagnetically coupled broken-symmetry doublet versus quartet; spin-localization/SCF stability checks needed','Terminal T2 water instead of hydroxide changes this fragment charge from +4 to +5 and adds H','Oxygen/water protonation, second-shell acid states and redox-state populations at pH5 remain uncertain'],'boundary':'Histidines truncated at CG-CB with H toward CB. No optimization, environment embedding or restraints evaluated in this preflight. No gas-phase optimum will be adopted as the protein model.','method':{'functional':'B3LYP','basis':'def2-SVP','grid_level':3,'SCF_tolerance_Eh':1e-8,'maximum_SCF_cycles':100,'maximum_wall_seconds':1200,'threads':6,'memory_MB':10000,'backend':'density-fitted unrestricted GPU4PySCF','dispersion':'two-body D3BJ, applied to converged energy only'},'required_before_complete_WT':['T1 boundary sensitivity/curvature/consistent charges and bonded terms','TNC broken-symmetry and protonation assessment with protein context','TNC Hessian/angle/bond constants and compatible ligand/oxygen charge fit','Jointly consistent four-copper WT topology, numerical audits and unchanged WT relaxation/stability gate'],'T1_gate_source':'T1_embedded_v3/WT_reference_resume/result.json','whole_WT_preparation_passed':False,'parameter_set_ready':False,'source_hashes':{str(v.relative_to(BASE)):hashlib.sha256(v.read_bytes()).hexdigest() for v in [source/'prepared.pdb',source/'prepared_positions.npz',C/'T1_embedded_v3/WT_reference_resume/result.json']}}
(OUT/'model.json').write_text(json.dumps(model,indent=2)+'\n');(OUT/'initial.xyz').write_text(str(len(record))+'\nWT TNC q=+4 quartet electronic preflight; not physical ground-state assignment\n'+''.join(f"{a['element']} {a['xyz_A'][0]:.10f} {a['xyz_A'][1]:.10f} {a['xyz_A'][2]:.10f}\n" for a in record))
print(json.dumps({'atoms':len(record),'electrons':ne,'charge':4,'preflight_multiplicity':4,'minimum_interatomic_distance_A':float(dist.min()),'output':str(OUT)},indent=2))
