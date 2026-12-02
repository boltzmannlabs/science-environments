import os

wd = "/home/boltzmann10/new_agent_science_env/antibody_design"
for t in ["task_006_vhh_ha_rsv_fixed_framework_design", "task_008_egfr_scfv_design"]:
    p = os.path.join(wd, t)
    print(f"=== {t} ===")
    for root, dirs, files in os.walk(p):
        dirs.sort()
        if ".execution" in root or "__pycache__" in root:
            continue
        depth = root.replace(p, "").count(os.sep)
        if depth <= 2:
            print(root.replace(wd+"/","") + "/" + (" ..." if depth==2 else ""))
    # show top-level run dirs fully
    for d in sorted(os.listdir(p)):
        fp = os.path.join(p, d)
        if os.path.isdir(fp) and d.startswith("run"):
            for sub in sorted(os.listdir(fp)):
                print("   ", d + "/" + sub)
