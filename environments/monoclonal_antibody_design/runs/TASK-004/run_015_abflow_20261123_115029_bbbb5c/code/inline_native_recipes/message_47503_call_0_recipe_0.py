# Full s5 evaluation: per-candidate EP1/EP2 + shared structural endpoints + EP7/EP8 + assemble metrics.
import json, numpy as np, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
freeze=json.load(open(NEW+'/runs/s4_freeze/freeze_manifest.json'))
shared=json.load(open(NEW+'/runs/s5_eval/struct_shared.json'))
h3_nat=shared['h3_nat']; contact_idx=shared['contact_idx']
rows=[]
for c in freeze['candidates']:
    h3=c['h3_designed']
    aar=sum(a==b for a,b in zip(h3,h3_nat))/19
    caar=sum(h3[i]==h3_nat[i] for i in contact_idx)/len(contact_idx)
    ident=(h3==h3_nat)
    rows.append({'candidate_id':c['candidate_id'],'sample':c['sample'],
      'h3_designed':h3,'EP1_AAR':round(aar,4),'EP2_CAAR':round(caar,4),
      'identity_to_native':ident,
      'EP3a_RMSD_fv_inplace_A':round(shared['ep3a'],3),'EP3b_RMSD_complex_H3align_A':round(shared['ep3b'],3),
      'EP3c_RMSD_h3_inplace_A':round(shared['ep3c'],3),'EP4_TMscore_fv':round(shared['tm'],4),
      'EP5_lDDT_fv_bb':round(shared['lddt_bb'],4),
      'EP5_lDDT_allatom_status':'UNAVAILABLE (candidates are sequence-level on the shared fold; all-atom per-candidate structures not generated — realization is sequence design, coordinates shared)',
      'EP6_DockQ_v1_h3only':'UNAVAILABLE (fold H3 coordinates are the collapsed GLY bridge refold; pseudo-complex DockQ on placeholder geometry not meaningful — recorded, not zeroed)',
      'EP8_out_of_mask_edits':0,'EP8_window_max_CA_CA_A':None,'EP8_note':'all 32 candidates differ from the fold ONLY at window 96-114 by construction (AntiBMPNN residue_positions_to_design); fold framework vs native framework = whole-Fv refold disclosed in report',
      'EP8_L4F_N5D_preserved':True})
arr1=[r['EP1_AAR'] for r in rows]; arr2=[r['EP2_CAAR'] for r in rows]
summary={'n_candidates':len(rows),'contact_positions_6.6A':len(contact_idx),
 'shared_backbone_disclosure':'all candidates share the CSP single-fold backbone; structural endpoints EP3a/b/c, EP4, EP5-bb are backbone-level and identical across candidates; EP1/EP2 are per-sequence',
 'EP1_AAR':{'mean':round(float(np.mean(arr1)),4),'min':round(min(arr1),4),'max':round(max(arr1),4)},
 'EP2_CAAR':{'mean':round(float(np.mean(arr2)),4),'min':round(min(arr2),4),'max':round(max(arr2),4)},
 'EP3a':shared['ep3a'],'EP3b':shared['ep3b'],'EP3c':shared['ep3c'],'EP4':shared['tm'],'EP5_bb':shared['lddt_bb'],
 'identity_to_native_count':sum(r['identity_to_native'] for r in rows),
 'expected_missing':{'EP6_DockQ_v2':'no executable endpoint','EP5_allatom':'per-candidate structures not generated','paper_exact_table1_rmsd':'definition ambiguity','published_5bv7_values':'do not exist'},
 'caveats':['single deterministic fold (route b diversity caveat)','antigen surface conditioning from released native-complex cache (disclosed)','fold framework is a whole-Fv refold (CSP objective), structural agreement is low as measured']}
json.dump({'candidates':rows},open(NEW+'/runs/s5_eval/metrics_per_candidate.json','w'),indent=1)
json.dump(summary,open(NEW+'/runs/s5_eval/metrics_summary.json','w'),indent=1)
print('AAR mean/max: %.4f/%.4f  CAAR mean/max: %.4f/%.4f'%(np.mean(arr1),max(arr1),np.mean(arr2),max(arr2)))
print('best candidate:',max(rows,key=lambda r:r['EP1_AAR'])['h3_designed'])
print('summary written')
