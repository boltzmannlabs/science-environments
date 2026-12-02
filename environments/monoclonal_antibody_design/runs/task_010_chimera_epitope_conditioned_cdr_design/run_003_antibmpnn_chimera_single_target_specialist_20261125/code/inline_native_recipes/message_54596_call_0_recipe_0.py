from sci_tools import terminal, read_file
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
B=f"{ROOT}/chimera_cdr_results"
r = terminal(f"""
echo '=== file sizes ==='; wc -l {B}/*
echo '=== fasta head ==='; head -6 {B}/designed_sequences.fasta
echo '=== shortlist head ==='; head -4 {B}/shortlist.csv
echo '=== benchmark_comparison ==='; cat {B}/benchmark_comparison.csv
echo '=== metrics top keys ==='; /home/boltzmann10/anaconda3/envs/struct-filter/bin/python -c "import json; d=json.load(open('{B}/metrics.json')); print(list(d.keys())); print('hashes:',len(d['candidate_hashes']))"
""", timeout=30)
print(r["output"][:6000])
