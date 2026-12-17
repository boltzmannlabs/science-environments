"""Record isolated seam diagnostic without changing production status."""
from pathlib import Path
import json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_seam_state_trace';v=json.loads((D/'verification.json').read_text());p=json.loads((D/'periodic_comparison.json').read_text());three=json.loads((D/'seam_threeway.json').read_text());assert v['full_and_segment_pre_restart_match'] and not v['production_gate_open'];now=datetime.datetime.now(datetime.timezone.utc).isoformat();arc=R/'logs/pre_seam_state_diagnostic';assert not arc.exists();arc.mkdir()
for n in ['report.md','run_manifest.json','protocol.json','metrics.json']:shutil.copy2(R/n,arc/n)
x=three['at_seam_segment_vs_resumed'];step=p['steps']['1005700']
intro=f'''# Bounded checkpoint seam state diagnostic

Recorded UTC: {now}

An isolated engine copy with read-only native tracing ran a pH 6.0 fixed-bias restart comparison. The original engine and prior results were retained. At the seam, uninterrupted and stopping-segment state and forces agreed exactly in this diagnostic. The restarted state had identical atomic velocities and 82 protonation coordinates and velocities. Of 84,956 atoms, {step['nonzero_lattice_shift_atoms']} were represented in different periodic images; after nearest-lattice correction with the saved float32 box, the all-atom position RMS difference was {step['coordinate_minimum_image_rms_nm']:.8g} nm. Raw-coordinate hashes therefore do not establish physically different positions.

The largest atomic force-component difference at the seam was {x['force_max_abs']:.8g} kJ/mol/nm. Its cause and physical significance are not established. One and two steps later the trajectories begin to differ; the saved box is from the seam and changes slightly under NPT. These results do not establish statistical restart correctness and do not override the failed longer restart checks at pH 6.0 and 7.4. No production gate was opened.

Evidence: software_validation/cph_gamd_seam_state_trace/verification.json, periodic_comparison.json, seam_threeway.json and raw per-step traces. The analysis initially stopped on an integer-versus-string step-key assertion after the simulations had completed; saved traces were analyzed without rerunning dynamics.

# Earlier records (historical)

'''
report=R/'report.md';report.write_text(intro+report.read_text());protocol=json.loads((R/'protocol.json').read_text());protocol['latest_restart_seam_diagnostic']={'scope':'pH 6.0, isolated read-only instrumented engine','path':str((D/'seam_threeway.json').relative_to(R)),'production_gate_open':False,'force_difference_cause':'unknown'};(R/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n');metrics=json.loads((R/'metrics.json').read_text());metrics['latest_restart_seam_diagnostic']=str((D/'periodic_comparison.json').relative_to(R));assert metrics['production_ns_executed']==0;(R/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n');manifest=json.loads((R/'run_manifest.json').read_text());manifest['updated_utc']=now;manifest['latest_restart_seam_diagnostic']=str((D/'seam_threeway.json').relative_to(R));assert manifest['production_ns_executed']==0
for name in ['report.md','protocol.json','metrics.json','software_validation/cph_gamd_seam_state_trace/verification.json','software_validation/cph_gamd_seam_state_trace/periodic_comparison.json','software_validation/cph_gamd_seam_state_trace/seam_threeway.json']:
 with (R/name).open('rb') as f:manifest['artifact_sha256'][name]=hashlib.file_digest(f,'sha256').hexdigest()
(R/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print(json.dumps({'updated_utc':now,'production_ns':manifest['production_ns_executed'],'production_gate_open':False}))
