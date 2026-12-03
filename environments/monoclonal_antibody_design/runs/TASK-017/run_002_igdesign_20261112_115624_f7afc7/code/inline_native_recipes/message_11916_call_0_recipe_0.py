from sci_tools import terminal
out = terminal("""echo '=== esm/ESMFold in envs ==='
for e in /home/boltzmann10/anaconda3/envs/*/; do
  en=$(basename $e)
  if [ -x "$e/bin/python" ]; then
    if "$e/bin/python" -c 'import esm' 2>/dev/null; then echo "ESM in: $en"; fi
    if "$e/bin/python" -c 'import esmfold' 2>/dev/null; then echo "ESMFOLD in: $en"; fi
  fi
done 2>/dev/null
echo '=== colabfold ==='
which colabfold 2>/dev/null; ls /home/boltzmann10/colabfold* 2>/dev/null | head -3
echo '=== esm pip in base ==='
/home/boltzmann10/anaconda3/bin/python -c 'import esm' 2>&1 | tail -1""")
print(out["output"][:2000])
