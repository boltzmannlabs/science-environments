"""Freeze verified short-pilot outputs without promoting them to production results."""
from pathlib import Path
import json,csv,hashlib,datetime
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_stability_pilot';W=D/'pH7_4'
minim=json.loads((D/'minimization_result.json').read_text());assert minim['converged'] and minim['Fmax_kJ_mol_nm']<1000
pilots=[json.loads((D/'pilot6_diagnostics.json').read_text()),json.loads((W/'pilot74_diagnostics.json').read_text())];assert all(p['all_declared_short_pilot_screens_met'] for p in pilots)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
shared=['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb']
assert all(sha(D/n)==sha(W/n) for n in shared)
f1={str(p.relative_to(D/'charmm36-mar2019-cphmd.ff')):sha(p) for p in (D/'charmm36-mar2019-cphmd.ff').rglob('*') if p.is_file()};f2={str(p.relative_to(W/'charmm36-mar2019-cphmd.ff')):sha(p) for p in (W/'charmm36-mar2019-cphmd.ff').rglob('*') if p.is_file()};assert f1==f2
obs=json.loads((D/'pilot_observable_implementation.json').read_text())
with (D/'pilot_coordinate_timeseries.csv').open() as f:rows=list(csv.DictReader(f))
assert len(rows)==obs['frames_total']==sum(p['coordinate_frames'] for p in pilots)
first={p:next(x for x in rows if float(x['pH'])==p and int(x['frame'])==0) for p in [6.,7.4]}
for key in ['CDR_backbone_RMSD_A','HCDR3_LCDR3_backbone_COM_distance_A']:assert abs(float(first[6.][key])-float(first[7.4][key]))<1e-8
summary=[]
for p in pilots:
    selected=[r for r in rows if float(r['pH'])==p['pH']]
    rmsd=np.array([float(r['CDR_backbone_RMSD_A']) for r in selected]);dist=np.array([float(r['HCDR3_LCDR3_backbone_COM_distance_A']) for r in selected]);assert np.isfinite(rmsd).all() and np.isfinite(dist).all()
    summary.append({'scope':'SHORT_RESTRAINED_PILOT_ONLY','pH':p['pH'],'active_duration_ps':p['active_duration_ps'],'frames':p['coordinate_frames'],'last_half_mean_temperature_K':p['temperature_last_half_mean_K'],'lambda_min':p['lambda_min'],'lambda_max':p['lambda_max'],'max_absolute_reconstructed_charge_e':p['max_absolute_reconstructed_charge_e'],'charge_XVG_rounding_bound_e':p['charge_rounding_bound_e'],'CDR_RMSD_min_A':float(rmsd.min()),'CDR_RMSD_max_A':float(rmsd.max()),'HCDR3_LCDR3_COM_min_A':float(dist.min()),'HCDR3_LCDR3_COM_max_A':float(dist.max())})
