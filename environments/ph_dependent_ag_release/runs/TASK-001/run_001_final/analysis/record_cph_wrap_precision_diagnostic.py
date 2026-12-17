"""Persist conditional representation/precision diagnostic without promoting restart gate."""
from pathlib import Path
import json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_wrap_precision_audit';r=json.loads((D/'force_precision_comparison.json').read_text());n=json.loads((D/'native_double_force_comparison.json').read_text());a=json.loads((D/'verification.json').read_text());assert a['lambdas_exactly_equal'] and a['velocities_exactly_equal'] and n['both_trr_double'] and not r['production_gate_open'];now=datetime.datetime.now(datetime.timezone.utc).isoformat();arc=R/'logs/pre_wrap_precision_diagnostic';assert not arc.exists();arc.mkdir()
for f in ['report.md','protocol.json','metrics.json','run_manifest.json']:shutil.copy2(R/f,arc/f)
intro=f'''# Conditional periodic-representation and precision diagnostics

Recorded UTC: {now}

Saved pH 6.0 seam states had identical 82 lambda positions/velocities and identical atomic velocities. Of 84,956 atoms, 442 differed by an integer lattice shift. Under the stored XTC box, unshifted atoms had exactly equal positions; shifted atoms retained a maximum minimum-image residual of {a['minimum_image_residual_norm_nm_percentiles']['100']:.9g} nm. This does not identify why forces differed, including at unshifted atoms.

Zero-step native reruns were prepared with the same frozen lambda coordinates, physical topology and copied seam-XTC box, no GaMD overlay and no active CpH dynamics. For the two recorded representations, the single-precision rerun force arrays compared equal through the MDAnalysis reader. The double rerun had a maximum force-component difference of {n['max_force_component_kJ_mol_nm']:.9g} kJ/mol/nm and atom-vector RMS {n['atom_force_vector_RMS_kJ_mol_nm']:.9g} kJ/mol/nm, independently verified with native double TRR I/O. Native double output coordinates differed by up to {n['max_coordinate_component_nm']:.9g} nm. Because the source coordinates already have float32 wrapping residuals and the double input coordinates are not identical, this is not a controlled single-versus-double accuracy convergence test and does not establish the cause of the earlier seam discrepancy. Neighbor-list and coordinate wrapping behavior can also differ. It is not evidence that double precision alone repairs restart consistency.

The initial fixture preparation failed because placeholder atom names did not match topology; original failed files and logs were retained, native atom names restored by order, and both grompp commands then succeeded without warning bypass. No changed physical model or production trajectories. Restart, adaptive training, reweighting, titration and production remain gated.

Evidence: software_validation/cph_gamd_wrap_precision_audit/verification.json, force_precision_comparison.json, native_double_force_comparison.json, fixture files and native logs.

# Earlier records (historical)

'''
report=R/'report.md';report.write_text(intro+report.read_text());protocol=json.loads((R/'protocol.json').read_text());protocol['latest_wrap_precision_diagnostic']={'path':str((D/'native_double_force_comparison.json').relative_to(R)),'scope':'conditional fixed-lambda zero-step representations; no GaMD','cause':'unresolved','production_gate_open':False};(R/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n');metrics=json.loads((R/'metrics.json').read_text());assert metrics['production_ns_executed']==0;metrics['latest_wrap_precision_diagnostic']=str((D/'native_double_force_comparison.json').relative_to(R));(R/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n');m=json.loads((R/'run_manifest.json').read_text());assert m['production_ns_executed']==0;m['updated_utc']=now;m['latest_wrap_precision_diagnostic']=str((D/'native_double_force_comparison.json').relative_to(R))
for name in ['report.md','protocol.json','metrics.json','software_validation/cph_gamd_wrap_precision_audit/verification.json','software_validation/cph_gamd_wrap_precision_audit/force_precision_comparison.json','software_validation/cph_gamd_wrap_precision_audit/native_double_force_comparison.json']:
 with (R/name).open('rb') as f:m['artifact_sha256'][name]=hashlib.file_digest(f,'sha256').hexdigest()
(R/'run_manifest.json').write_text(json.dumps(m,indent=2)+'\n');print(json.dumps({'updated_utc':now,'production_ns':0,'production_gate_open':False}))
