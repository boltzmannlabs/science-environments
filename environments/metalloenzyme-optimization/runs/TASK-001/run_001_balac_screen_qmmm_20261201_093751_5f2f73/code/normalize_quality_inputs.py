from pathlib import Path
import zipfile,json,hashlib,collections
from Bio.PDB import PDBParser,PDBIO,Select
ROOT=Path(__file__).resolve().parents[1]
paths=[ROOT/'raw_outputs/parent_predictions/baLAC_TCCC11368_WT.pdb']+sorted((ROOT/'raw_outputs/screen/predictions').glob('*.pdb'))
class Heavy(Select):
    def accept_atom(self,atom):return int(atom.element not in ['H','D'])
out=ROOT/'structures/normalized_apo';out.mkdir(exist_ok=True)
rows=[]
for path in paths:
    st=PDBParser(QUIET=True).get_structure(path.stem,path)
    h=[a for a in st.get_atoms() if a.element in ['H','D']]
    allheavy=[a for a in st.get_atoms() if a.element not in ['H','D']]
    io=PDBIO();io.set_structure(st);p=out/path.name;io.save(str(p),Heavy())
    new=PDBParser(QUIET=True).get_structure(path.stem,p);newatoms=list(new.get_atoms())
    assert len(newatoms)==len(allheavy)
    assert all((a.coord==b.coord).all() and a.full_id[2:]==b.full_id[2:] for a,b in zip(allheavy,newatoms))
    raw=ROOT/f'raw_outputs/molprobity/extracted/raw_json/{path.stem}/bonds_angles.json'
    x=json.loads(raw.read_text());br=x['mp_bonds']['outlier_results'];hc=sum(any(e in ['H','D'] for e in q.get('atoms_element',[])) for q in br)
    rows.append({'seq_id':path.stem,'input_H_D_count':len(h),'heavy_atom_count':len(allheavy),'raw_bond_outlier_count':len(br),'raw_bond_outliers_with_H_D':hc,'raw_bond_outliers_heavy_only':len(br)-hc,'transformation':'Remove H/D atoms only; no heavy coordinates, atom names, chains, residues, sequence, occupancies or B factors changed.','normalized_path':str(p.relative_to(ROOT)),'normalized_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
with zipfile.ZipFile(ROOT/'source_inputs/normalized_heavy_apo.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(out.glob('*.pdb')):z.write(p,p.name)
(ROOT/'raw_outputs/preparation_audit.json').write_text(json.dumps({'hypotheses':['Input hydrogen geometry differs from CCTBX X-ray bond targets.','Heavy-atom structure is malformed.','Output summary joins mismatched candidates.'],'test':'Count input H/D atoms and classify every raw bond outlier by atom element; verify structure IDs, canonical sequence and unchanged heavy coordinates in normalized copies.','conclusion':'Use heavy-only normalized inputs to avoid input hydrogen convention dominating bond-outlier comparison. Raw coordinates remain unmodified; origin of mixed upstream relaxation/H preparation is not exposed by API.','records':rows},indent=2))
print(json.dumps(rows,indent=2))
