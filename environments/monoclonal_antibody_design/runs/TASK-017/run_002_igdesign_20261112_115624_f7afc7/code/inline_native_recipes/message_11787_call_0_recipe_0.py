from sci_tools import terminal
PY = "/home/boltzmann10/anaconda3/envs/igdesign/bin/python"
out = terminal(f"""{PY} -c 'import torch, sys; print("python", sys.version.split()[0]); print("torch", torch.__version__, "cuda", torch.cuda.is_available())'
{PY} -c 'import pytorch_lightning as pl; print("lightning", pl.__version__)' 2>&1 | tail -1
{PY} -c 'import transformers; print("transformers", transformers.__version__)' 2>&1 | tail -1
{PY} -c 'import Bio; print("biopython", Bio.__version__)' 2>&1 | tail -1
{PY} -c 'import anarci; print("anarci OK")' 2>&1 | tail -1
{PY} -c 'import cytoolz, einops, hydra; print("cytoolz/einops/hydra OK")' 2>&1 | tail -1
{PY} -c 'import torchtyping; print("torchtyping OK")' 2>&1 | tail -1
cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
PYTHONPATH=src:. {PY} -c 'from igdesign.model_wrapper import LMDesignIFWrapper; print("igdesign import OK")' 2>&1 | tail -5""", timeout=180)
print(out["output"][:3000])
