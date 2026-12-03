import json, hashlib, os, datetime
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
V3=PHASE+'/results/il36r_results_v3'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
scoped=json.load(open(V3+'/raw/e2_aar_scoped_v2.json'))
# corrected metrics at NEW path (v3/metrics_scoped_v2.json) - leave v3/metrics.json frozen from prior review
m=json.load(open(V3+'/metrics.json'))
m['version']='v3_scoped_e2_v2'; m['corrected_at']=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
m['E2_numeric_AAR']={"file":"raw/e2_aar_scoped_v2.json","sha256":sha(V3+'/raw/e2_aar_scoped_v2.json'),
 "denominators":{"HCDR3_only":12,"HCDR123":28},"protected_excluded":True,
 "DESIGN_A_stratified":{"HCDR3_best":scoped['arms']['DESIGN_A']['HCDR3']['best']['AAR'],"HCDR123_best":scoped['arms']['DESIGN_A']['HCDR123']['best']['AAR']},
 "DESIGN_B_HCDR3_first_of_24":scoped['arms']['DESIGN_B']['HCDR3']['first']['AAR'],
 "DESIGN_B_HCDR3_best_of_24":scoped['arms']['DESIGN_B']['HCDR3']['best']['AAR'],
 "DESIGN_C_HCDR3":scoped['arms']['DESIGN_C']['HCDR3']['best']['AAR']}
m['correction_note']='Scope fix: prior e2_aar_numeric.json incorrectly used joint28 for HCDR3-only designs and counted protected HCDR1/HCDR2; use e2_aar_scoped_v2.json only. No model outputs changed.'
json.dump(m,open(V3+'/metrics_scoped_v2.json','w'),indent=2)
# corrected report at NEW path
s=open(V3+'/report.md').read()
s+='\n\n## Scoped E2 correction v2 (this file; earlier v3 report bytes frozen)\n\n'
s+='- Scope bug fixed: HCDR3-only designs scored ONLY over 12 editable HCDR3 positions; HCDR123 designs over 28 positions. Protected HCDR1/HCDR2 are excluded from HCDR3-only denominators (error example: A_igdesign_hcdr3_sel33 = 8/12 = 0.6667, not 24/28).\n'
s+='- DESIGN_A stratified, not pooled: best HCDR3-only '+str(scoped['arms']['DESIGN_A']['HCDR3']['best']['AAR'])+' ('+scoped['arms']['DESIGN_A']['HCDR3']['best']['member']+'); best HCDR123 '+str(scoped['arms']['DESIGN_A']['HCDR123']['best']['AAR'])+' ('+scoped['arms']['DESIGN_A']['HCDR123']['best']['member']+').\n'
s+='- DESIGN_B (one NEW 24-draw HCDR3-only pool): first-of-24 '+str(scoped['arms']['DESIGN_B']['HCDR3']['first']['AAR'])+', best-of-24 '+str(scoped['arms']['DESIGN_B']['HCDR3']['best']['AAR'])+'; NOT an independently executed 1-shot/best-of-100.\n'
s+='- DESIGN_C declared HCDR3 mask, known-parent optimization; '+str(scoped['arms']['DESIGN_C']['HCDR3']['best']['AAR'])+'.\n'
s+='- Full-CDR identity values are retained only in a clearly separate descriptive field flagged includes_protected_CDRs=true/not_a_recovery_metric. Native control AAR 1.0 is a separate baseline, not a designed winner.\n'
open(V3+'/report_scoped_v2.md','w').write(s)
# versioned five-file bundle v3b
VB=PHASE+'/results/il36r_results_v3b'; os.makedirs(VB+'/raw',exist_ok=True)
import shutil
for f in ['designed_sequences.fasta','shortlist.csv','benchmark_comparison.csv']: shutil.copyfile(V3+'/'+f,VB+'/'+f)
shutil.copyfile(V3+'/metrics_scoped_v2.json',VB+'/metrics.json'); shutil.copyfile(V3+'/report_scoped_v2.md',VB+'/report.md')
shutil.copyfile(V3+'/raw/e2_aar_scoped_v2.json',VB+'/raw/e2_aar_scoped_v2.json')
for f in ['abb2_alt_scrmsd.json','abb3_alt_scrmsd_v3.json','alt_panel.json']:
    shutil.copyfile(V3+'/raw/'+f,VB+'/raw/'+f)
manifest={'phase':'alternatives_20261128T170632Z','version':'v3b_scoped_e2','bundle_dir':'results/il36r_results_v3b',
 'corrects':'v3 numeric E2 scope bug (HCDR3-only denominator 12, HCDR123 28; A stratified)','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'frozen_prior_bundle':'results/il36r_results/ (unchanged)','frozen_v3_bundle':'results/il36r_results_v3/ (unchanged)',
 'deliverables':{d:{'path':'results/il36r_results_v3b/'+d,'sha256':sha(VB+'/'+d)} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']},
 'e2_scoped':sha(VB+'/raw/e2_aar_scoped_v2.json')}
json.dump(manifest,open(PHASE+'/research/result_manifest_v3b.json','w'),indent=2)
print('v3b bundle written; scoped A H3',scoped['arms']['DESIGN_A']['HCDR3']['best']['AAR'],'H123',scoped['arms']['DESIGN_A']['HCDR123']['best']['AAR'])
