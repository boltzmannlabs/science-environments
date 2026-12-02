from sci_tools import terminal
import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
B=f"{ROOT}/chimera_cdr_results"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
manifest={
 "task_id":"task_010_chimera_epitope_conditioned_cdr_design",
 "task_file":"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md",
 "task_sha256":"77d187e06045af6c24f840f35f541fc6d8bb5e9ae81bc055660cc70e6dd58420",
 "plan_sha256":"b8b5d4921b9d89e30d753be32966bf4b58157f3f37ae02cb07323a273064d1b9",
 "bundle":B,
 "artifacts":[{"path":os.path.join(B,f),"sha256":sha(os.path.join(B,f)),"bytes":os.path.getsize(os.path.join(B,f))} for f in sorted(os.listdir(B)) if os.path.isfile(os.path.join(B,f))],
 "supporting":{
   "w1_metrics":os.path.join(ROOT,"runs_w1_v2/evaluation_metrics.json"),
   "w1_per_complex":os.path.join(ROOT,"runs_w1_v2/evaluation_per_complex.csv"),
   "w2_metrics":os.path.join(ROOT,"runs_w2/eval_v2/evaluation_metrics.json"),
   "w2_per_complex":os.path.join(ROOT,"runs_w2/eval_v2/evaluation_per_complex.csv"),
   "positive_control":os.path.join(ROOT,"work/p4_v2/converter_validation_report.json"),
   "mapping_tables":os.path.join(ROOT,"prep/mapping_tables.json"),
   "boltz2_reconciliation":os.path.join(ROOT,"runs_w2/boltz2_predictions/reconciliation.log"),
   "boltz2_validated":os.path.join(ROOT,"runs_w2/boltz2_predictions/boltz2_validated"),
   "published_mean":os.path.join(ROOT,"research/benchmark/sources/mean_results.csv"),
   "published_raad":os.path.join(ROOT,"research/benchmark/sources/raad_results.csv"),
 },
 "limitations":[
  "Executed metrics are Tier A 75-complex subset at K=1; published MEAN/RAAD rows are source-reported on full 292-set and not locally re-executed.",
  "W2 structural metrics are by construction (native backbone retained), not independent structure-prediction accuracy.",
  "Boltz-2 independent-structure arm is a bounded 3-complex msa:empty pilot only; 75 earlier .done markers were invalid (zero structures) and retired.",
  "Model-ranked shortlist is a K=1 reconstruction view; 20/74 top entries reproduce native H3; first genuinely altered design at rank 21."
 ]
}
p=f"{ROOT}/work/result_review_manifest.json"
with open(p,'w') as f: json.dump(manifest,f,indent=2)
print(json.dumps({"manifest":p,"n_artifacts":len(manifest["artifacts"]),"bundle_sha_files":[a["sha256"][:12] for a in manifest["artifacts"]]},indent=2))
