import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ep = json.load(open(root/'plan_endpoints_draft.json'))['endpoints']
def I(p, sha, role): return {'path': p, 'sha256': sha, 'role': role}
FASTA = str(root/'inputs/stage0_sequences.fasta'); PDB = str(root/'inputs/stage0_complex.pdb')
S_FASTA='aa5b18a97e51dcce647ec297a12b882cb4d455cda0881864ab92bc53693ea621'; S_PDB='acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547'
stages = [
 {"id":"G1.P0_input_freeze","workflow":"G1","operation":"input_freeze","tool":"sha256sum","version":"coreutils","kind":"manual",
  "parameters":{}, "seed":None, "inputs":[I(FASTA,S_FASTA,'framework+target'),I(PDB,S_PDB,'conditioning complex')],
  "depends_on":[],"outputs":[{"path":"inputs/input_manifest.json"}],
  "required_endpoints":[],"cwd":".","command":None,
  "resources":{"cpu":1,"ram_mb":256,"gpu":False}},
 {"id":"G1.D1_diffab_arm","workflow":"G1","operation":"cdr_codesign_design","tool":"DiffAb design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3]","version":"diffab env ckpt 692113b6","kind":"local",
  "parameters":{"cdrs":["H_CDR3","L_CDR3"],"num_samples":32,"batch":8,"config":"w3_h3l3_codesign.yml a042aac8","model_argv_provenance":"w3_design.sh 8fcf3731 frozen"},
  "seed":20261123,
  "inputs":[I(FASTA,S_FASTA,'framework'),I(PDB,S_PDB,'complex')],
  "depends_on":["G1.P0_input_freeze"],"outputs":[{"path":"runs/out_h3l3_n32"}],
  "required_endpoints":[],"cwd":".","command":["bash","runs/d1_run.sh"],"resources":{"cpu":4,"ram_mb":16000,"gpu":True}},
 {"id":"G1.D2_igdesign_arm","workflow":"G1","parameters":{"regions":["hcdr3[98,107)","lcdr3[88,98)"],"temperature":0.5,"seeds":"2000..2031","fp16":True,"ckpt":"igdesign_acvr2b_holdout.ckpt 7aa89778"},
  "operation":"cdr_lmdesign_redesign","tool":"IgDesign ESM-2 3B LMDesign fp16 antigen-conditioned","version":"igdesign env","kind":"local","seed":2000,
  "inputs":[I(FASTA,S_FASTA,'framework'),I(PDB,S_PDB,'complex')],
  "depends_on":["G1.P0_input_freeze"],"outputs":[{"path":"runs/W2/outputs/w2_samples_raw.csv"}],
  "required_endpoints":[],"cwd":".","command":["bash","runs/d2_run.sh"],"resources":{"cpu":4,"ram_mb":28000,"gpu":True}},
 {"id":"G1.C1_collect_dedup_gates","workflow":"G1","operation":"collect_dedup_gates","tool":"ev_gateseq.py + anarci_calls.py","version":"recipes a1e3bef3/14d416c8","kind":"local",
  "parameters":{ "comparators":["H965","D12"],"dedup_key":"CDR-H3+L3","gates":"E01-E04"},
  "seed":None,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.D1_diffab_arm","G1.D2_igdesign_arm"],"outputs":[{"path":"runs/EVAL/ev_gateseq.csv"},{"path":"runs/EVAL/anarci/anarci_results.json"}],
  "required_endpoints":["E01","E02","E03","E04"],"cwd":".","command":["bash","runs/c1_run.sh"],"resources":{"cpu":2,"ram_mb":4000,"gpu":False}},
 {"id":"G1.E1_protenix_screening","workflow":"G1","operation":"structure_prediction_screening","tool":"protenix pred","version":"protenix_base_default_v1.0.0 2b7d5a8b","kind":"local",
  "parameters":{"seed":101,"samples":5,"chain_order":["VH","VL","PD1"],"fair_lock":True,"comparators_same_batch":True},
  "seed":101,
  "structures": "See full text above.",
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.C1_collect_dedup_gates"],"outputs":[{"path":"runs/EVAL/ev_protenix_scores.csv"},{"path":"runs/EVAL/ev_protenix_poses.json"}],
  "requirements_note":"Coverage C1 requires sequence-only rediffusion screening with frozen MSA reuse.",
  "required_endpoints":["E05"],"cwd":".","command":["bash","runs/e1_run.sh"],"resources":{"cpu":8,"ram_mb":24000,"gpu":True}},
 {"id":"G1.E2_iface_metrics","workflow":"G1","operation":"interface_metric_calc","tool":"ev_iface.py","version":"recipe 43da55a9","kind":"local","parameters":{"denominator":26,"ca_cutoff_a":10.0},"seed":None,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.E1_protenix_screening"],"outputs":[{"path":"runs/EVAL/ev_iface.csv"}],
  "required_endpoints":["E07","E08"],"cwd":".","command":["bash","runs/e2_run.sh"],"resources":{"cpu":2,"ram_mb":4000,"f gpu":False,"gpu":False}},
 {"id":"G1.E3_seqmetrics","workflow":"G1","run_id_note":"metric stage","operation":"sequence_metric_calc","tool":"ev_seqmetrics.py","version":"recipe 73cc52a6","kind":"local","parameters":{"comparators":["H965","D12"]},"seed":None,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.C1_collect_dedup_gates"],"outputs":[{"path":"runs/EVAL/ev_seqmetrics.csv"}],
  "required_endpoints":["E10"],"cwd":".","command":["bash","runs/e3_run.sh"],"resources":{"cpu":2,"ram_mb":4000,"gpu":False}},
 {"id":"G1.S1_selection_freeze","workflow":"G1","operation":"deterministic_selection","tool":"ev_select.py + run004 dual-cap extension","version":"cd29f5cd + run004 diff","kind":"local","parameters":{"rank":["best_ipTM","epitope_overlap","liabilities","min_comparator_dist"],"shortlist":10,"cap_per_lane":4,"both_cap_readings":True},"seed":None,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.E1_protenix_screening","G1.E2_iface_metrics","G1.E3_seqmetrics"],"outputs":[{"path":"runs/EVAL/ev_select_report_run004.json"},{"path":"pd1_results/shortlist.csv"}],
  "required_endpoints":["E11"],"cwd":".","command":["bash","runs/s1_run.sh"],"writes_note":"freeze timestamp written before refinement/concordance outcome inspection",
  "resources":{"cpu":1,"ram_mb":2048,"gpu":False}},
 {"id":"G G1.E4_protenix_refinement","workflow":"G1","operation":"structure_prediction_refinement","tool":"protenix pred","version":"protenix_base_default_v1.0.0 2b7d5a8b","kind":"local","parameters":{"seeds":[101,102,103],"samples":5,"archive_screen5":True},"seed":101,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.S1_selection_freeze"],"outputs":[{"path":"runs/EVAL/ev_refine_scores.csv"}],
  "required_endpoints":["E06"],"cwd":"." ,"command":["bash","runs/e4_run.sh"],"resources":{"cpu":8,"ram_mb":24000,"gpu":True}},
 {"id":"G1.E5_boltz2_concordance","workflow":"G1","operation":"independent_concordance","tool":"boltz2 struct-filter","version":"boltz2_conf.ckpt 090e82ac","kind":"local","parameters":{"seed":37,"samples":1,"layout":"A=VH B=VL C=PD-1","flock_wrap":True,"comparators_identical_argv":True},"seed":37,
  "inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.S1_selection_freeze"],"outputs":[{"path":"runs/EVAL/boltz2/bz_summary_run004.json"}],
  "required_endpoints":["E09"],"cwd":".","command":["bash","runs/e5_run.sh"],"resources":{"cpu":4,"ram_mb":20000,"gpu":True}},
 {"id":"G1.R1_assemble_outputs","workflow":"G1","operation":"bundle_assembly","tool":"C9 label-guard assembler (run004-authored)","version":"run004-v1","kind":"local","parameters":{"five_classes":True,"lint_blocks_report":True,"c93_wording":"UniProt-canonical C93; 4ZQK SER93 construct artifact","h965_locator":"Supplementary Table 7"},"seed":None,
  " outputs_note":"five deliverable files","inputs":[I(FASTA,S_FASTA,'framework')],
  "depends_on":["G1.E4_protenix_refinement","G1.E5_boltz2_concordance"],"outputs":[{"path":"pd1_results/designed_sequences.fasta"},{"path":"pd1_results/metrics.json"},{"path":"pd1_results/benchmark_comparison.csv"},{"path":"pd1_results/report.md"}],
  "required_endpoints":["E12","E13","E14"],"cwd":".","command":["bash","runs/r1_run.sh"],"resources":{"cpu":1,"ram_mb":2048,"gpu":False}},
]
# fix typos introduced above
for s in stages:
    s.pop('f gpu', None)
    s.pop(' outputs_note', None)
    s.pop('structures', None)
    s.pop('requirements_note', None)
    s.pop('writes_note', None)
    s.pop('run_id_note', None)
stages[7]['id'] = 'G1.E4_protenix_refinement'
# I set id with a typo "G G1..." -> fix
for s in stages:
    if s['id'].startswith('G G1'): s['id'] = 'G1.E4_protenix_refinement'
plan = {"workflows":[{"id":"G1","objective":"Matched two-arm comparison of DiffAb codesign vs IgDesign fp16 CDR redesign on the fixed humanized framework conditioned on the same PD-1 complex, evaluated under a frozen matched stack with H965/D12 comparators, producing pd1_results/ with five-class benchmark_comparison.csv"}],
        "endpoints": ep, "stages": stages}
(root/'plan_run004_g1.json').write_text(json.dumps(plan, indent=2)+'\n')
# sanity: required endpoints covered
cov = set()
for s in stages: cov.update(s['required_endpoints'])
req = {e['id'] for e in ep if e.get('required', True)}
print('missing coverage:', req - cov)
print('stage count:', len(stages), [s['id'] for s in stages])