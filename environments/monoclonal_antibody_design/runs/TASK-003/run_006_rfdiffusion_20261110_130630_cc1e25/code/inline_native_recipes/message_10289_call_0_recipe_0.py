from sci_tools import terminal
cmd='''/home/boltzmann10/anaconda3/bin/conda env list
printf '%s\n' '--- imports ---'
for py in /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/anaconda3/envs/*/bin/python; do
  [ -x "$py" ] || continue
  printf '%s: ' "$py"
  "$py" -c "import importlib.util; ms=[]; [ms.append(m) for m in ['torch','pytorch_lightning','transformers','tfold','Bio','sklearn','scipy'] if importlib.util.find_spec(m)]; print(','.join(ms))" 2>/dev/null
done | sed -n '1,120p'
'''
r=terminal(cmd,timeout=120); print(r['output'])