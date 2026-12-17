"""Record exact-wrap control while preserving preceding run tracking."""
from pathlib import Path
import json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_exact_wrap_control';v=json.loads((D/'readback_verification.json').read_text());b=json.loads((D/'verification.json').read_text());assert v['fixture_readback']['both_trr_double'] and v['fixture_readback']['shifted_atoms']==442 and not v['production_gate_open'];now=datetime.datetime.now(datetime.timezone.utc).isoformat();arc=R/'logs/pre_exact_wrap_control';assert not arc.exists();arc.mkdir()
for f in ['report.md','protocol.json','metrics.json','run_manifest.json']:shutil.copy2(R/f,arc/f)
intro=f'''# Controlled exact-wrap conditional force test

Recorded UTC: {now}

From one double-serialized frozen pH 6.0 conditional state, a copied fixture was translated by integer cell vectors for 442 atoms matching the seam translation pattern. A native 64-bit TRR read-back independently verified the same box, {v['fixture_readback']['shifted_atoms']} shifts, and maximum lattice-relation residual {v['fixture_readback']['max_translation_residual_long_double_nm']:.9g} nm. This is double roundoff, not mathematically exact real arithmetic. The state originated from float32 seam coordinates and the seam XTC cell; it is not a double native active-CpH checkpoint.

Four zero-step double native reruns used identical frozen protonation coordinates and the same binary input. The maximum force-component difference between translated and reference fixtures was {v['baseline_max_component_difference_kJ_mol_nm']:.9g} kJ/mol/nm without bias and {v['biased_max_component_difference_kJ_mol_nm']:.9g} kJ/mol/nm with the fixed test torsional GaMD correction. The test bias was nonzero: {v['bias_energy_kJ_mol']:.9g} kJ/mol. Native double TRR I/O was used for force comparison. Output coordinate residual was approximately 1.78e-15 nm, so the rerun appears to map the fixtures to almost identical coordinates; this is not an independent test of native force paths that preserve distinct periodic images.

The conditional test supports close representation invariance in this path, but does not establish the cause of the active restart discrepancy, prove correctness of full CpH/GaMD restart, or qualify ensembles or production. Restart gates and previously failed tolerances remain unchanged; no adaptive GaMD, production or PMFs were run.

Evidence: software_validation/cph_gamd_exact_wrap_control/readback_verification.json and verification.json; source fixtures, shifts, native logs and scripts are retained.

# Earlier records (historical)

'''
p=R/'report.md';p.write_text(intro+p.read_text());p=R/'protocol.json';j=json.loads(p.read_text());j['latest_exact_wrap_control']={'path':str((D/'readback_verification.json').relative_to(R)),'scope':'zero-step frozen-lambda double, baseline and nonzero fixed bias','cause_of_restart_discrepancy':'unresolved','production_gate_open':False};p.write_text(json.dumps(j,indent=2)+'\n');p=R/'metrics.json';j=json.loads(p.read_text());assert j['production_ns_executed']==0;j['latest_exact_wrap_control']=str((D/'readback_verification.json').relative_to(R));p.write_text(json.dumps(j,indent=2)+'\n');p=R/'run_manifest.json';j=json.loads(p.read_text());assert j['production_ns_executed']==0;j['updated_utc']=now;j['latest_exact_wrap_control']=str((D/'readback_verification.json').relative_to(R))
for f in ['report.md','protocol.json','metrics.json','software_validation/cph_gamd_exact_wrap_control/verification.json','software_validation/cph_gamd_exact_wrap_control/readback_verification.json']:
 with (R/f).open('rb') as fd:j['artifact_sha256'][f]=hashlib.file_digest(fd,'sha256').hexdigest()
p.write_text(json.dumps(j,indent=2)+'\n');print(json.dumps({'updated_utc':now,'production_ns':0,'production_gate_open':False}))