with (D/'pilot_summary.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
resources=[];events=[]
for name in ['cph_pilot_minimization.log','cph_pilot_pH6.log','cph_pilot_pH74.log']:
    resources.extend(json.loads(line) for line in (R/'logs'/(name+'.resources.jsonl')).read_text().splitlines())
    exe=json.loads((R/'logs'/(name+'.execution.json')).read_text());assert exe['returncode']==0;events.extend(exe['events'])
notes=['These are 10 ps restrained, single-start conventional constant-pH pilots, not 300 ns GaMD or 200 ns comparison replicas.','Twenty ps fixed-protonation NVT warm-up was shared between the matched branches; mandatory 1 ns NVT and 1 ns NPT stages remain unexecuted.','Same starting state and lambda seeds were used for paired setup checks; these are not independent statistical replicas.','Charge reconstruction follows native charge interpolation and includes buffers, ions and fixed atoms. Four-decimal lambda output limits precision; drift below its declared quantization bound is not an exact-zero measurement.','The raw topology template charge is +31 e because titratable templates are fully protonated. The lambda-initialized effective system charge is approximately zero. No charges were normalized to force this result.','No long-run stability, calibrated titration accuracy at 310 K, converged protonation occupancies, pH-dependent population change or free-energy inference follows from these short pilots.','No GaMD, coupled estimator, PMF or production uncertainty was calculated. Pilot coordinates are saved separately from required production endpoints.']
files=[D/'pilot_policy.json',D/'minimization_result.json',D/'min1_processed.top',D/'min1.gro',D/'warmup6.tpr',D/'warmup6.cpt',D/'warmup_temperature_gate.json',D/'pilot_summary.csv',D/'pilot_coordinate_timeseries.csv',D/'pilot_observable_implementation.json',R/'analysis/run_cph_stability_pilot.py',R/'analysis/run_cph_pilot_pH74.py',R/'analysis/analyze_cph_stability_pilot.py',R/'analysis/calculate_pilot_observables.py',R/'analysis/finalize_cph_stability_pilot.py']
for folder,stem in [(D,'pilot6'),(W,'pilot74')]:
    for suffix in ['.mdp','.tpr','.xtc','.edr','.cpt','.log','_diagnostics.json','_charge_conservation.csv','_lambda_timeseries.csv']:files.append(folder/(stem+suffix))
record={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'execution_scope':'PREPARATION_AND_MATCHED_SHORT_CONVENTIONAL_CPH_PILOTS','status_of_original_case':'INCOMPLETE','production_ns_executed':0,'minimization':minim,'shared_fixed_protonation_NVT_warmup_ps':20,'pH_pilots':pilots,'pilot_summary':summary,'pilot_observables':obs,'physical_topologies_byte_identical':True,'force_field_files_byte_identical':True,'force_field_file_count':len(f1),'same_initial_observable_values_verified':True,'shared_file_sha256':{n:sha(D/n) for n in shared},'resources':{'minimum_RAM_available_GiB':min(x['RAM_available_GiB'] for x in resources),'maximum_CPU_used_percent':max(x['CPU_used_percent'] for x in resources),'pause_resume_events':events},'scientific_limitations':notes,'GaMD':False,'PMF_calculated':False,'artifact_sha256':{str(p):sha(p) for p in files}}
(D/'verification.json').write_text(json.dumps(record,indent=2)+'\n')
report='Short constant-pH stability pilot record\n\n'+f'Minimization converged: Fmax {minim["Fmax_kJ_mol_nm"]:.5f} kJ/mol/nm, criterion 1000.\nCommon fixed-protonation NVT warm-up: 20 ps at a 310 K target.\n\n'
for p in pilots:report+=f'pH {p["pH"]}: {p["active_duration_ps"]:.1f} ps active CpH, {p["coordinate_frames"]} coordinate frames, last-half mean T {p["temperature_last_half_mean_K"]:.2f} K; lambda range {p["lambda_min"]:.4f} to {p["lambda_max"]:.4f}. No LINCS warning; finite values.\n'
report+='\nPer-frame pilot-only CDR RMSD and HCDR3-LCDR3 COM separation: pilot_coordinate_timeseries.csv\n\nLimitations\n'+'\n'.join('- '+x for x in notes)+'\n'
(D/'report.txt').write_text(report)
for path,expected in record['artifact_sha256'].items():assert sha(Path(path))==expected
print(json.dumps({'verification':str(D/'verification.json'),'Fmax_display':f'{minim["Fmax_kJ_mol_nm"]:.2f}','pilots':[{'pH':p['pH'],'time_ps':p['active_duration_ps'],'frames':p['coordinate_frames'],'temperature_display_K':f'{p["temperature_last_half_mean_K"]:.2f}'} for p in pilots],'pilot_observable_rows':len(rows),'matched_topologies_and_force_field_verified':True,'artifact_hashes_verified':len(files),'resource_pause_events':events,'production_ns':0,'GaMD':False},indent=2))
