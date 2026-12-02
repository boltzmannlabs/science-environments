import os, re, csv, json
BASE = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design"
SRC = os.path.join(BASE, "src", "task_015_il36r_igdesign_cdr_redesign")
RES = os.path.join(BASE, "results", "task_015_il36r_igdesign_cdr_redesign")
RUNS = ["20261112_igdesign_hcdr3", "20261112_igdesign_hcdr123"]
SPEC_SRC = {"workflow.md", "run.yaml", "code", "inputs", "logs"}
SPEC_LOGS = {"agent_scientist_log.md", "execution_summary.md"}
SPEC_RES = {"report.md", "candidates.csv", "shortlist.csv", "sequences.fasta", "metrics.csv", "benchmark_comparison.csv", "structures", "raw"}
errors = []
if sorted(os.listdir(SRC)) != sorted(RUNS):
    errors.append(f"src task level: {os.listdir(SRC)}")
for run in RUNS:
    if set(os.listdir(os.path.join(SRC, run))) != SPEC_SRC: errors.append(run)
    if set(os.listdir(os.path.join(SRC, run, "logs"))) != SPEC_LOGS: errors.append(run + "/logs")
    if set(os.listdir(os.path.join(RES, run))) != SPEC_RES: errors.append("res " + run)
    # parse + counts still good
    list(csv.DictReader(open(os.path.join(RES, run, "candidates.csv"))))
    list(csv.DictReader(open(os.path.join(RES, run, "shortlist.csv"))))
    list(csv.DictReader(open(os.path.join(RES, run, "metrics.csv"))))
    list(csv.DictReader(open(os.path.join(RES, run, "benchmark_comparison.csv"))))
    json.load(open(os.path.join(SRC, run, "run.yaml")))
    # relative links resolve
    for root, _, fs in os.walk(os.path.join(SRC, run)):
        for x in fs + (["structures/README.md"] if root.endswith("results") else []):
            pass
    for sub, exts in [(os.path.join(SRC, run), (".md", ".yaml")), (os.path.join(RES, run), (".md",))]:
        for root, _, fs in os.walk(sub):
            for x in fs:
                p = os.path.join(root, x)
                if not x.endswith((".md", ".yaml")): continue
                text = open(p).read()
                for m in re.finditer(r"`((?:\.\./|\./)[\w./-]+\.[\w]+)`", text):
                    rel = m.group(1)
                    if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), rel))):
                        errors.append(f"broken link {os.path.relpath(p, BASE)} -> {rel}")
print("ERRORS:", len(errors))
for e in errors: print(" ", e)
print()
for run in RUNS:
    print(run, "OK" if not [e for e in errors if run in e] else "HAS ERRORS")
