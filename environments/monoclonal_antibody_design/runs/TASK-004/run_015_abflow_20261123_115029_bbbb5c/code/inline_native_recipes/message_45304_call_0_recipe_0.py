import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
issue={
 'issue_id':'wfb_agcdr_diff_gap_negative_20261124',
 'stage':'s2-agcdr-submit','job':{'job_name':'agcdr_diff','doc_id':'6b056214c45f4015f0eb3825','state':'succeeded'},
 'finding':'agcdr_diff does not fill an internal CDR-H3 gap: service renumbered the gapped VH to contiguous 1..107 (gap discarded), redesigned only present CDRs (VH H1/H2 + VL L1/L2/L3), sequences passthrough. H3 absent in all 8 outputs.',
 'classification':'valid scientific negative (input-compatibility), not a tool malfunction; matches 2026-11-20 unmasked precedent (H3 passthrough)',
 'consequence':'WF-B cannot meet the H3 reconstruction objective; downstream s3-realize has no H3 to realize; WF-C route a (assessment of run_006 pool) has no H3-bearing pool',
 'preserved':'all 8 samples + reports retained under runs/s2_agcdr/out/; job recorded succeeded (it did run); no resubmission'}
json.dump(issue,open(NEW+'/issues/wfb_negative.json','w'),indent=1)
print('issue written')
