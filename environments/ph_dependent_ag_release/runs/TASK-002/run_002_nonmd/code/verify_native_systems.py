"""Independent read-back of the ten selected static systems and parameter identities."""
from pathlib import Path
import csv,json,hashlib,datetime,xml.etree.ElementTree as E
import numpy as np
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile
B=Path('.');R=B/'runs/TASK-002/run_002_nonmd';O=B/'results/TASK-002/run_002_nonmd';C=B/'config/tasks/TASK-002/run_002_nonmd'
manifest=json.loads((C/'evaluation_manifest.json').read_text());records=[]
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V','HIE':'H','HID':'H','HIP':'H','GLH':'E','ASH':'D','CYX':'C'}
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
prepared={m:json.loads((R/'prepared'/m/'preparation.json').read_text())['sequences'] for m in ['parent','T89D','Q90E','I93H','Q90E_I93H']}
for label,folder in manifest['selected_preparation_paths'].items():
 d=Path(folder);v=json.loads((d/'verification.json').read_text());member=v['member'];condition=v['condition']
 system=mm.XmlSerializer.deserialize((d/'system_preparation.xml').read_text());nb=next(f for f in system.getForces() if isinstance(f,mm.NonbondedForce));assert nb.getNonbondedMethod()==mm.NonbondedForce.PME
 p=PDBFile(str(d/'solvated_minimized.pdb'));assert p.topology.getNumAtoms()==system.getNumParticles()
 topseq={ch.id:''.join(AA[r.name] for r in ch.residues() if r.id!='500') for ch in p.topology.chains() if ch.id in ['H','L']};assert topseq==prepared[member]
 caps=[r for r in p.topology.residues() if r.id=='500' and r.chain.id in ['H','L']];assert len(caps)==2
 cap_checks=[]
 for res in caps:
  atoms=list(res.atoms());assert sorted(a.element.symbol for a in atoms)==['H','H','N']
  nitrogen=next(a for a in atoms if a.element.symbol=='N');neighbors=[z if a is nitrogen else a for a,z in p.topology.bonds() if a is nitrogen or z is nitrogen]
  assert sorted(a.element.symbol for a in neighbors)==['C','H','H']
  charge=float(sum(nb.getParticleParameters(a.index)[0].value_in_unit(u.elementary_charge) for a in atoms));assert abs(charge)<1e-8
  cap_checks.append({'chain':res.chain.id,'native_name':res.name,'N_neighbors_elements':sorted(a.element.symbol for a in neighbors),'charge_e':charge})
 ss=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id) for a,z in p.topology.bonds() if a.name==z.name=='SG'];assert len(ss)==4
 water=next(r for r in p.topology.residues() if r.name=='HOH');water_values={a.name:float(nb.getParticleParameters(a.index)[0].value_in_unit(u.elementary_charge)) for a in water.atoms()};assert abs(water_values['O']+.834)<1e-8 and abs(water_values['H1']-.417)<1e-8 and abs(water_values['H2']-.417)<1e-8
 assert all(system.getParticleMass(i).value_in_unit(u.dalton)>0 for i in range(system.getNumParticles()))
 state_path=Path(v.get('state_path',d/'minimized_state.xml'));state=mm.XmlSerializer.deserialize(state_path.read_text());assert state.getTime().value_in_unit(u.picosecond)==0
 assert np.isfinite(state.getPositions(asNumpy=True).value_in_unit(u.nanometer)).all()
 assert v['new_MD_steps']==0 and v['initial_minimum_clearance_nm']>=1.5-1e-6
 # Every native, imposed residue charge is already in the per-system registry; verify frozen non-target states below.
 records.append({'member':member,'condition':condition,'topology_sequence_identity_verified':True,'amide_caps':cap_checks,'disulfide_bonds':ss,'water_partial_charges_e':water_values,'nonbonded_method':'PME','constraints':system.getNumConstraints(),'all_physical_masses_positive':True,'new_MD_steps':0,'context_time_ps':0.,'system_path':str(d/'system_preparation.xml'),'system_sha256':sha(d/'system_preparation.xml'),'coordinate_path':str(d/'solvated_minimized.pdb'),'coordinate_sha256':sha(d/'solvated_minimized.pdb'),'state_path':str(state_path),'state_sha256':sha(state_path)})
assert len(records)==10
registry=list(csv.DictReader((O/'imposed_charge_registry.csv').open()));frozen={}
for row in registry:
 if row['imposed_site']=='True':continue
 key=(row['member'],row['chain'],row['coordinate_number']);frozen.setdefault(key,{})[row['condition']]=float(row['native_residue_partial_charge_sum_e'])
assert all(set(v)=={'ph50','ph74'} and abs(v['ph50']-v['ph74'])<1e-8 for v in frozen.values())
ff_dir=Path(mm.__file__).parent/'app/data'
ff={str(ff_dir/name):sha(ff_dir/name) for name in ['amber14/protein.ff14SB.xml','amber14/tip3p.xml']}
result={'verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selected_system_count':len(records),'members':len(prepared),'new_MD_steps':0,'frozen_non_target_residue_charge_pairs_verified':len(frozen),'force_field_file_sha256':ff,'systems':records,'scope':'Native topology, sequence, cap, water, mass, state and parameter read-back; not equilibration, full minimization convergence or biological hypothesis validation.'}
(O/'native_system_validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='systems'},indent=2))
