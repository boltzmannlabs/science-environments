import json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(NEW+'/execution/plan.json'))
s2=[s for s in plan['stages'] if s['id']=='s2-agcdr-submit'][0]
# Truthful manual postprocessing adapter
rep={
 'id':'s2-agcdr-terminal-manifest',
 'workflow':s2['workflow'],
 'operation':s2['operation'],  # unchanged operation text
 'tool':'agcdr-terminal-manifest-v2',  # truthful versioned postprocessing implementation
 'version':'agcdr-terminal-manifest-v2 (postprocessing adapter; consumes existing succeeded outputs; no new model job)',
 'inputs':[{'path':NEW+'/runs/s2_agcdr/out_manifest.json','sha256':sha(NEW+'/runs/s2_agcdr/out_manifest.json')}],
 'parameters':dict(s2['parameters']),
 'parameters_note':'scientific parameters unchanged from original s2-agcdr-submit; adapter only materializes the file manifest for the ledger',
 'seed':s2.get('seed'),
 'depends_on':['s0-reuse-gate'],
 'outputs':[{'path':'runs/s2_agcdr/out_manifest.json'}],
 'required_endpoints':s2['required_endpoints'],
 'kind':'manual'}
json.dump(rep,open(NEW+'/execution/replacement_s2_manual.json','w'),indent=1)
print('manual adapter written')
