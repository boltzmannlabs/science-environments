from sci_tools import terminal, read_file
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
out = terminal(f"ls {root}/research/records/", timeout=30)
print(out["output"])
# Peek at records structure
for f in ["antigen-researcher.json", "tool-scout.json", "benchmark-analyst.json", "workflow-scientist.json", "readiness-reviewer.json"]:
    try:
        d = read_file(f"{root}/research/records/{f}", limit=40)
        print(f"===== {f} =====")
        print(d["content"][:1500])
    except Exception as e:
        print(f"===== {f} ===== ERROR {e}")
