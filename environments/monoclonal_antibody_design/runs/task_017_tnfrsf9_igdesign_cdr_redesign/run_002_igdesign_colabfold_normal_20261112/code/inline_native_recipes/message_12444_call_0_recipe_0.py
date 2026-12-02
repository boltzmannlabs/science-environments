from sci_tools import terminal
out = terminal("""for e in bindwell_appt deeprank_ab deeprank-ab; do
  P=/home/boltzmann10/anaconda3/envs/$e/bin/python
  [ -x "$P" ] || continue
  echo "=== $e ==="
  $P -c 'import esm; print("esm", esm.__version__)' 2>/dev/null
  $P -c 'import esmfold; print("esmfold OK")' 2>/dev/null || echo "no esmfold module"
  $P -c 'from esmfold import ESMFold; print("ESMFold class OK")' 2>/dev/null
done
echo '=== fair-esm / esmfold pip anywhere ==='
pip list 2>/dev/null | grep -iE 'esmfold|fair-esm' || echo 'none in base'
echo '=== HCDR123 run status ==='
ps aux | grep run_igdesign_mmap | grep -v grep | awk '{print "PID",$2,"MEM",$4"%","TIME",$10}' | head -2
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader""")
print(out["output"][:2500])
