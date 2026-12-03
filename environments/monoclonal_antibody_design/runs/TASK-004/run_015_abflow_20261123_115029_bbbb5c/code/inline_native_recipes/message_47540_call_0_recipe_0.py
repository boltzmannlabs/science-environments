import json, hashlib, csv, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
freeze=json.load(open(NEW+'/runs/s4_freeze/freeze_manifest.json'))
metrics=json.load(open(NEW+'/runs/s5_eval/metrics_per_candidate.json'))['candidates']
summary=json.load(open(NEW+'/runs/s5_eval/metrics_summary.json'))
os.makedirs(NEW+'/lcat_results',exist_ok=True)
# 1) designed_sequences.fasta
with open(NEW+'/lcat_results/designed_sequences.fasta','w') as f:
    for m,c in zip(freeze['candidates'],metrics):
        f.write(f">{c['candidate_id']} run_006/007 WF-C-route-b CSP-fold+AntiBMPNN sample={c['sample']} score={m['score']} h3_sha256={m['h3_sha256'][:12]}\n")
        f.write(m['h3_designed']+'\n')
# also include the fold backbone as structure pointer record in fasta header set? keep sequences only.
# 2) metrics.json
metrics_json={'run_id':'run_006_agcdr_diff_gap_input_h3 + run_007_abflow_csp_ddg_selection_h3 (route b)',
 'task_id':'task_004_lcat_reference_fab_cdrh3_reconstruction',
 'fab_identity_note':'reference Fab is crystallization-tool Fab1 (chains C/B), NOT agonistic mAb 27C3; no agonist activity may be attributed',
 'mask':{'chain':'C','imgt':'105-117 incl. 111A-C/112A-C','residues':19},
 'conditioning':'CSP single fold of poly-GLY placeholder bridge (non-native, verified 0 clashes/12.42A antigen clearance) + antigen surface (released cache, reference-derived antigen-side, disclosed); NO native H3 sequence/coordinates/pose in generation',
 'freeze':{'manifest':'runs/s4_freeze/freeze_manifest.json','sha256':hashlib.sha256(open(NEW+'/runs/s4_freeze/freeze_manifest.json','rb').read()).hexdigest(),'before_native_unseal':True},
 'endpoint_definitions':{'EP1':'AAR position-wise /19','EP2':'CAAR over 12 native contact positions @6.6A','EP3a':'whole-Fv in-place CA RMSD (released-evaluator variant)','EP3b':'Kabsch-on-H3 then complex CA RMSD (Sec 5.2 variant, fresh impl)','EP3c':'H3 in-place CA RMSD (App C variant)','EP4':'TM-score merged Fv CA','EP5':'lDDT Fv backbone (all-atom unavailable: sequence-level candidates)','EP6':'DockQ v1 cdrh3-only — unavailable by construction (disclosed)','EP7':'contacts/clashes — unavailable (placeholder geometry)','EP8':'out-of-mask edits (0 by construction)','EP9':'freeze-manifest integrity'},
 'results':summary,'per_candidate':metrics,
 'expected_missing':summary['expected_missing'],
 'provenance':{'agcdr_pilot':{'job':'6b056214c45f4015f0eb3825','verdict':'negative — gap discarded, no H3 generated'},
  'antibmpnn':{'job':'6b059ec98b9d410520f99fee','attempt1_failed':'6b059dbb7fb17f3eac9cb40e (icode parse)'},
  'csp_fold':{'ckpt':'e079d3cf','output_sha256':'8883c0f9...'},
  'excluded':{'epitope_abgen':['6b044b2f8e07760a3d1b018f failed','6b053046e20bc548f6f4fe16 accepted/unknown preserved']}}}
json.dump(metrics_json,open(NEW+'/lcat_results/metrics.json','w'),indent=1)
# 3) shortlist.csv (frozen order = sample order)
with open(NEW+'/lcat_results/shortlist.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['rank','candidate_id','sample','h3_designed','h3_sha256','antiBMPNN_score','eligible','identity_to_native','notes'])
    for i,(m,c) in enumerate(zip(freeze['candidates'],metrics)):
        w.writerow([i+1,c['candidate_id'],c['sample'],c['h3_designed'],c['h3_sha256'],m['score'],'eligible' if not c['identity_to_native'] else 'flagged_identity_to_native',c['identity_to_native'],'frozen pre-unseal; ranking=AntiBMPNN sample order'])
# 4) benchmark_comparison.csv
agg=[('AAR',0.4234,0.1334,summary['EP1_AAR']['mean'],'higher'),('CAAR',0.2824,0.2037,summary['EP2_CAAR']['mean'],'higher'),
     ('TM-score',0.9736,0.0090,summary['EP4'],'higher'),('lDDT',0.8522,0.0216,summary['EP5_bb'],'higher'),
     ('RMSD-A (Table1, def-ambiguous)',8.25,4.55,summary['EP3a'],'lower'),
     ('RMSD-b (Sec5.2 variant)',None,None,summary['EP3b'],'lower'),
     ('RMSD-c (AppC variant)',None,None,summary['EP3c'],'lower'),
     ('DockQ',0.423,0.161,None,'higher (unavailable by construction)')]
with open(NEW+'/lcat_results/benchmark_comparison.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['metric','published_60case_mean','published_SD','this_run_5BV7','direction','comparison_note'])
    for name,mn,sd,val,dr in agg:
        w.writerow([name,mn,sd,val,dr,'single-case context band only; no reproduction claim; Table1/Table2 scopes separate; RMSD variants EP3a/b/c labeled per frozen resolution'])
json.dump({'done':True},open('/tmp/pkg1.json','w'))
print('4 deliverables written')
