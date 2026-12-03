import os

wd = "/home/boltzmann10/new_agent_scienece_env/antibody_design"
for t in ["task_006_vhh_ha_rsv_fixed_framework_design", "task_008_egfr_scfv_design"]:
    p = os.path.join(wd, t)
    print(f"=== {t} ===")
    for d in sorted(os.listdir(p)):
        fp = os.path.join(p, d)
        if os.path.isdir(fp):
            print(d + "/")
            if d.startswith("run"):
                for sub in sorted(os.listdir(fp)):
                    print("   ", sub)
        else:
            print(d)
