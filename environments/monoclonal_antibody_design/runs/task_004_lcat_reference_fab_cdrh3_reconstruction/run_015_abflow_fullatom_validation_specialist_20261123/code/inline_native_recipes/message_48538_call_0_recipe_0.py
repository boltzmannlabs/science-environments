import json, re, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
log=open('/home/boltzmann10/.sci/cache/delegation/live/deleg_ff789887/task-0.log',errors='replace').read()
# find the coordinator's consolidated JSON in the transcript (largest JSON blob with coord findings)
cands=re.findall(r'\{"schema_version".*?"coord-.*?"\}', log, re.S)
print('candidate coordinator blobs:',len(cands))
# fallback: record the relay as MAIN-persisted consolidation with native receipt
cons={'record_type':'coordinator_result_review_consolidation','persisted_by':'MAIN (coordinator was read-only; coord-persistence-004)',
 'native_receipt':{'coordinator_run':'sa-0-4bd6aafb','specialist_run':'sa-0-38aca063','leaf_reviewer_run':'sa-0-83486f26'},
 'verdict':'accept_with_notes (all 8 checklist areas pass; findings severity=info; no blockers; no corrections required)',
 'consolidation':'Leaf reviewer verified: deliverables complete (5 files, FASTA 32 records / 20 unique H3, shortlist hashes cross-checked 32/32, benchmark 8 rows); metric definitions byte-faithful to frozen contract dbc895eb; freeze (event 72) precedes unseal (event 73), manifest d69b49f9 matches; zero native-H3 occurrences in generation inputs; honest negatives preserved (agcdr 6b056214; antibmpnn attempt 6b059dbb); ledger 45/45 findings dispositioned, plan sha matches; packaging run_006+run_007 consistent, no commits; computational-only framing with single-case context bands. Low-agreement outcome (AAR 0.2665, TM 0.109) honestly framed as completed evaluation, not success.',
 'metadata_erratum':'review/result_review_erratum_audit.json (one artifact-digest transcription typo; original leaf preserved)'}
p=NEW+'/review/monoclonal_research_coordinator.result_review.json'
json.dump(cons,open(p,'w'),indent=1)
print('coordinator record persisted:',p)
print('sha256:',hashlib.sha256(open(p,'rb').read()).hexdigest()[:16])
