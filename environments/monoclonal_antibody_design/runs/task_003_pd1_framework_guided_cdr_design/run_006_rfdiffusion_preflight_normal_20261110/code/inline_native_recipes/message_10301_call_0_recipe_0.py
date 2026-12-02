from sci_tools import terminal
r=terminal("sed -n '1,260p' /home/boltzmann10/.sci/cache/scratch/tfold_repo/requirements.txt; sed -n '1,220p' /home/boltzmann10/.sci/cache/scratch/tfold_repo/setup.py; /home/boltzmann10/anaconda3/bin/python - <<'PY'
import torch
print(torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else '')
PY",timeout=120); print(r['output'])