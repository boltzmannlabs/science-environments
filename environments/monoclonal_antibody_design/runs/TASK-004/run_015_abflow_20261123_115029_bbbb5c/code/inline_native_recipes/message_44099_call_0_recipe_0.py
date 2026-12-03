import hashlib, json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
BR=R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb'
txt=open(BR).read()
if not txt.endswith('END\n'):
    open(BR,'a').write('TER\nEND\n')
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
src=open(R+'/runs/s1_adapter/antibody_HL_masked.pdb').read().splitlines(keepends=True)
new=open(BR).read().splitlines(keepends=True)
src_kept=[l for l in src if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3)]
new_kept=[l for l in new if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3)]
print('framework+TER/END byte-identical after removing bridge:',src_kept==new_kept)
sha=hashlib.sha256(open(BR,'rb').read()).hexdigest()
print('final sha256:',sha)
# update verification record
v=json.load(open(R+'/runs/s4_abgen/attempt2_input/bridge_v6_independent_verification.json'))
v['framework_untouched']=bool(src_kept==new_kept)
v['sha256']=sha
v['file_completed_with_TER_END']=True
json.dump(v,open(R+'/runs/s4_abgen/attempt2_input/bridge_v6_independent_verification.json','w'),indent=1)
print(json.dumps(v,indent=1))
