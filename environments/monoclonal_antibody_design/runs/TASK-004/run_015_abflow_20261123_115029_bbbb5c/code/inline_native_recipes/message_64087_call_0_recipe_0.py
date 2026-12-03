import json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Document manifest drift erratum (metadata-only, scientific artifacts untouched)
erratum={'finding':'rvfresh.tr4.manifest-drift','nature':'metadata-only documentation erratum',
 'detail':'review_manifest_v2.sha256 pins src/injected/injection_verification.json at 76d87a28... (frozen 05:49); after the S1 metadata repair that file is byte-identical to injection_verification_v2.json (bc90856a...). Scientific attestation content (32 candidates, 0 failures, H3-name-only guarantee) is unchanged and independently cross-checked.',
 'action':'refresh only that single manifest line to the current on-disk hash; do not alter scientific artifacts, do not change any other manifest entry, do not change frozen timestamps',
 'verified_by':'MAIN sha256 recompute 2026-11-26'}
json.dump(erratum,open(R+'/review_erratum_manifest_drift.json','w'),indent=1)
# Refresh that one manifest line in a v3 manifest (never edit v2 in place)
lines=open(R+'/review_manifest_v2.sha256').read().splitlines()
out=[]
for ln in lines:
    h,path=ln.split('  ',1)
    if path=='src/injected/injection_verification.json':
        h=sha(R+'/'+path)
    out.append(f'{h}  {path}')
open(R+'/review_manifest_v3.sha256','w').write('\n'.join(out)+'\n')
print('v3 manifest written; entries:',len(out),'sha:',sha(R+'/review_manifest_v3.sha256')[:16])
# verify all v3 lines match disk
bad=[]
for ln in open(R+'/review_manifest_v3.sha256'):
    h,p=ln.rstrip('\n').split('  ',1)
    if sha(R+'/'+p)!=h: bad.append(p)
print('v3 mismatches:',bad[:5],'count',len(bad))
