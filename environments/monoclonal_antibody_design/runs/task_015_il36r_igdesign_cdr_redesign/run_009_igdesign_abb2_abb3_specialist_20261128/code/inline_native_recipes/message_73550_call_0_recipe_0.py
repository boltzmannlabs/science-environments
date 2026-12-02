import os, json, hashlib, datetime
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
V3=PHASE+'/results/il36r_results_v3'; VB=PHASE+'/results/il36r_results_v3b'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
arc=sorted([d for d in os.listdir(PHASE+'/research') if d.startswith('before_v3b_alias_')])[-1]
for d in ds:
    src=V3+'/'+d
    if os.path.islink(src): continue
    # verify archive byte-identical to authentic v3 manifest before replacing
    assert sha(PHASE+'/research/'+arc+'/'+d)==sha(src)
    os.remove(src)
    os.symlink(os.path.relpath(VB+'/'+d,os.path.dirname(src)),src)
decl={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'finding':'FRV3B-10','resolution':'FORMAL REDECLARATION of v3->v3b alias',
 'reason':'Frozen ledger required_outputs resolve to results/il36r_results_v3/*; authoritative corrected bundle is results/il36r_results_v3b/*. Authentic v3 bytes are preserved intact in research/'+arc+'/ and their hashes remain recorded in research/result_manifest_v3.json. The v3 paths are relative symlinks to the corrected v3b files so path resolution and validated evidence agree.',
 'v3_archive_hashes':{d:sha(PHASE+'/research/'+arc+'/'+d) for d in ds},
 'v3b_authoritative_hashes':{d:sha(VB+'/'+d) for d in ds}}
json.dump(decl,open(PHASE+'/research/FRV3B_10_alias_declaration.json','w'),indent=2)
print('alias re-established and formally declared')
