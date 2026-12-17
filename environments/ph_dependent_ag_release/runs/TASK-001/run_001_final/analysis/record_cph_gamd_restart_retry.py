"""Persist restart-retry findings; preserve pre-update run tracking."""
from pathlib import Path
import json,hashlib,shutil,datetime
R=Path(__file__).resolve().parents[1]
A=R/'software_validation/cph_gamd_restart_deterministic/pH6_analysis_verification.json'
B=R/'software_validation/cph_gamd_restart_retry_pH74/verification.json'
L=R/'software_validation/cph_gamd_live_probe/verification.json'
a=json.loads(A.read_text())['cases'][0];b=json.loads(B.read_text())['cases'][0];live=json.loads(L.read_text())
assert a['pH']==6.0 and b['pH']==7.4 and not a['all_declared_restart_checks_met'] and not b['all_declared_restart_checks_met']
assert len(live['cases'])==2 and all(x['required_software_safety_screens_met'] for x in live['cases'])
archive=R/'logs/pre_restart_retry_tracking';assert not archive.exists();archive.mkdir()
for n in ['report.md','protocol.json','metrics.json','run_manifest.json']:shutil.copy2(R/n,archive/n)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
intro=f'''# Completed bounded live probes and restart retry

Recorded UTC: {now}

Both pH conditions completed prior one-ps active-CpH/fixed-test-GaMD probes with 501 bias records and 82 varying protonation coordinates each. These are short software diagnostics, not validated adaptive GaMD production.

A single-thread deterministic checkpoint comparison then used matching input TPRs, -reprod and -notunepme, with a 0.4-ps split over a 1-ps test. Both pH conditions had identical pre-split exported protonation coordinates and torsional energies, passed the declared seam checks, and retained 501 contiguous native-step bias records. After continuation, trajectory reproduction failed the original tolerances: maximum lambda-coordinate difference was {a['max_lambda_trajectory_difference']:.6g} at pH 6.0 and {b['max_lambda_trajectory_difference']:.6g} at pH 7.4; minimum-image all-atom coordinate RMS differences reached {a['max_coordinate_RMS_nm']:.6g} and {b['max_coordinate_RMS_nm']:.6g} nm, respectively. These RMS values include solvent. The pH 6.0 source hashes were recorded at analysis, not before the test, and are not evidence of input immutability. pH 7.4 source hashes were checked before and after.

Cause is unresolved. Native GROMACS source notes that end-step logging may alter force code paths; checkpoint restore can also change coordinate representations, so neither observed divergence nor bitwise fingerprints alone prove an incorrect physical restart. The run-specific continuation and estimator remain unqualified under the declared tests. Earlier multithreaded restart failures were retained and were confounded by pre-split divergence. No tolerance was relaxed.

Evidence: software_validation/cph_gamd_restart_deterministic/pH6_analysis_verification.json; software_validation/cph_gamd_restart_retry_pH74/verification.json; software_validation/cph_gamd_live_probe/verification.json. The adaptive-training, reweighting, physical/titration and production gates remain closed. No production trajectory, PMF or uncertainty has been calculated.

# Earlier records (historical)

'''
report=R/'report.md';report.write_text(intro+report.read_text())
protocol=json.loads((R/'protocol.json').read_text());protocol['MD_status']='ACTIVE_FIXED_GAMD_CPH_PROBES_COMPLETE_RESTART_VALIDATION_FAILED';protocol['production_gate']='BLOCKED';protocol['latest_bounded_restart_validation']={'pH6.0':str(A.relative_to(R)),'pH7.4':str(B.relative_to(R)),'all_declared_checks_met':False,'interpretation':'post-split numerical reproducibility failed; cause unresolved','production':False};dev=protocol['experimental_cph_gamd_development'];dev['active_CpH_validation_done']=True;dev['active_CpH_validation_scope']='1 ps/pH, fixed test bias, bounded software screens only';dev['restart_and_frame_synchronization_done']=False;dev['restart_validation_status']='FAILED_DECLARED_TRAJECTORY_REPRODUCTION_TESTS';dev['production_gate_open']=False;dev['current_double_precision_job']['authoritative_status_note']='Historical job finished; see status artifact';(R/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n')
metrics=json.loads((R/'metrics.json').read_text());metrics['latest_restart_software_validation']={'scope':'diagnostic only; not molecular objective results','pH6.0':str(A.relative_to(R)),'pH7.4':str(B.relative_to(R)),'declared_restart_checks_met':False};assert metrics['production_ns_executed']==0;(R/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
manifest=json.loads((R/'run_manifest.json').read_text());assert manifest['production_ns_executed']==0
manifest['updated_utc']=now;manifest['latest_coupled_diagnostic']={'live_probe':str(L.relative_to(R)),'restart_pH6':str(A.relative_to(R)),'restart_pH74':str(B.relative_to(R)),'production_gate_open':False,'restart_trajectory_reproduction_met':False};manifest['blockers']=["Coupled fixed-bias restart trajectory reproduction failed at both pHs under original tolerances; cause unresolved; no production gate promotion.","Adaptive GaMD training/freeze, valid estimator/support/uncertainty, and physical/titration model acceptance remain unvalidated.","Rollback branch has residual structural outliers; no production-readiness promotion.","Original numbering-upload outcome unresolved; no duplicate retry; local numbering completed."]
for p in ['protocol.json','report.md','metrics.json',str(A.relative_to(R)),str(B.relative_to(R)),str(L.relative_to(R))]:manifest['artifact_sha256'][p]=hashlib.sha256((R/p).read_bytes()).hexdigest()
(R/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'updated_utc':now,'archive':str(archive),'pH6_restart_pass':a['all_declared_restart_checks_met'],'pH74_restart_pass':b['all_declared_restart_checks_met'],'production_ns':manifest['production_ns_executed']}))
