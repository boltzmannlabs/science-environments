from sci_tools import terminal
cmd="/home/boltzmann10/anaconda3/bin/conda env list; printf '%s\n' '--- imports ---'; for py in /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/anaconda3/envs/*/bin/python; do [ -x \"$py\" ] || continue; printf '%s: ' \"$py\"; \"$py\" - <<'PY' 2>/dev/null
mods=[]
for m in ['torch','pytorch_lightning','transformers','tfold','Bio','sklearn','scipy']:
 try:
  x=__import__(m); mods.append(m+'='+getattr(x,'__version__','ok'))
 except Exception as e: pass
print(','.join(mods))
PY
done | sed -n '1,120p'"
r=terminal(cmd,timeout=120); print(r['output'])