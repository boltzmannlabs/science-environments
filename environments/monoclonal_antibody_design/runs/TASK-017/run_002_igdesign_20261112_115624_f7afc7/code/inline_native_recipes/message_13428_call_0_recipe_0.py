from sci_tools import terminal
out = terminal("""T=/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign
echo '=== results/tnfrsf9_results ==='; ls -la $T/results/tnfrsf9_results/
echo '=== FASTA head ==='; head -8 $T/results/tnfrsf9_results/designed_sequences.fasta
echo '=== FASTA count ==='; grep -c '^>' $T/results/tnfrsf9_results/designed_sequences.fasta
echo '=== shortlist head ==='; head -4 $T/results/tnfrsf9_results/shortlist.csv | cut -c1-160
echo '=== source artifacts ==='; ls -la $T/source/""")
print(out["output"][:3000])
