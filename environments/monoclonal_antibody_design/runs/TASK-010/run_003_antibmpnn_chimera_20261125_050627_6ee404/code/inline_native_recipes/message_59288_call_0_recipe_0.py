from sci_tools import terminal
import json, hashlib, os, datetime, time
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
B=f"{ROOT}/chimera_cdr_results"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
print("now:", datetime.datetime.utcnow().isoformat(), "epoch", time.time())
# Verify bundle still matches the original manifest (frozen unchanged)
old=json.load(open(f"{ROOT}/work/result_review_manifest.json"))
drift=[a["path"].split("/")[-1] for a in old["artifacts"] if sha(a["path"])!=a["sha256"]]
print("bundle drift vs original manifest:", drift or "NONE")
# Create fresh post-validation review manifest
man={
 "task_id":"task_010_chimera_epitope_conditioned_cdr_design",
 "purpose":"post-validation independent result review (controller closure timing repair)",
 "frozen_at": datetime.datetime.utcnow().isoformat()+"Z",
 "task_sha256":"77d187e06045af6c24f840f35f541fc6d8bb5e9ae81bc055660cc70e6dd58420",
 "plan_sha256":"b8b5d4921b9d89e30d753be32966bf4b58157f3f37ae02cb07323a273064d1b9",
 "stage_validation_epoch":1795591653.5810356,
 "bundle":B,
 "artifacts":[{"path":os.path.join(B,f),"sha256":sha(os.path.join(B,f)),"bytes":os.path.getsize(os.path.join(B,f))} for f in sorted(os.listdir(B)) if os.path.isfile(os.path.join(B,f))],
 "supporting":{
   "w1_metrics":f"{ROOT}/runs_w1_v2/evaluation_metrics.json",
   "w1_per_complex":f"{ROOT}/runs_w1_v2/evaluation_per_complex.csv",
   "w2_metrics":f"{ROOT}/runs_w2/eval_v2/evaluation_metrics.json",
   "w2_per_complex":f"{ROOT}/runs_w2/eval_v2/evaluation_per_complex.csv",
   "positive_control":f"{ROOT}/work/p4_v2/converter_validation_report.json",
   "mapping_tables":f"{ROOT}/prep/mapping_tables.json",
   "boltz2_reconciliation":f"{ROOT}/runs_w2/boltz2_predictions/reconciliation.log",
   "boltz2_validated":f"{ROOT}/runs_w2/boltz2_predictions/boltz2_validated",
   "published_mean":f"{ROOT}/research/benchmark/sources/mean_results.csv",
   "published_raad":f"{ROOT}/research/benchmark/sources/raad_results.csv",
 },
 "limitations":[
  "Executed metrics are Tier A 75-complex subset at K=1; published MEAN/RAAD rows are source-reported on full 292-set, not locally re-executed.",
  "W2 structural metrics are by construction (native backbone retained), not independent structure-prediction accuracy.",
  "Boltz-2 arm is a bounded 3-complex msa:empty pilot; 75 earlier rc0/.done markers retired as invalid.",
  "Model-ranked shortlist is a K=1 reconstruction view, not best-of-K or novelty ranking; 20/74 top entries reproduce native H3."
 ]
}
p=f"{ROOT}/work/post_validation_review_manifest.json"
json.dump(man,open(p,'w'),indent=2)
print("fresh manifest:",p,"n_artifacts",len(man["artifacts"]))
