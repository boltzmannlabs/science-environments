import subprocess, json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Build a versioned FILE manifest for the s2 output directory (fixes the is_file trap)
out_dir=NEW+'/runs/s2_agcdr/out'
manifest={'manifest_version':'s2-agcdr-out-v1','created_utc':'2026-11-24T10:35:00Z',
 'job':{'job_name':'agcdr_diff','doc_id':'6b056214c45f4015f0eb3825','state':'succeeded','terminal_confirmed':True},
 'files':[]}
for root,_,files in os.walk(out_dir):
    for fn in sorted(files):
        p=os.path.join(root,fn)
        rel=os.path.relpath(p,NEW)
        manifest['files'].append({'path':rel,'sha256':sha(p),'bytes':os.path.getsize(p)})
manifest['file_count']=len(manifest['files'])
mp=NEW+'/runs/s2_agcdr/out_manifest.json'
json.dump(manifest,open(mp,'w'),indent=1)
print('manifest files:',manifest['file_count'])
# negative outcome evidence with file manifest as output artifact
ev={'outcome':'negative',
 'summary':'agcdr_diff pilot (6b056214c45f4015f0eb3825, succeeded, terminal receipt + all output hashes preserved) on the masked H3-gapped input: service renumbered chains contiguously, discarded the gap, redesigned only present CDRs (35 designable: VH H1/H2 + VL L1/L2/L3); all 8 samples retain the 107-residue masked VH with NO 19-res H3 insertion; sequences passthrough. Valid scientific negative for the gap-input H3 reconstruction hypothesis; raw outputs retained + hashed in out_manifest.json.',
 'artifacts':[
  {'path':'runs/s2_agcdr/out_manifest.json','sha256':sha(mp)},
  {'path':'runs/s2_agcdr/pilot_verdict.json','sha256':sha(NEW+'/runs/s2_agcdr/pilot_verdict.json')}],
 'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s2.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'replace-stage','--stage','s2-agcdr-submit','--file',NEW+'/execution/replacement_s2.json','--reason','Output-slot repair after terminal success: frozen plan declared a directory output (runs/s2_agcdr/out/) but ledger.artifact requires files; replacement keeps identical operation/endpoints/job history and declares the versioned file manifest runs/s2_agcdr/out_manifest.json as the output slot; no science rerun'],capture_output=True,text=True) if os.path.exists(NEW+'/execution/replacement_s2.json') else None
