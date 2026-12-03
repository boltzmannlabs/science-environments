import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ep = json.load(open(root/'plan_endpoints_draft.json'))['endpoints']
E = {e['id'].split('_')[0]: e['id'] for e in ep}   # 'E01' -> 'E01_framework_integrity'
def R(*codes): return [E[c] for c in codes]
FASTA = str(root/'inputs/stage0_sequences.fasta'); PDB = str(root/'inputs/stage0_complex.pdb')
S_FASTA='aa5b18a97e51dcce647ec291a12b882cb4d455cda0881864ab92bc53693ea621'; S_PDB='acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547'
def I(p, sha, role): return {'path': p, 'sha256': sha, 'role': role}
def S(id, op, tool, ver, kind, params, seed, inputs, deps, outs, endpoints, cmd, res):
    d = {"id":id,"workflow":"G1","operation":op,"tool":tool,"version":ver,"kind":kind,"parameters":params,"seed":seed,
         "inputs":inputs,"depends_on":deps,"outputs":[{"path":o} for o in outs],"required_endpoints":R(*endpoints),
         "cwd":".","command":cmd,"resources":res}
    return d
F = lambda: I(FASTA,S_FASTA,'framework+target'); C = lambda: I(PDB,S_PDB,'conditioning complex')
stages = [
 S("G1.P0_input_freeze","input_freeze","sha256sum","coreutils","manual",{},None,[F(),C()],[],["inputs/input_manifest.json"],[],None,{"cpu":1,"ram_mb":256,"gpu":False}),
 S("G1.D1_diffab_arm","cdr_codesign_design","DiffAb design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3]","diffab env ckpt 692113b6","local",
   {"cdrs":["H_CDR3","L_CDR3"],"num_samples":32,"batch":8,"config":"w3_h3l3_codesign.yml a042aac8","argv_provenance":"w3_design.sh 8fcf3731 frozen"},
   20261123,[F(),C()],["G1.P0_input_freeze"],["runs/out_h3l3_n32"],[],["bash","runs/d1_run.sh"],{"cpu":4,"ram_mb":16000,"gpu":True}),
 S("G1.D2_igdesign_arm","cdr_lmdesign_redesign","IgDesign ESM-2 3B LMDesign fp16 antigen-conditioned","igdesign env ckpt 7aa89778","local",
   {"regions":["hcdr3[98,107) T=0.5","lcdr3[88,98) T=0.5"],"seeds":"2000..2031","fp16":True,"driver":"w2_design_driver_run004.py (RUN constant only changed, COND-6)"},
   2000,[F(),C()],["G1.P0_input_freeze"],["runs/W2/outputs/w2_samples_raw.csv"],[],["bash","runs/d2_run.sh"],{"cpu":4,"ram_mb":28000,"gpu":True}),
 S("G1.C1_collect_dedup_gates","collect_dedup_gates","ev_gateseq.py a1e3bef3 + anarci_calls.py 14d416c8","frozen recipes","local",
   {"comparators":["H965","D12"],"dedup_key":"CDR-H3+L3","gates":"E01-E04"},None,[F()],["G1.D1_diffab_arm","G1.D2_igdesign_arm"],
   ["runs/EVAL/ev_gateseq.csv","runs/EVAL/anarci/anarci_results.json"],["E01","E02","E03","E04"],["bash","runs/c1_run.sh"],{"cpu":2,"ram_mb":4000,"gpu":False}),
 S("G1.E1_protenix_screening","structure_prediction_screening","protenix pred","protenix_base_default_v1.0.0 2b7d5a8b","local",
   {"seed":101,"samples":5,"chain_order":["VH","VL","PD1"],"fair_lock":True,"comparators_same_batch":True,"msa":"stage0 frozen MSA reuse w/ query-row replacement"},
   101,[F()],["G1.C1_collect_dedup_gates"],["runs/EVAL/ev_protenix_scores.csv","runs/EVAL/ev_protenix_poses.json"],["E05"],["bash","runs/e1_run.sh"],{"cpu":8,"ram_mb":24000,"gpu":True}),
 S("G1.E2_iface_metrics","interface_metric_calc","ev_iface.py 43da55a9","frozen recipe","local",
   {"denominator":26,"ca_cutoff_a":10.0},None,[F()],["G1.E1_protenix_screening"],["runs/EVAL/ev_iface.csv"],["E07","E08"],["bash","runs/e2_run.sh"],{"cpu":2,"ram_mb":4000,"gpu":False}),
 S("G1.E3_seqmetrics","sequence_metric_calc","ev_seqmetrics.py 73cc52a6","frozen recipe","local",
   {"comparators":["H965","D12"]},None,[F()],["G1.C1_collect_dedup_gates"],["runs/EVAL/ev_seqmetrics.csv"],["E10"],["bash","runs/e3_run.sh"],{"cpu":2,"ram_mb":4000,"gpu":False}),
 S("G1.S1_selection_freeze","deterministic_selection","ev_select.py cd29f5cd + run004 dual-cap extension","cd29f5cd + run004 diff","local",
   {"rank":["best_ipTM","epitope_overlap","liabilities","min_comparator_dist"],"shortlist":10,"cap_per_lane":4,"both_cap_readings":True,"freeze_before_outcome_inspection":True},None,[F()],
   ["G1.E1_protenix_screening","G1.E2_iface_metrics","G1.E3_seqmetrics"],["runs/EVAL/ev_select_report_run004.json","pd1_results/shortlist.csv"],["E11"],["bash","runs/s1_run.sh"],{"cpu":1,"ram_mb":2048,"gpu":False}),
 S("G1.E4_protenix_refinement","structure_prediction_refinement","protenix pred","protenix_base_default_v1.0.0 2b7d5a8b","local",
   {"seeds":[101,102,103],"samples":5,"archive_screen5":True},101,[F()],["G1.S1_selection_freeze"],["runs/EVAL/ev_refine_scores.csv"],["E06"],["bash","runs/e4_run.sh"],{"cpu":8,"ram_mb":24000,"gpu":True}),
 S("G1.E5_boltz2_concordance","independent_concordance","boltz2 struct-filter","boltz2_conf.ckpt 090e82ac","local",
   {"seed":37,"samples":1,"layout":"A=VH B=VL C=PD-1","flock_wrap":True,"comparators_identical_argv":True},37,[F()],["G1.S1_selection_freeze"],["runs/EVAL/boltz2/bz_summary_run004.json"],["E09"],["bash","runs/e5_run.sh"],{"cpu":4,"ram_mb":20000,"gpu":True}),
 S("G1.R1_assemble_outputs","bundle_assembly","C9 label-guard assembler run004-v1","run004-v1","local",
   {"five_classes":True,"lint_blocks_report":True,"c93_wording":"UniProt-canonical C93; 4ZQK SER93 construct artifact","h965_locator":"Supplementary Table 7"},None,[F()],
   ["G1.E4_protenix_refinement","G1.E5_boltz2_concordance"],["pd1_results/designed_sequences.fasta","pd1_results/metrics.json","pd1_results/benchmark_comparison.csv","pd1_results/report.md"],["E12","E13","E14"],["bash","runs/r1_run.sh"],{"cpu":1,"ram_mb":2048,"gpu":False}),
]
plan = {"workflows":[{"id":"G1","objective":"Matched two-arm comparison of DiffAb codesign vs IgDesign fp16 CDR redesign on the fixed humanized IGHV3-23/IGKV1-5 framework conditioned on the same PD-1 complex, evaluated under a frozen matched stack with H965/D12 comparators, producing pd1_results/ with a five-class benchmark_comparison.csv"}],
        "endpoints": ep, "stages": stages}
(root/'plan_run004_g1.json').write_text(json.dumps(plan, indent=2)+'\n')
cov=set(); [cov.update(s['required_endpoints']) for s in stages]
req={e['id'] for e in ep if e.get('required',True)}
print('missing coverage:', req-cov); print('ids:', [s['id'] for s in stages]); print('unique:', len({s['id'] for s in stages})==len(stages))