"""Independent representation and numerical checks, not predictor qualification."""
from pathlib import Path
import json,math,hashlib,sys,importlib.util
from collections import Counter
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors
from Bio.PDB.vectors import Vector,calc_angle
O=Path(__file__).parent
T=json.loads(Path('<ENV_ROOT>/runs/TASK-003/run_20261203T105139Z/attempts/prepare/13444bf7d6e74fa097118a1bae05ef84-executor/task.json').read_text())
a=json.loads((O/'input_audit.json').read_text())
def canonical(smiles):
 m=Chem.MolFromSmiles(smiles)
 assert m is not None
 for atom in m.GetAtoms():atom.SetAtomMapNum(0)
 return Chem.MolToSmiles(m)
checks=[]
def check(name,payload,ok):checks.append({'check':name,'observed':payload,'satisfied':bool(ok),'scope':'input preparation only'})
products=a['chemical_graph_preparation']['hydrolysis_products']['mapped_smiles']
actual=set(canonical(products).split('.'))
expected={canonical('O=C([O-])Cc1ccccc1'),canonical('Cc1cc(=O)oc2cc(O)ccc12')}
check('product_identity_independent_SMILES',{'observed':sorted(actual),'expected':sorted(expected)},actual==expected)
# Exact composition and charge balance including the explicitly buffered proton.
def counts(smiles):
 m=Chem.AddHs(Chem.MolFromSmiles(smiles));return Counter(x.GetSymbol() for x in m.GetAtoms()),Chem.GetFormalCharge(m)
lc,lq=counts(a['chemical_graph_preparation']['substrate']['mapped_smiles']+'.O')
rc,rq=counts(products+'.[H+]')
check('element_and_charge_balance',{'reactants':dict(lc),'products':dict(rc),'reactant_charge':lq,'product_charge':rq},lc==rc and lq==rq)
coords={}
for l in Path(T['input_files'][2]['path']).read_text().splitlines():
 if l.startswith(('ATOM  ','HETATM')):coords[l[21],int(l[22:26]),l[12:16].strip()]=Vector(float(l[30:38]),float(l[38:46]),float(l[46:54]))
bio_angle=math.degrees(calc_angle(coords['A',58,'OG'],coords['A',84,'NE2'],coords['A',84,'CE1']))
np_angle=json.loads((O/'geometry_raw.json').read_text())[0]['value']
check('independent_angle_implementation',{'biopython_degrees':bio_angle,'numpy_degrees':np_angle,'absolute_difference':abs(bio_angle-np_angle),'tolerance_degrees':1e-10},abs(bio_angle-np_angle)<1e-10)
# Explicitly synthetic arithmetic control; not molecular or candidate evidence.
control=math.degrees(calc_angle(Vector(1,0,0),Vector(0,0,0),Vector(0,1,0)))
check('synthetic_right_angle_control',{'degree':control,'fixture':'synthetic analytical vectors, not an enzyme'},abs(control-90)<1e-10)
check('all_conformer_names_and_finiteness',{'count':a['conformer_count']},all(x['finite'] and x['atom_names_match'] and not x['duplicate_keys'] for x in a['conformer_audit']))
# Ensure no source protected atom coordinate/label was changed in extracted motif.
src=Path(T['input_files'][2]['path']).read_text().splitlines()
prepared=(O/'protected_motif_source_labels.pdb').read_text().splitlines()
check('source_coordinate_label_preservation',{'record_count':sum(l.startswith(('ATOM  ','HETATM')) for l in prepared)},all(l in src for l in prepared if l.startswith(('ATOM  ','HETATM'))))
spec=importlib.util.spec_from_file_location('contracts',Path(T['environment_snapshot'])/'src/contracts.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
for name,schema in [('resolved_request.json','request.schema.json'),('generation_profile.json','generation.schema.json')]:
 if (O/name).exists():
  value=json.loads((O/name).read_text());c.schema_check(value,schema);c.verify_nested(value,Path(T['run_dir']));check('schema_and_nested_hashes_'+name,'validated by frozen runtime',True)
r={'checks':checks,'all_satisfied':all(x['satisfied'] for x in checks),'not_qualified':['generation_backend','sequence_refinement','folding_method','state_ensemble_method','chemical_energy_method'],'scope':'A satisfied check validates only the named input representation or arithmetic method; it cannot establish generator readiness, catalytic performance or any final physical gate.'}
(O/'preparation_validation_raw.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print(json.dumps(r,indent=2))
sys.exit(0 if r['all_satisfied'] else 2)
