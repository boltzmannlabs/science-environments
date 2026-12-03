# verify why framework_untouched compare failed: my exclusion of '104' rows from src but not residue 104 from new? check row sets
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
src=[l for l in open(R+'/runs/s1_adapter/antibody_HL_masked.pdb').read().splitlines(keepends=True)]
new=[l for l in open(R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge_v6.pdb').read().splitlines(keepends=True)]
src_kept=[l for l in src if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3)]
new_kept=[l for l in new if not (l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3)]
print('src rows:',len(src),'new rows:',len(new))
print('src kept (non-bridge):',len(src_kept),'new kept:',len(new_kept))
import difflib
diff=[d for d in difflib.unified_diff(src_kept,new_kept,lineterm='',n=0)]
print('diff lines:',len(diff))
print('\n'.join(diff[:12]))
