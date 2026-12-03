from sci_tools import terminal
r=terminal("nvidia-smi --query-gpu=index,name,memory.total,memory.used,utilization.gpu --format=csv,noheader",timeout=120); print(r['output'])