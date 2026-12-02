import json, sqlite3, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Packaging replacement for S_predictor_qualify_v1: same workflow, no endpoints, but extend outputs via evidence artifacts.
# replace-stage requires same output count/roles. Original had 1 output -> keep 1 output = a manifest covering all deliverables.
manifest={'schema_version':'1.0','purpose':'Recovery deliverable manifest: hashes of all required bundle files and reused validated artifacts with scope labels.',
 'files':{f:sha(REC+'/il17a_results/'+f) for f in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md','scope_erratum_v1.md','context_only_values_v1.json','il17a_target_blocker_v1.md','predictor_qualification_v1.json','abb2_native_control.pdb','matched_scrmsd_v1.json','sequences.fasta','candidates.csv','reused_artifact_scopes.json']},
 'scope':'Prior candidates/geometry = IL-17F-conditioned + antigen-free; new ABB2 control = antigen-free 6PPG geometry; no IL-17A binding evidence.'}
json.dump(manifest,open(REC+'/il17a_results/deliverable_manifest_v2.json','w'),indent=2)
print('manifest sha',sha(REC+'/il17a_results/deliverable_manifest_v2.json'))
# build replacement spec from original
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
row=dict(con.execute("select spec from stages where id='S_predictor_qualify_v1'").fetchone())
s=json.loads(row['spec'])
s['id']='S_package_v2'; s['operation']='assemble_recovery_bundle'; s['tool']='local assembly (versioned re-registration of validated artifacts)'; s['version']='2'
s['outputs']=[{'path':'il17a_results/deliverable_manifest_v2.json'}]
s['inputs']=[{'path':'research/phase1_independent_evidence_review_v1.json','sha256':sha(REC+'/research/phase1_independent_evidence_review_v1.json')}]
s['depends_on']=[]
json.dump(s,open(REC+'/.execution/replacement_package_v2.json','w'),indent=2)
print('replacement written')
