"""Export an explicitly provisional WT reference candidate and actual computed metrics.
Keep original results, failed attempts and the WT validation gate unchanged.
"""
from pathlib import Path
import json,csv,hashlib,datetime,shutil
import numpy as np
BASE=Path(__file__).resolve().parents[2];C=BASE/'continuation_chemistry';OUT=C/'WT_reference_v4'
if OUT.exists():raise SystemExit('Reference package already exists; preserve/reuse.')
OUT.mkdir()
T1=C/'T1_embedded_v3/WT_reference_resume';TNC=C/'TNC_reference_preflight_v1';S=C/'bonded_ro_v1/baLAC_TCCC11368_WT'
t1=json.loads((T1/'result.json').read_text());assert t1['T1_conditional_stationarity_accepted'] and t1['final_reevaluation']
m=json.loads((C/'T1_embedded_v3/model.json').read_text());a=np.load(T1/'latest.npz')
lines=[v for v in (S/'prepared.pdb').read_text().splitlines() if v.startswith(('ATOM  ','HETATM'))]
original=np.load(S/'prepared_positions.npz')['positions_nm']*10
assert len(lines)==len(original)
new=original.copy();changed=[]
for i,atom in enumerate(m['quantum_atoms']):
 source=atom['source_index']
 if source is not None:
    new[source]=a['xyz_A'][i];changed.append({'source_index':source,'QM_index':i,'chain':atom['chain'],'residue':atom['residue'],'atom':atom['atom'],'displacement_A':float(np.linalg.norm(new[source]-original[source]))})
selected=[i for i,v in enumerate(lines) if v[21] in {'A','M'} and v[22:26].strip().isdigit()]
assert sum(lines[i][76:78].strip().upper()=='CU' for i in selected)==4
with (OUT/'WT_reference_candidate.pdb').open('w') as f:
 f.write('REMARK 900 PROVISIONAL baLAC WT MODEL, NOT COMPLETE-WT OPTIMIZATION OR VALIDATION\n')
 f.write('REMARK 900 ONLY T1 QM REGION LOCALLY OPTIMIZED IN A FROZEN PROTEIN ENVIRONMENT\n')
 f.write('REMARK 900 TNC COORDINATES/PROTONATION REMAIN UNVALIDATED PRIOR HYPOTHESES\n')
 for i in selected:
    v=lines[i];p=new[i];f.write(v[:30]+f'{p[0]:8.3f}{p[1]:8.3f}{p[2]:8.3f}'+v[54:]+'\n')
 f.write('END\n')
np.savez_compressed(OUT/'reference_candidate_coordinates.npz',source_indices=np.array(selected),xyz_A=new[selected])
(OUT/'T1_coordinate_mapping.json').write_text(json.dumps(changed,indent=2)+'\n')
lookup={(v[21],int(v[22:26]),v[12:16].strip()):i for i,v in enumerate(lines) if v[21] in {'A','M'} and v[22:26].strip().isdigit()}
sites=next(v for v in json.loads((BASE/'raw_outputs/metallation_metrics.json').read_text()) if v['seq_id']=='baLAC_TCCC11368_WT')['sites']
rows=[]
for j,s in enumerate(sites):
 cu=lookup[('M',601+j,'CU')]
 for d in s['donors']:
    lig=lookup[('A',d['target_residue'],d['atom'])]
    rows.append({'system':'baLAC_TCCC11368_WT','site':s['site'],'Cu_residue':601+j,'ligand_residue':d['target_residue'],'ligand_atom':d['atom'],'prepared_initial_distance_A':float(np.linalg.norm(original[cu]-original[lig])),'reference_candidate_distance_A':float(np.linalg.norm(new[cu]-new[lig])),'scope':'T1 locally stationary conditional embedded model' if j==0 else 'unchanged unvalidated TNC starting geometry','independent_ligand_retention':None})
