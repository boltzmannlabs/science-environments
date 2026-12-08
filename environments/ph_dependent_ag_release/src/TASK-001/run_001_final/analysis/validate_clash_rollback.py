"""Run established structural checks on the independently measured rollback branch."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];source=R/'analysis/validate_cctbx_structure.py'
text=source.read_text()
changes={'analysis/cctbx_structural_final':'analysis/clash_rollback_structural_final','prepared/cctbx_refined':'prepared/clash_rollback','W1_geometry.pdb':'W1_clash_rollback.pdb','W1_cctbx_geometry_refined':'W1_clash_rollback','Production simulation readiness remains unestablished; MD deliberately deferred':'Production simulation readiness remains unestablished; MD authorized but blocked by missing validated coupled constant-pH/GaMD implementation'}
for a,b in changes.items():assert a in text;text=text.replace(a,b)
out=R/'analysis/clash_rollback_structural_final';out.mkdir(exist_ok=True)
(out/'validator_provenance.json').write_text(json.dumps({'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'substitutions':changes},indent=2)+'\n')
exec(compile(text,str(source),'exec'),{'__file__':str(source),'__name__':'__main__'})
