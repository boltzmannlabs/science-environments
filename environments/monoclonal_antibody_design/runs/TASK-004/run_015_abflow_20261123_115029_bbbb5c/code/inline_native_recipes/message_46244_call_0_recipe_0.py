import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
finding={
 'finding':'prior frozen pool eligibility (steer pointers)',
 'wf2_diffab_pool':{'path':'runs/wf2_diffab/candidates_freeze.json','n':16,'files_present':16,
   'verdict':'INELIGIBLE for generation reuse: freeze record discloses "native H3 backbone included as DiffAb conditioning" — native held-out loop coordinates entered the generation input, violating the task input-isolation contract for any new-design use. Retained as historical evidence only.'},
 'wf1_abflow_pool':{'path':'runs/wf1_abflow/candidates_freeze.json',
   'verdict':'Eligible only as a clearly-labeled prior-run (run_001 lineage, pose-blind) pool; NOT usable for WF-C route (a) because route (a) is defined exclusively as assessment of run_006 S4 freeze, which does not exist (WF-B terminal negative). No pool reuse occurs.'},
 'route_decision':'WF-C route (b) confirmed: CSP (complex_structure_prediction.ckpt e079d3cf, pep-cache gate passed: run WITHOUT --pep_file) folds the leakage-free bridge complex; AntiBMPNN realizes the H3-window sequence on the predicted backbone; single-fold diversity caveat disclosed.',
 'next':'GPU smoke test queued behind task5 MD stage (shared lock, legitimate holder)'}
json.dump(finding,open(NEW+'/issues/pool_eligibility.json','w'),indent=1)
print('pool eligibility recorded')
