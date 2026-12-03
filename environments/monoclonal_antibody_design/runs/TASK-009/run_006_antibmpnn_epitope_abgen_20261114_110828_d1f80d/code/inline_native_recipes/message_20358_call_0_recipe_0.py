RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
print(open(RUN + "/inputs/execution_records/history/agent_scientist_log.md.before_compaction.txt").read()[2000:])
print("\n\n===== CURRENT LOG =====")
import os
cur = RUN + "/agent_scientist_log.md"
print(open(cur).read() if os.path.exists(cur) else "missing")
for alt in [RUN + "/logs/agent_scientist_log.md", RUN + "/logs/execution_summary.md"]:
    if os.path.exists(alt):
        print("\n---", alt, "---")
        print(open(alt).read()[-1500:])
