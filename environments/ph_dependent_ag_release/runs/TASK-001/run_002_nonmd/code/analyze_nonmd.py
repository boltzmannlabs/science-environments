"""No new MD: audit/reuse preparation coordinates and run static PROPKA."""
from pathlib import Path
import csv,datetime,hashlib,io,json,logging,os,shutil,sys,contextlib
import numpy as np
B=Path('.');RUN='run_002_nonmd'
R=B/'runs/TASK-001'/RUN;O=B/'results/TASK-001'/RUN;C=B/'config/tasks/TASK-001'/RUN
for p in [R,O,C]:p.mkdir(parents=True,exist_ok=True)
assert not (O/'verification.json').exists(),'Do not repeat completed analysis'
D=B/'src/TASK-002'/RUN/'tooling/python_deps';sys.path.insert(0,str(D))
from propka.run import single
old=B/'results/TASK-001/run_001_final'
src=old/'equilibration/matched_cph_1ns/combined_preparation_coordinate_timeseries.csv'
static=B/'runs/TASK-001/run_001_final/inputs/processed/prepared/clash_rollback/W1_clash_rollback.pdb'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def writecsv(name,rows):
 with (O/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
verification=json.loads((old/'equilibration/matched_cph_1ns/verification.json').read_text())
assert sha(src)==verification['artifact_sha256']['equilibration/matched_cph_1ns/combined_preparation_coordinate_timeseries.csv']
policy={'scope':'Non-MD analysis of retained, restrained preparation only plus static pKa prediction; not production PMF or new conformational ensemble','new_MD_steps':0,'source_coordinate_csv':str(src),'source_sha256':sha(src),'static_source':str(static),'static_source_sha256':sha(static),'statistics':'Each NVT/NPT phase at each pH separately; all 5001 rows retained in descriptive summaries; first 5000 observations partitioned into ten non-overlapping 100-ps blocks. The final endpoint is omitted only from equal-size block diagnostics. No trajectory subset chosen by outcome.','uncertainty':'SD/SE across ten blocks is a conditional diagnostic, not validated uncertainty of a pH effect or independent-replica inference; no p-values or production confidence intervals.','pKa':'PROPKA 3.5.1 empirical static model, no task-temperature calibration. Henderson-Hasselbalch independent-site protonation fractions from model pKa, not CpHMD occupancies or the production Hamiltonian.','omitted':'All new equilibration, CpHMD, GaMD, metadynamics and unbiased MD are withheld by user request; mandatory dynamic objectives remain unexecuted.'}
(C/'protocol.json').write_text(json.dumps(policy,indent=2)+'\n')
rows=list(csv.DictReader(src.open()));assert len(rows)==20004
fields=['CDR_backbone_RMSD_A','HCDR3_LCDR3_backbone_COM_distance_A'];summaries=[];blocks=[]
for stage in sorted(set(x['stage'] for x in rows)):
 for ph in [6.,7.4]:
  group=[x for x in rows if x['stage']==stage and float(x['pH'])==ph]
  times=np.array([float(x['time_ps']) for x in group]);assert len(group)==5001 and np.all(np.diff(times)>0)
  for field in fields:
   v=np.array([float(x[field]) for x in group]);assert np.isfinite(v).all()
   means=[]
   for k in range(10):
    a=v[k*500:(k+1)*500];means.append(float(a.mean()));blocks.append({'stage':stage,'pH':ph,'metric':field,'block':k,'first_time_ps':float(times[k*500]),'last_time_ps':float(times[(k+1)*500-1]),'frames':len(a),'mean_A':float(a.mean()),'scope':'RESTRAINED_PREPARATION_ONLY'})
   centered=v-v.mean();ft=np.fft.rfft(centered,n=2**int(np.ceil(np.log2(2*len(v)))));ac=np.fft.irfft(ft*np.conjugate(ft))[:len(v)]
   if ac[0]>0:
    ac=ac/ac[0];positive=0.
    for k in range(1,len(v)//2-1,2):
     pair=float(ac[k]+ac[k+1])
     if pair<=0:break
     positive+=pair
    tau=max(1.,1+2*positive);neff=len(v)/tau
   else:tau=1.;neff=float(len(v))
   summaries.append({'stage':stage,'pH':ph,'metric':field,'frames':len(v),'independent_trajectories':1,'start_time_ps':float(times[0]),'end_time_ps':float(times[-1]),'mean_A':float(v.mean()),'median_A':float(np.median(v)),'SD_A':float(v.std(ddof=1)),'q05_A':float(np.quantile(v,.05)),'q95_A':float(np.quantile(v,.95)),'min_A':float(v.min()),'max_A':float(v.max()),'blocks':10,'block_size_ps':100,'block_SD_A':float(np.std(means,ddof=1)),'conditional_block_SE_A':float(np.std(means,ddof=1)/np.sqrt(10)),'initial_positive_ACF_tau_frames':tau,'ACF_effective_frames_diagnostic':neff,'scope':'RESTRAINED_PREPARATION_ONLY_NOT_PRODUCTION'})
writecsv('preparation_coordinate_summary.csv',summaries);writecsv('preparation_block_means.csv',blocks)
comparison=[]
for stage in sorted(set(x['stage'] for x in rows)):
 for field in fields:
  a=next(x for x in summaries if x['stage']==stage and x['metric']==field and x['pH']==6.)
  z=next(x for x in summaries if x['stage']==stage and x['metric']==field and x['pH']==7.4)
  comparison.append({'stage':stage,'metric':field,'pH6_mean_A':a['mean_A'],'pH7_4_mean_A':z['mean_A'],'pH6_minus_pH7_4_mean_A':a['mean_A']-z['mean_A'],'interpretation':'Descriptive restrained preparation contrast; not an equilibrium pH effect or binding change','confidence_interval':'Not estimated: one preparation trajectory per condition; blocks not validated as independent replicas'})
writecsv('condition_comparison.csv',comparison)
shutil.copy2(src,O/'preparation_coordinate_timeseries.csv')
# Native PROPKA file and raw logs are retained; do not modify the prepared PDB.
shutil.copy2(static,R/'W1_static.pdb');before=sha(static);cwd=Path.cwd()
with (R/'propka.log').open('w') as log,contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
 logging.basicConfig(stream=log,level=logging.WARNING,force=True)
 os.chdir(R)
 try:mol=single(str(R/'W1_static.pdb'),write_pka=True)
 finally:os.chdir(cwd)
assert sha(static)==before
pka=R/'W1_static.pka';assert pka.exists()
text=pka.read_text();summary=text.split('SUMMARY OF THIS PREDICTION',1)[1].split('Free energy of',1)[0]
pkarows=[]
for line in summary.splitlines():
 bits=line.split()
 if len(bits)<5:continue
 try:resid=int(bits[1]);value=float(bits[3])
 except (ValueError,IndexError):continue
 aa=bits[0];ch=bits[2]
 if aa not in ['ASP','GLU','HIS','CYS','TYR','LYS','ARG','N+','C-']:continue
 for ph in [6.,7.4]:
  f=1/(1+10**np.clip(ph-value,-100,100));charge=(f-1 if aa in ['ASP','GLU','CYS','TYR','C-'] else f)
  pkarows.append({'chain':ch,'coordinate_residue_number':resid,'residue':aa,'model_pKa':value,'pH':ph,'independent_site_protonated_fraction':float(f),'independent_site_mean_charge_e':float(charge),'introduced_histidine':ch=='L' and resid in [89,91] or ch=='H' and resid==108,'evidence_stage':'STATIC_MODEL_PREDICTION_NOT_TITRATION_SAMPLING','temperature_calibration':'Not established at 310 K'})
assert pkarows
writecsv('static_protonation_estimates.csv',pkarows)
manifest={'run_id':RUN,'task':'TASK-001','original_task_status':'INCOMPLETE','nonmd_pass_status':'EXECUTED_WITH_EXPLICIT_DYNAMIC_OMISSIONS','new_MD_steps':0,'protocol':str(C/'protocol.json'),'source_hashes':{str(src):sha(src),str(static):sha(static)},'raw_propka':str(pka),'propka_log':str(R/'propka.log'),'no_publication_results_used':True,'versions':{'Python':sys.version,'numpy':np.__version__,'propka':'3.5.1'}}
(C/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
lines=['Task 001 non-MD evaluation','', 'No new MD was executed. The original MD-dependent task remains INCOMPLETE.','', 'Reused the verified 4-ns restrained preparation coordinate dataset (20004 phase records). All four phases are summarized separately; shared NVT/NPT boundary records are not pooled as independent observations.','', 'Descriptive contrasts (pH 6.0 minus 7.4; angstrom):']
for x in comparison:lines.append(f"  {x['stage']}, {x['metric']}: {x['pH6_minus_pH7_4_mean_A']:.8f}")
lines+=['','These contrasts do not demonstrate equilibrium pH-dependent conformations. Block SD/SE and autocorrelation-based effective-frame counts are diagnostics for correlated preparation data, not independent replica estimates.','',f'Static PROPKA predictions were calculated from the retained prepared W1 geometry for {len(pkarows)//2} titratable groups, with independent-site fractions evaluated at pH 6.0 and 7.4. These are not sampled protonation states, temperature-calibrated titration validation, or replacements for constant-pH dynamics.','', 'Still unavailable without required MD: production coordinate ensembles, conformational PMFs, basin populations, conventional comparisons, production uncertainty. No finite PMF or fabricated production metric was generated.','', 'Existing input validation, residue maps, sequence-fixed preparation and structural-QC records remain authoritative; no completed preparation stage was restarted.']
(O/'report.md').write_text('\n'.join(lines)+'\n')
artifacts={str(p):sha(p) for root in [R,O,C] for p in root.rglob('*') if p.is_file()}
result={'source_frames':len(rows),'summary_rows':len(summaries),'block_rows':len(blocks),'condition_contrasts':len(comparison),'static_protonation_rows':len(pkarows),'new_MD_steps':0,'artifacts_sha256':artifacts}
(O/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'comparison':comparison,'summary_rows':len(summaries),'static_groups':len(pkarows)//2,'report':str(O/'report.md')},indent=2))
