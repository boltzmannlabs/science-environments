from sci_tools import terminal
r = terminal("""
cd /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions
echo '=== driver tail ==='; tail -12 driver.log
echo '=== processes ==='; ps aux | grep -E 'boltz|W2_S2' | grep -v grep | head -20
echo '=== GPU ==='; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
echo '=== pilot done markers + cif ==='
for CID in 2q8b_H_L_A 2r0l_H_L_A 2xwt_A_B_C; do
  echo -n "$CID: "; [ -f $CID.done ] && echo -n 'done ' || echo -n 'NO-DONE '
  find "$CID.boltz" -name '*.cif' 2>/dev/null | wc -l
done
echo '=== last log lines for pilot ==='
for CID in 2q8b_H_L_A 2r0l_H_L_A 2xwt_A_B_C; do echo "--- $CID ---"; tail -3 $CID.boltz.log 2>/dev/null; done
""", timeout=60)
print(r["output"][:5000])
