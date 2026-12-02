from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== repo leaderboard H3 rows ==='
grep -i 'H3' {ROOT}/research/antigen/evidence_001/repo_leaderboard.csv | head -20
echo '=== local mean_results H3 ==='
grep 'H3' {ROOT}/research/benchmark/sources/mean_results.csv | head -5
echo '=== scratch cb_csv leaderboard ==='
grep -i 'H3' /home/boltzmann10/.sci/cache/scratch/cb_csv.txt | head -10
""", timeout=30)
print(r["output"][:3500])
