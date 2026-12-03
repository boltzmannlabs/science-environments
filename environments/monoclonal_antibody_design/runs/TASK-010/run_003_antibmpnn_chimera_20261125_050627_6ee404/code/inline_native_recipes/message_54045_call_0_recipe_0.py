from sci_tools import terminal
r = terminal("""
OUT=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions
echo '=== test_msa predictions ==='
find "$OUT/test_msa" -name '*.cif' -o -name '*.pdb' | head -20
echo '=== test_msa confidence ==='
find "$OUT/test_msa" -type f | grep -iE 'confidence|json' | head -20
echo '=== current pilot full log grep ==='
for CID in 2q8b_H_L_A 2r0l_H_L_A 2xwt_A_B_C; do
  echo "--- $CID ---"
  grep -E 'Generating MSA|Missing MSA|Predicting|Writing|rc=|Error|Traceback|Skipping' "$OUT/$CID.boltz.log" 2>/dev/null | tail -8
done
echo '=== boltz CLI msa options ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz predict --help 2>&1 | grep -iE 'msa|output_format|out_dir|cache' | head -40
""", timeout=60)
print(r["output"][:6000])
