from sci_tools import read_file, terminal
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
# report_v2.md around L55-70
c=read_file(f"{base}/acvr2b_results/report_v2.md", offset=54, limit=16)["content"]
print("=== report_v2.md L54-70 ===")
print(c)
print("=== shortlist.csv header (canonical) ===")
print(read_file(f"{base}/acvr2b_results/shortlist.csv", limit=2)["content"])
print("=== shortlist_v2.csv header ===")
print(read_file(f"{base}/acvr2b_results/shortlist_v2.csv", limit=3)["content"])
