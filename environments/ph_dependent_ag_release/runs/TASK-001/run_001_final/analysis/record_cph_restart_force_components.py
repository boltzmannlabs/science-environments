"""Persist corrected seam force-buffer diagnostic and retain prior tracking."""
from pathlib import Path
import json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];p=R/'software_validation/cph_gamd_restart_force_components_virial_corrected/verification.json';v=json.loads(p.read_text());d=v['differences_resumed_minus_uninterrupted'];assert all(v['pre_restart_component_exact'].values()) and v['source_inputs_unchanged'] and not v['production_gate_open'];now=datetime.datetime.now(datetime.timezone.utc).isoformat();a=R/'logs/pre_force_component_diagnostic';assert not a.exists();a.mkdir()
for n in ['report.md','run_manifest.json','protocol.json','metrics.json']:shutil.copy2(R/n,a/n)
intro=f'''# pH 6.0 checkpoint-seam force component diagnostics

Recorded UTC: {now}

A separate read-only instrumented CPU engine compared uninterrupted and restarted force buffers at the checkpoint seam; pre-restart controls matched exactly and copied source input hashes were unchanged. Maximum absolute resumed-versus-uninterrupted force-component differences (kJ/mol/nm) were: short-range nonbonded {d['short_range_nonbonded']['max_component_abs']:.9g}; listed/bonded including bias and restraints {d['listed_including_bias_and_restraints']['max_component_abs']:.9g}; long-range direct-virial-buffer increment {d['long_range_virial_buffer_increment']['max_component_abs']:.9g}; explicit torsional bias correction {d['explicit_bias_correction']['max_component_abs']:.9g}. Real-space electrostatics and Lennard-Jones are combined, not separately isolated. Single-precision buffer subtraction introduces rounding, and forces from different buffers can combine or cancel; these maxima are not additive.

The initial diagnostic mistakenly observed only the shift-force buffer and therefore its zero long-range increment was not a PME-force measurement. The corrected test captures the separate virial buffer, retaining the original output. These results localize numerical differences but do not establish whether wrapping/roundoff, force ordering, or another restart detail caused them, nor establish ensemble correctness. The restart gate remains closed and production is zero.

Evidence: software_validation/cph_gamd_restart_force_components_virial_corrected/verification.json and native component traces. Original interim result: software_validation/cph_gamd_restart_force_components/verification.json (long-range interpretation superseded).

# Earlier records (historical)

'''
report=R/'report.md';report.write_text(intro+report.read_text());protocol=json.loads((R/'protocol.json').read_text());protocol['latest_restart_force_component_diagnostic']={'path':str(p.relative_to(R)),'scope':'pH6 single-precision bounded diagnostic; mixed real-space nonbonded components','cause':'unresolved','production_gate_open':False};(R/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n');metrics=json.loads((R/'metrics.json').read_text());assert metrics['production_ns_executed']==0;metrics['latest_restart_force_component_diagnostic']=str(p.relative_to(R));(R/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n');m=json.loads((R/'run_manifest.json').read_text());assert m['production_ns_executed']==0;m['updated_utc']=now;m['latest_restart_force_component_diagnostic']=str(p.relative_to(R))
for name in ['report.md','protocol.json','metrics.json',str(p.relative_to(R))]:
 with (R/name).open('rb') as f:m['artifact_sha256'][name]=hashlib.file_digest(f,'sha256').hexdigest()
(R/'run_manifest.json').write_text(json.dumps(m,indent=2)+'\n');print(json.dumps({'updated_utc':now,'production_ns':0,'production_gate_open':False}))
