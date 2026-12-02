import os, re
BASE = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design"
bad = []
for sub in ["src/task_015_il36r_igdesign_cdr_redesign", "results/task_015_il36r_igdesign_cdr_redesign",
            "src/readme.md", "results/README.md"]:
    full = os.path.join(BASE, sub)
    files = []
    if os.path.isfile(full):
        files = [full]
    else:
        for root, _, fs in os.walk(full):
            files += [os.path.join(root, x) for x in fs if x.endswith((".md", ".json", ".csv", ".yaml"))]
    for p in files:
        text = open(p, encoding="utf-8", errors="replace").read()
        d = os.path.dirname(p)
        for m in re.finditer(r"`([^`\n]*\.(?:md|csv|json|yaml|fasta|pdb|py|log))`", text):
            rel = m.group(1)
            if rel.startswith(("http", "/")) or "(" in rel:
                continue
            if not os.path.exists(os.path.normpath(os.path.join(d, rel))):
                bad.append(f"{os.path.relpath(p, BASE)} -> {rel}")
print("BROKEN LINKS:", len(bad))
for b in bad:
    print(" ", b)