with (OUT/'WT_copper_distances.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
angles=[]
for j,s in enumerate(sites):
 cu=lookup[('M',601+j,'CU')]
 for k,d in enumerate(s['donors']):
  for other in s['donors'][k+1:]:
    i=lookup[('A',d['target_residue'],d['atom'])];l=lookup[('A',other['target_residue'],other['atom'])]
    u=new[i]-new[cu];v=new[l]-new[cu];angle=float(np.degrees(np.arccos(np.clip(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
    angles.append({'site':s['site'],'donor_1':str(d['target_residue'])+':'+d['atom'],'donor_2':str(other['target_residue'])+':'+other['atom'],'angle_deg':angle,'scope':'local T1 stationary geometry' if j==0 else 'unvalidated TNC starting geometry'})
with (OUT/'WT_copper_angles.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(angles[0]));w.writeheader();w.writerows(angles)
first=json.loads((TNC/'attempt_error.json').read_text());second=json.loads((TNC/'SCF_continuation/attempt_error.json').read_text());hist=[json.loads(v) for v in (TNC/'SCF_continuation/history.jsonl').read_text().splitlines() if v]
median=float(np.median(np.diff([v['wall_seconds'] for v in hist])))
parentseq=(BASE/'source_inputs/parent.fasta').read_text();seq=''.join(v.strip() for v in parentseq.splitlines() if not v.startswith('>'));assert len(seq)==498 and hashlib.sha256(seq.encode()).hexdigest()=='a527d8dc53cb2ca85beb237368432168d2ead78e825e076b5005a89f0843f9ba'
(OUT/'parent.fasta').write_text(parentseq)
oldmetrics=json.loads((BASE/'metrics.json').read_text());candidate_rows=oldmetrics['candidates_and_parent'];gate=json.loads((S/'WT_preparation_gate.json').read_text());assert gate['WT_preparation_gate_passed'] is False
acceptance={'status':'reference_candidate_exported_not_complete_WT_validated','reference_identity':'canonical unmodified baLAC_TCCC11368_WT; NOT CotA and NOT a variant','sequence_length':len(seq),'sequence_sha256':hashlib.sha256(seq.encode()).hexdigest(),'created_at_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'model_scope':'Whole protein plus four Cu and two assumed hydroxides; only the 42-atom T1 region has been optimized, with remaining protein fixed. Artificial QM caps and bulk solvent/ions excluded from exported PDB. This candidate is not a new complete force field.','T1_stationarity':t1,'TNC_preflight':{'atom_count':79,'basis_functions':851,'chemical_hypothesis':'3 Cu(II), 8 neutral imidazole rings, bridging OH and terminal OH, charge +4','trial_multiplicity':4,'physical_spin_selected':False,'SCF_converged':False,'first_attempt':first,'checkpoint_continuation':second,'total_completed_SCF_cycles':first['completed_SCF_cycles']+second['completed_SCF_cycles'],'median_continuation_cycle_seconds':median,'partial_energies_not_validated_results':True,'next_need':'Robust electronic convergence, SCF stability/local spin and broken-symmetry alternatives, protonation and environment assessment before TNC geometry/Hessian/charge fit.'},'WT_geometry':{'distance_csv':'WT_copper_distances.csv','angle_csv':'WT_copper_angles.csv','coordination_count_definition':'Assigned native donor inventory, not independently demonstrated retention','Cu_count':4,'geometry_metrics_are_validation':False},'predefined_WT_gate_unchanged':gate,'complete_parameter_set_ready':False,'whole_WT_validated':False,'task_metrics_status':{'identity':'verified WT sequence and export atom/source mapping','turnover':'No new kcat inference from structural calculations; prior sequence/service predictions preserved as preliminary','stability':'No new folding ddG, Tm or production-MD stability distribution','copper_fidelity':'Actual static distances/angles exported with T1/TNC scope labels; no independent retention or replicate tolerance','structural_quality':'No new matched full-protein quality score or relaxation gate on the assembled candidate','candidate_ranking':'No chemically validated rank or promoted variant','ABTS_pose_and_hydration':'Not evaluated by substrate-free T1/TNC preflights','production_MD':'0 ns; no mutants prepared'},'blocking_missing_parameters':['T1 Hessian/force constants and consistent whole-residue charges with boundary sensitivity','TNC converged physical-state/protonation representation, environment, Hessian and compatible ligand/oxygen charges','Consistent assembled WT copper/ligand/water topology and unchanged energy/relaxation/stability gate'],'costs_this_request':{'T1_resume_wall_seconds':t1['cost']['wall_seconds'],'TNC_preflight_and_continuation_wall_seconds':first['wall_seconds']+second['wall_seconds'],'total_scientific_wall_seconds':t1['cost']['wall_seconds']+first['wall_seconds']+second['wall_seconds'],'GPU_count':1,'CPU_threads':6,'external_service_submissions':0,'external_service_charges':0,'electricity_cost':None},'old_root_results_preserved':True,'chemistry_based_no_lead':False,'variant_promoted':None,'source_hashes':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [S/'prepared.pdb',S/'prepared_positions.npz',T1/'result.json',T1/'latest.chk',T1/'latest.npz',TNC/'model.json',TNC/'attempt_error.json',TNC/'SCF_continuation/attempt_error.json',BASE/'metrics.json',BASE/'shortlist.csv']}}
(OUT/'reference_status.json').write_text(json.dumps(acceptance,indent=2)+'\n')
bench=[{'measurement':'T1 maximum free atom gradient norm','new_value':t1['free_max_atom_norm_Eh_Bohr'],'comparison_value':4.5e-4,'units':'Eh/Bohr','scope':'conditional T1 stationarity, not full WT model validation','comparison':'below unchanged diagnostic threshold'},{'measurement':'T1 atom gradient RMS','new_value':t1['free_atom_rms_Eh_Bohr'],'comparison_value':3e-4,'units':'Eh/Bohr','scope':'conditional T1 stationarity, not full WT model validation','comparison':'below unchanged diagnostic threshold'}]
with (OUT/'benchmark_comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(bench[0]));w.writeheader();w.writerows(bench)
report=['TASK-001 WT reference candidate and actual calculation status','', 'Reference means the supplied unmodified baLAC WT, not optimized CotA and not a variant.','Created WT_reference_candidate.pdb with complete protein + 4 copper + 2 assumed hydroxides.','Only the T1 region has been locally optimized. TNC/protein bulk are NOT optimized or validated.','', 'T1: passed two consecutive accepted Cartesian raw-gradient checks and final reevaluation.',f"  Max free-atom gradient norm {t1['free_max_atom_norm_Eh_Bohr']:.6g} Eh/Bohr; RMS {t1['free_atom_rms_Eh_Bohr']:.6g} Eh/Bohr.",'  These establish conditional stationarity, not a Hessian-verified minimum or holo chemistry.','  Stationary T1 distances (A):']
for k,v in t1['Cu_donor_distances_A'].items():report.append(f'    {k}: {v:.4f}')
report+=['','TNC: 79-atom 3-Cu/8-imidazole/OH high-spin electronic preflight was prepared and run.','The initial 20-minute attempt stopped after 24 SCF cycles. One saved-orbital continuation','with an SCF level shift stopped at its 30-minute bound after 38 further cycles. Neither','reached electronic convergence; the partial energies are not reported as completed results.',f'Continuation measured about {median:.1f} seconds per SCF cycle; additional convergence time unknown.','A quartet trial is not the selected physical ground state. Broken-symmetry/protonation and','protein-environment alternatives remain unresolved. No TNC geometry optimization was run.','','Task outputs calculated here: WT identity, reference candidate coordinate/source map,','all four Cu sites static donor distances/angles and T1 stationarity benchmarks.','No kcat, folding ddG, Tm, ABTS pose, hydration ensemble or production-MD uncertainty was','fabricated from the local electronic calculations. Prior predictions and shortlist unchanged.','','No complete transferable copper force field is ready. T1 Hessian/consistent charge fit and','TNC electronic-state/parameterization remain required. The original WT gate stays false;','no mutant preparation, production MD, improved variant or chemistry-based no-lead claimed.','',f"This request recorded {acceptance['costs_this_request']['total_scientific_wall_seconds']/60:.2f} minutes scientific wall time on one GPU/six threads; external submissions/charges zero.",'No calculations remain running. All earlier outputs and failed attempts are preserved.']
(OUT/'REPORT.txt').write_text('\n'.join(report)+'\n')
snap=OUT/'scripts';snap.mkdir()
for name in ['resume_WT_T1_reference.py','prepare_TNC_reference.py','run_TNC_reference_preflight.py','resume_TNC_reference_SCF.py','export_WT_reference_candidate.py']:shutil.copy2(C/'scripts'/name,snap/name)
# Separate current follow-up manifests preserve the older v3 manifest snapshot.
for root in [OUT,T1,TNC]:
 files=sorted(p for p in root.rglob('*') if p.is_file() and p.name!='artifact_manifest_current.json')
 (root/'artifact_manifest_current.json').write_text(json.dumps([{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files],indent=2)+'\n')
print(json.dumps({'WT_reference_candidate':str(OUT/'WT_reference_candidate.pdb'),'T1_stationarity_passed':True,'TNC_SCF_converged':False,'TNC_total_SCF_cycles':acceptance['TNC_preflight']['total_completed_SCF_cycles'],'whole_WT_validated':False,'distances':len(rows),'angles':len(angles),'scientific_wall_minutes':acceptance['costs_this_request']['total_scientific_wall_seconds']/60,'report':str(OUT/'REPORT.txt')},indent=2))
