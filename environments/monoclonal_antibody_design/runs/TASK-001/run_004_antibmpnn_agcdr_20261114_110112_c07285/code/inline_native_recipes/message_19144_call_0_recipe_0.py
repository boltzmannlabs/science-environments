# Final monoclonal.md compliance verification for run_001 + runs 002/003
import os, json, csv
BASE = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T = "task_001_her2_trastuzumab_interaction_optimization"
ok, miss = [], []
def chk(label, path, kind="f"):
    p = os.path.join(BASE, path)
    e = os.path.isfile(p) if kind == "f" else os.path.isdir(p)
    (ok if e else miss).append(label)

# run_001 source
for f in ["workflow.md", "run.yaml", "logs/agent_scientist_log.md", "logs/execution_summary.md"]:
    chk("src/%s/run_001.../%s" % (T, f), "src/%s/run_001_antibmpnn_matched/%s" % (T, f))
chk("configs/%s/run_001.json" % T, "configs/%s/run_001_antibmpnn_matched.json" % T)
# results artifact set
R = "results/%s/run_001_antibmpnn_matched" % T
for f in ["report.md", "candidates.csv", "shortlist.csv", "sequences.fasta", "metrics.csv", "benchmark_comparison.csv"]:
    chk("results/%s" % f, "%s/%s" % (R, f))
chk("structures/", "%s/structures" % R, "d")
chk("raw/", "%s/raw" % R, "d")
# runs 002/003 non-execution records
for r in ["run_002_agcdr_backbone", "run_003_igdesign_inverse_fold"]:
    chk("src/%s/%s/workflow.md" % (T, r), "src/%s/%s/workflow.md" % (T, r))
    chk("configs/%s/%s.json" % (T, r), "configs/%s/%s.json" % (T, r))

print("MISSING:", miss if miss else "none")
print("present:", len(ok))

# counts sanity
rows = list(csv.DictReader(open(BASE + "/" + R + "/candidates.csv")))
sl = list(csv.DictReader(open(BASE + "/" + R + "/shortlist.csv")))
mc = list(csv.DictReader(open(BASE + "/" + R + "/metrics.csv")))
print("candidates:", len(rows), "shortlist:", len(sl), "metrics rows:", len(mc), "(expect 9x9=81)")
fasta = open(BASE + "/" + R + "/sequences.fasta").read().count(">")
print("fasta records:", fasta, "(expect 2 + 76 = 78)")
# config JSON fields
cfg = json.load(open(BASE + "/configs/%s/run_001_antibmpnn_matched.json" % T))
need = ["task_id","run_id","workflow_id","status","lineage","task_requirements","input_inventory","workflow_plan","stages","artifact_links","completion_summary"]
print("config missing fields:", [k for k in need if k not in cfg] or "none")
