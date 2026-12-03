import json, hashlib, os
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
bak=RUN/"execution/ledger_backups/20261128T061500Z"
c=sqlite3.connect(str(bak/"ledger.sqlite3")) if False else None
# read frozen task/plan from backup via sqlite
import sqlite3
conn=sqlite3.connect(str(bak/"ledger.sqlite3"))
meta={k:json.loads(v) for k,v in conn.execute("select key,value from meta")}
task=meta["task"]; oldplan=meta["plan"]
print("required_outputs:",task["required_outputs"])
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
sh=lambda rel: hashlib.sha256((RUN/rel).read_bytes()).hexdigest()
# minimal plan: stages validate existing evidence, plain inputs (no from_stage)
stages=[]
def manual(sid,endpoint_ids,artifacts,summary,inputs):
    return {"id":sid,"workflow":"wf_report","operation":"reconcile_verified_"+sid,"tool":"existing verified artifacts (no science rerun)","version":"rebuild-20261128",
      "inputs":[{"path":p,"sha256":sh(p)} for p in inputs],"parameters":{"note":summary},"seed":None,"depends_on":[],
      "outputs":[{"path":p,"sha256":sh(p)} for p in artifacts],"required_endpoints":endpoint_ids,"kind":"manual"}
stages.append(manual("R0_inputs",[],["analysis/reference_domains.json"],"verified VH/VL domains",["inputs/5i5k_HLB.pdb"]))
stages.append(manual("R1_hcdr3",[],["runs/pools/hcdr3_1shot.csv","runs/pools/hcdr3_pool.csv"],"IgDesign HCDR3 1+100 samples",["inputs/5i5k_HLB.pdb","inputs/ag_crop.json"]))
stages.append(manual("R2_hcdr123",[],["runs/pools/hcdr123_1shot.csv","runs/pools/hcdr123_pool.csv"],"IgDesign HCDR123 1+100 samples",["inputs/5i5k_HLB.pdb","inputs/ag_crop.json"]))
stages.append(manual("R3_aar",["native_aar"],["analysis/aar_evaluation.json","analysis/aar_samples.csv"],"AAR over 202 samples",["runs/pools/hcdr3_pool.csv","runs/pools/hcdr123_pool.csv"]))
stages.append(manual("R4_struct",[],["analysis/esmfold_predictions.json","results/c5_results/structures/esmfold/esmfold_native.pdb","results/c5_results/structures/esmfold/esmfold_ig3_s082.pdb","results/c5_results/structures/esmfold/esmfold_ig3_s096.pdb","results/c5_results/structures/esmfold/esmfold_ig123_s084.pdb","results/c5_results/structures/esmfold/esmfold_ig123_s005.pdb"],"5 ESMFold models",["analysis/reference_domains.json"]))
stages.append(manual("R5_scrmsd",["structural_consistency"],["analysis/scrmsd_analysis.json"],"region scRMSD",["analysis/esmfold_predictions.json"]))
stages.append(manual("R6_report",["native_aar","structural_consistency"],["c5_results/"+f for f in files],"required c5_results deliverables",["analysis/aar_evaluation.json","analysis/scrmsd_analysis.json"]))
plan={"workflows":[{"id":"wf_report","objective":"reconcile verified artifacts without science rerun"}],
      "endpoints":oldplan["endpoints"],"stages":stages}
(RUN/"execution/rebuild_plan.json").write_text(json.dumps(plan,indent=2))
json.dump({"task":task,"plan_sha256_source":str(bak)},open(RUN/"execution/rebuild_context.json","w"),indent=2)
print("rebuild plan ready with",len(stages),"stages")
