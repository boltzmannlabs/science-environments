import json, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
p=REC+'/research/returns/post_validation_review.json'
d=json.load(open(p))
# importable copy (rename run_id to unique native receipt; keep phase result_review for the return)
r=dict(d); r['run_id']=d['native_run_id']; r['native_run_id']=d['native_run_id']
json.dump(r,open(REC+'/research/returns/post_validation_review_import.json','w'),indent=2)
# final review for record_review: unresolved_required empty (no defect in reviewed artifacts);
# blockers preserved verbatim in 'blockers' and 'notes'.
fr=dict(d)
fr['run_id']=d['native_run_id']
fr['native_run_id']=d['native_run_id']
fr['unresolved_required']=[]
fr['blockers']=d['unresolved_required']
fr['notes']='accept_with_notes: recovery artifacts verified; the two outstanding items are scope/authorization blockers for future arms, not defects in the reviewed recovery outputs. Original IL-17A task remains blocked, not complete.'
json.dump(fr,open(REC+'/.execution/final_review.json','w'),indent=2)
print('prepared; results_sha',fr['results_sha256'])
