from sci_tools import terminal
out = terminal("/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import transformers, torch, pytorch_lightning; print(\"transformers\", transformers.__version__); print(\"torch\", torch.__version__); print(\"lightning\", pytorch_lightning.__version__)' 2>&1 | tail -5")
print(out["output"][:800])
