"""Reuse the established structural validator without modifying its original artifact."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'analysis/validate_cctbx_structure.py'
text=source.read_text()
replacements={"analysis/cctbx_structural_final":"analysis/targeted_structural_final","prepared/cctbx_refined":"prepared/targeted_rotamers","W1_geometry.pdb":"W1_targeted_rotamers.pdb","W1_cctbx_geometry_refined":"W1_targeted_rotamer_repair"}
for old,new in replacements.items():
    assert old in text,old
    text=text.replace(old,new)
provenance={'original_validator':str(source),'original_validator_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'substitutions':replacements,'scope':'Identical frozen metric and stereochemistry definitions; different input and output paths only'}
out=ROOT/'analysis/targeted_structural_final';out.mkdir(exist_ok=True)
(out/'validator_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
exec(compile(text,str(source),'exec'),{'__file__':str(source),'__name__':'__main__'})
