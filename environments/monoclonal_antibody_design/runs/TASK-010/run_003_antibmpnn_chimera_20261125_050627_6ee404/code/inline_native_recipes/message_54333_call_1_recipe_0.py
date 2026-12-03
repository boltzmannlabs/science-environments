from sci_tools import read_file
# Look at evaluation metrics and per-complex CSV structure for both workflows
for p in [
 "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w1_v2/evaluation_metrics.json",
 "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/eval_v2/evaluation_metrics.json",
]:
    r=read_file(p, limit=120)
    print("="*30, p)
    print(r["content"][:4000])
