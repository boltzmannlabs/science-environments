import json, hashlib, shutil, os
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
NEW=OLD+'/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
src=OLD+'/research/antigen_researcher_v2.research.json'
dst=NEW+'/research/antigen_researcher_v2.research_original_preserved.json'
shutil.copyfile(src,dst)
d=json.load(open(src))
d['native_run_id']='sa-0-a4dc06ae'  # actual native receipt from the original campaign dispatch
packet=NEW+'/research/ledger_import_packets/sa-0-a4dc06ae.json'
json.dump(d,open(packet,'w'),indent=1)
audit={'created_at':'2026-11-24T10:05:00Z','author':'MAIN (glm-5.3) operator adapter',
 'purpose':'Ledger import adapter for the retained original antigen research return; original preserved byte-for-byte',
 'source_path':src,'source_sha256':sha(src),'preserved_copy':dst,'preserved_sha256':sha(dst),
 'packet':packet,'packet_sha256':sha(packet),'source_native_run_id':'sa-0-a4dc06ae',
 'changes':['Attach native_run_id when absent (from the original campaign coordinator report: sa-0-a4dc06ae).','Use the task-owned preserved copy + this audit as ledger artifacts.'],
 'note':'Original antigen research retained per USER_REQUEST; no findings altered; scientific_execution_performed=false preserved.'}
json.dump(audit,open(NEW+'/research/ledger_import_packets/sa-0-a4dc06ae.audit.json','w'),indent=1)
# patch packet artifacts to task-owned paths (in-root), retaining originals in external list
d2=json.load(open(packet))
d2['artifacts']=[{'path':'research/antigen_researcher_v2.research_original_preserved.json','sha256':sha(dst)},
                 {'path':'research/ledger_import_packets/sa-0-a4dc06ae.audit.json','sha256':sha(NEW+'/research/ledger_import_packets/sa-0-a4dc06ae.audit.json')}]
d2['external_sources_preserved']=[{'path':a['path'],'sha256':a['sha256']} for a in json.load(open(src)).get('artifacts',[])]
json.dump(d2,open(packet,'w'),indent=1)
print('antigen packet ready; findings:',len(d2.get('findings',[])))
