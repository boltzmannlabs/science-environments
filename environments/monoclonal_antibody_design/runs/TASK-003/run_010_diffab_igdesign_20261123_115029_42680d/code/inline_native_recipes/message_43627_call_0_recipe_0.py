import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def val(stage, ev):
    (root/'.execution'/f'{stage}_v2_evidence.json').write_text(json.dumps(ev))
    r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage',stage,'--evidence',str(root/'.execution'/f'{stage}_v2_evidence.json')],capture_output=True,text=True)
    print(stage, r.stdout.strip(), r.stderr.strip()[-250:])
    return r
sel = json.load(open(root/'runs/EVAL/ev_select_report_run004.json'))
val('G1.S1_selection_freeze_v2', {'outcome':'success',
 'summary':'Postprocess-only v2 of the frozen selection (invalidate reason: E5 frozen collector appends boltz2 reporting columns to shortlist.csv after S1 validation). Membership, ranks and freeze timestamp (2026-11-23T18:54:26Z) identical to ev_select_report_run004.json; selection-time column snapshot preserved in shortlist_strict_cap.csv (byte-unchanged). v2 report carries the annotation note.',
 'artifacts':[A('runs/EVAL/ev_select_report_run004_v2.json'), A('pd1_results/shortlist_v2.csv'), A('pd1_results/shortlist_strict_cap.csv')],
 'endpoints':[EP('E11','strict_cap 8 (4 IgDesign + 4 DiffAb); cap_then_fill 10; comparators excluded; freeze 2026-11-23T18:54:26Z','runs/EVAL/ev_select_report_run004_v2.json')]})
val('G1.E4_protenix_refinement_v2', {'outcome':'success',
 'summary':'Postprocess-only v2: refinement outputs byte-unchanged from the validated run (10/10 records x 15 poses; shortlist best-of-15 ipTM 0.65-0.8236 vs H965 0.6537 / D12 0.6195; 8/8 above H965). No GPU work rerun.',
 'artifacts':[A('runs/EVAL/ev_refine_scores_v2.csv'), A('runs/EVAL/ev_refine_run004.log')],
 'endpoints':[EP('E06','10/10 records refined (15 poses each); 8/8 shortlist above matched H965 best-of-15 ipTM 0.6537','runs/EVAL/ev_refine_scores_v2.csv')]})
bz = json.load(open(root/'runs/EVAL/boltz2/bz_summary_run004_v2.json'))
val('G1.E5_boltz2_concordance_v2', {'outcome':'negative',
 'summary':'Postprocess-only v2: concordance outputs byte-unchanged after the reporting-count fix (scores identical). Discordant result preserved: global ipTM sign-agreement 12/28 (0.4286), ab-ag pair 14/28 (0.5); Boltz-2 reorders comparators (H965 0.7502 < D12 0.8512). Predictors never averaged.',
 'artifacts':[A('runs/EVAL/boltz2/bz_summary_run004_v2.json'), A('runs/EVAL/boltz2/bz_collect_count_fix.patch')],
 'endpoints':[EP('E09', f"discordant: global {bz['concordance']['global_iptm']['fraction']}, ab-ag {bz['concordance']['ab_ag_pair_iptm']['fraction']} over 28 pairs; comparators identical argv",'runs/EVAL/boltz2/bz_summary_run004_v2.json')]})
val('G1.R1_assemble_outputs_v2', {'outcome':'success',
 'summary':'Postprocess-only v2 of the deliverable bundle (canonical names reused via runtime archive; archived bytes = R1-validated bytes incl. report fixes). pd1_results/ holds designed_sequences.fasta (124 records/62 pairs), metrics.json, shortlist set, benchmark_comparison.csv (454 rows, 6 classes, 0 lint violations), report.md (freeze ts rendered; 33/46 evaluated denominators).',
 'artifacts':[A('pd1_results/designed_sequences.fasta'), A('pd1_results/metrics.json'), A('pd1_results/benchmark_comparison.csv'), A('pd1_results/report.md'), A('pd1_results/shortlist.csv'), A('pd1_results/shortlist_v2.csv')],
 'endpoints':[EP('E12','arm-level summaries in metrics.json (DiffAb n=21 vs IgDesign n=25; ipTM medians 0.6357 vs 0.7046)','pd1_results/metrics.json'),
              EP('E13','published endpoints source_reported with locators; computed counterparts not_evaluated','pd1_results/benchmark_comparison.csv'),
              EP('E14','2 historical_context rows, campaign id + path + sha256, never pooled','pd1_results/benchmark_comparison.csv')]})