import subprocess, os

# Run the catalog exporter for this session
script = "/home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py"
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
out = os.path.join(task_dir, "research")
os.makedirs(out, exist_ok=True)

r = subprocess.run(
    ["python3", script, "--home", "/home/boltzmann10/.sci",
     "--session-id", "20261124_111714_c71b50",
     "--output", os.path.join(out, "tool_catalog.json")],
    capture_output=True, text=True, timeout=300)
print("RC", r.returncode)
print(r.stdout[-3000:])
print(r.stderr[-2000:])
print("\nresearch dir:", sorted(os.listdir(out)))
