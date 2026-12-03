import os, re, csv, json
BASE = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design"
bad = []
for sub in ["src/task_015_il36r_igdesign_cdr_redesign", "results/task_015_il36r_igdesign_cdr_redesign"]:
    for root, _, fs in os.walk(os.path.join(BASE, sub)):
        for x in fs:
            if not x.endswith((".md", ".json", ".csv", ".yaml")): continue
            p = os.path.join(root, x)
            text = open(p, encoding="utf-8", errors="replace").read()
            for m in re.finditer(r"`((?:\.\./|\./)[\w./-]+\.(?:md|csv|json|yaml|fasta|pdb|py|log))`", text):
                rel = m.group(1)
                if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), rel))):
                    bad.append(f"{os.path.relpath(p, BASE)} -> {rel}")
print("BROKEN RELATIVE LINKS:", len(bad))
for b in bad: print(" ", b)
# quick parse of every csv/json/yaml
n_ok = 0
for sub in ["src/task_015_il36r_igdesign_cdr_redesign", "results/task_015_il36r_igdesign_cdr_redesign"]:
    for root, _, fs in os.walk(os.path.join(BASE, sub)):
        for x in fs:
            p = os.path.join(root, x)
            if x.endswith(".csv"):
                list(csv.DictReader(open(p))); n_ok += 1
            elif x.endswith(".json") or (x == "run.yaml"):
                json.load(open(p)); n_ok += 1
print(f"parsed OK: {n_ok} csv/json/yaml files")
