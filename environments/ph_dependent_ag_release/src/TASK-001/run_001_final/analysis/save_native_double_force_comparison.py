"""Save native double TRR comparison and provenance of bounded fixed-state checks."""
from pathlib import Path
import json,subprocess,hashlib
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_wrap_precision_audit';exe=R/'tooling/experimental_cph_gamd_double/native_compare_trr';a=D/'double_full/eval.trr';b=D/'double_resumed/eval.trr'
p=subprocess.run([str(exe),str(a),str(b)],capture_output=True,text=True,check=True);j=json.loads(p.stdout);assert j['real_bytes']==8 and j['both_trr_double'] and j['natoms']==84956
j.update(scope='Double-native trajectory output comparison for frozen seam coordinate representations, no active lambda or GaMD',limitations=['Different input periodic representations also contain pre-existing float32 coordinate residuals; frozen lambda configuration and XTC seam box are used.','This is not an identical-coordinate precision convergence test and does not prove the source of observed restart force differences.','No restart qualification or production.']);(D/'native_double_force_comparison.json').write_text(json.dumps(j,indent=2)+'\n');print(json.dumps(j,indent=2))
