from sci_tools import read_file, terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
for p in [
 f"{ROOT}/runs_w1_v2/evaluation_per_complex.csv",
 f"{ROOT}/runs_w2/eval_v2/evaluation_per_complex.csv",
]:
    r=read_file(p, limit=5)
    print("="*20, p.split('/')[-2:])
    print(r["content"][:1500])
# Check design sequences available
r = terminal(f"""
echo '=== w1 diffab design dir ==='; ls {ROOT}/runs_w1_v2/diffab_design | head; echo count: $(ls {ROOT}/runs_w1_v2/diffab_design | wc -l)
echo '=== w1 predictions ==='; ls {ROOT}/runs_w1_v2/predictions | head; echo count: $(ls {ROOT}/runs_w1_v2/predictions | wc -l)
echo '=== w2 design manifest head ==='
""", timeout=30)
print(r["output"][:2000])
