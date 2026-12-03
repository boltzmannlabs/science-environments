import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
man=json.load(open(NEW+'/research/ledger_import_packets/MANIFEST.json'))
for p in man['packets']:
    ok=sha(p['packet'])==p['packet_sha256']
    src_ok=sha(p['source'])==p['source_sha256']
    print(p['native_run_id'],p['worker'],'packet_sha_ok',ok,'source_sha_ok',src_ok,'findings',p['findings'],'errata',p['metadata_errata'],'src==final',p['source_json_equals_native_final'])
# check reviewer packet discrepancy note
r=json.load(open(NEW+'/research/ledger_import_packets/sa-0-c7fe0778.audit.json'))
print(json.dumps(r,indent=1)[:1500])
