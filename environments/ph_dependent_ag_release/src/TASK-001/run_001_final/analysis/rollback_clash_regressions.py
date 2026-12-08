"""Conservatively revert changed sidechains implicated in new all-atom clash pairs."""
from pathlib import Path
import json,csv,hashlib,io,os
import numpy as np
R=Path(__file__).resolve().parents[1];O=R/'prepared/clash_rollback';O.mkdir(exist_ok=True)
D=Path('<external validation workspace>')
os.environ['MMTBX_CCP4_MONOMER_LIB']=str(R/'tooling/standard_monomers')
import iotbx.pdb
from mmtbx.validation.rotalyze import rotalyze
from mmtbx.validation.ramalyze import ramalyze
before=D/'molprobity_6b00303b4eb6cc87f0e22045/raw_json/W1_geometry/clashscore2.json'
after=D/'molprobity_6b003d6f8113790ff9a8bdd2/raw_json/W1_targeted_rotamers/clashscore2.json'
def pair(row):
    return tuple(sorted([(row['chain_id'].strip(),int(row['resseq']),row['name'].strip()),(row['target_chain_id'].strip(),int(row['target_resseq']),row['target_name'].strip())]))
b=json.loads(before.read_text())['outlier_results'];a=json.loads(after.read_text())['outlier_results']
bpairs={pair(x) for x in b};apairs={pair(x) for x in a};new=apairs-bpairs
repair=json.loads((R/'prepared/targeted_rotamers/targeted_repair_log.json').read_text())
changed={(x['chain'],x['position']) for x in repair['logs'] if x['status']=='REPAIRED'}
rollback={atom[:2] for p in new for atom in p if atom[:2] in changed}
policy={'scope':'One conservative rollback candidate; all original candidates retained','rule':'Revert each previously changed sidechain touching an atom-identified clash pair absent from the preceding independently validated structure','hydrogen_caveat':'Reduce2 can reorganize hydrogens; pair differences identify implicated residues, not proof of causal attribution','no_new_mutations':True,'backbone_fixed':True,'maximum_new_validation_jobs':1}
(O/'selection_policy.json').write_text(json.dumps(policy,indent=2)+'\n')
old_h=iotbx.pdb.input(file_name=str(R/'prepared/cctbx_refined/W1_geometry.pdb')).construct_hierarchy()
h=iotbx.pdb.input(file_name=str(R/'prepared/targeted_rotamers/W1_targeted_rotamers.pdb')).construct_hierarchy()
def index(h):return {(ch.id.strip(),int(r.resseq),at.name.strip()):at for m in h.models() for ch in m.chains() for r in ch.residue_groups() for at in r.atoms()}
old=index(old_h);current=index(h);original_backbone={k:at.xyz for k,at in current.items() if k[2] in ['N','CA','C','O','OXT']}
for k,at in current.items():
    if k[:2] in rollback and k[2] not in ['N','CA','C','O','OXT']:at.xyz=old[k].xyz
assert all(current[k].xyz==v for k,v in original_backbone.items())
output=O/'W1_clash_rollback.pdb';h.write_pdb_file(file_name=str(output))
rot=rotalyze(pdb_hierarchy=h,outliers_only=True,quiet=True,out=io.StringIO());rama=ramalyze(pdb_hierarchy=h,outliers_only=True,quiet=True,out=io.StringIO())
record={'input':str(R/'prepared/targeted_rotamers/W1_targeted_rotamers.pdb'),'output':str(output),'output_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'previous_all_atom_clashes':len(b),'targeted_all_atom_clashes':len(a),'new_atom_identified_pairs':len(new),'rollback_residues':sorted(rollback),'retained_repaired_residues':sorted(changed-rollback),'rotamer_outliers_local':len(rot.results),'ramachandran_outliers_local':len(rama.results),'backbone_max_shift_A':0.0,'new_candidate_all_atom_clashes':None,'dynamics_steps':0}
(O/'rollback_log.json').write_text(json.dumps(record,indent=2)+'\n')
with (O/'new_clash_pairs.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['chain1','residue1','atom1','chain2','residue2','atom2'])
    for p in sorted(new):w.writerow([*p[0],*p[1]])
print(json.dumps(record,indent=2))
