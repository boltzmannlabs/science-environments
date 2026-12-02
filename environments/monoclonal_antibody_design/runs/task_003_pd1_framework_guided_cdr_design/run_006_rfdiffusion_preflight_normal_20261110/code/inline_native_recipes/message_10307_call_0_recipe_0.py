from sci_tools import terminal
r=terminal("/home/boltzmann10/anaconda3/bin/python - <<'PY'
mods=['deepspeed','termcolor','ml_collections','tree','modelcif','torch_scatter']
for m in mods:
 try:
  x=__import__(m); print(m,'OK',getattr(x,'__version__',''))
 except Exception as e: print(m,'NO',type(e).__name__,str(e)[:120])
PY",timeout=120); print(r['output'])