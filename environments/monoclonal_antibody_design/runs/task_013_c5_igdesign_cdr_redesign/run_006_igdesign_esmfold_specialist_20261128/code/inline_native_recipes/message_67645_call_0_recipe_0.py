import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
plan=json.load(open(RUN+"/execution/plan.json"))
def sh(rel): return hashlib.sha256((RUN/rel).read_bytes()).hexdigest()
def arts(paths): return [{"path":p,"sha256":sh(p)} for p in paths]
aar_def=plan["endpoints"][0]["definition"]; scr_def=plan["endpoints"][1]["definition"]
ev={
 "S0_inputs":{"outcome":"success","summary":"Verified pinned inputs, extracted VH/VL domains with native CDRs confirmed","artifacts":arts(["analysis/reference_domains.json"]),"endpoints":[]},
 "S1_hcdr3":{"outcome":"success","summary":"IgDesign HCDR3-only 1-shot (1) and 100-pool (100) executed under shared GPU lock with receipts","artifacts":arts(["runs/pools/hcdr3_1shot.csv","runs/pools/hcdr3_pool.csv","runs/pools/hcdr3_1shot.receipt.json","runs/pools/hcdr3_pool.receipt.json"]),"endpoints":[]},
 "S2_hcdr123":{"outcome":"success","summary":"IgDesign HCDR123 1-shot (1) and 100-pool (100) executed under shared GPU lock with receipts","artifacts":arts(["runs/pools/hcdr123_1shot.csv","runs/pools/hcdr123_pool.csv","runs/pools/hcdr123_1shot.receipt.json","runs/pools/hcdr123_pool.receipt.json"]),"endpoints":[]},
 "S3_aar":{"outcome":"success","summary":"Per-CDR AAR computed over 202 samples; HCDR3 1-shot 0.4667, pool max 0.6667, HCDR123 pool joint max 0.7419","artifacts":arts(["analysis/aar_evaluation.json","analysis/aar_samples.csv"]),"endpoints":[{"id":"native_aar","status":"computed","value":0.6667,"definition":aar_def,"control_id":"native_in_evaluator","evidence_path":"analysis/aar_evaluation.json"}]},
 "S4_struct":{"outcome":"success","summary":"Native + four candidates predicted with identical local ESMFold settings; 5 accepted models with pLDDT","artifacts":arts(["analysis/esmfold_predictions.json","results/c5_results/structures/esmfold/esmfold_native.pdb","results/c5_results/structures/esmfold/esmfold_ig3_s082.pdb","results/c5_results/structures/esmfold/esmfold_ig3_s096.pdb","results/c5_results/structures/esmfold/esmfold_ig123_s084.pdb","results/c5_results/structures/esmfold/esmfold_ig123_s005.pdb"]),"endpoints":[]},
 "S5_scrmsd":{"outcome":"success","summary":"Region-scoped CA scRMSD computed; native self-check 0.000 A; best candidate ig123_s084 Fv 0.263 A","artifacts":arts(["analysis/scrmsd_analysis.json"]),"endpoints":[{"id":"structural_consistency","status":"computed","value":0.263,"definition":scr_def,"control_id":"same_predictor_native_model","evidence_path":"analysis/scrmsd_analysis.json"}]},
 "S6_report":{"outcome":"success","summary":"Five required deliverables built, read back and verified: 10 FASTA records, 4 unique ranked candidates, 202 samples, zero protected mutations","artifacts":arts(["results/c5_results/designed_sequences.fasta","results/c5_results/shortlist.csv","results/c5_results/metrics.json","results/c5_results/benchmark_comparison.csv","results/c5_results/report.md"]),"endpoints":[{"id":"native_aar","status":"computed","value":0.6667,"definition":aar_def,"control_id":"native_in_evaluator","evidence_path":"results/c5_results/metrics.json"},{"id":"structural_consistency","status":"computed","value":0.263,"definition":scr_def,"control_id":"same_predictor_native_model","evidence_path":"results/c5_results/metrics.json"}]},
}
for k,v in ev.items():
    p=RUN/f"execution/evidence/{k}.json"; p.write_text(json.dumps(v,indent=2))
    print("evidence written",k)
