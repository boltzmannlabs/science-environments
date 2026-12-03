import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={'outcome':'negative',
 'summary':'Postprocessing adapter agcdr-terminal-manifest-v2 over the succeeded agcdr_diff job 6b056214c45f4015f0eb3825 (zip efb366e0...): all 8 generated samples retain the 107-residue masked VH with NO 19-res H3 insertion; service renumbered chains contiguously and redesigned only present CDRs (VH H1/H2 + VL L1/L2/L3, 35 designable); sequences passthrough. Valid scientific negative for the gap-input H3 reconstruction hypothesis. No new model job submitted by this adapter.',
 'artifacts':[
  {'path':'runs/s2_agcdr/postproc/terminal_manifest_v2.json','sha256':sha(NEW+'/runs/s2_agcdr/postproc/terminal_manifest_v2.json')},
  {'path':'runs/s2_agcdr/pilot_verdict.json','sha256':sha(NEW+'/runs/s2_agcdr/pilot_verdict.json')}],
 'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s2.json','w'))
print('evidence refreshed')
