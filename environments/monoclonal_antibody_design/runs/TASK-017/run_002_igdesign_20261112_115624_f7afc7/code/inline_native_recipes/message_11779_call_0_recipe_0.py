from sci_tools import terminal
out = terminal("""source /home/boltzmann10/anaconda3/etc/profile.d/conda.sh && conda activate igdesign
echo '=== python/torch ==='; python -c 'import torch, sys; print("python", sys.version.split()[0]); print("torch", torch.__version__, "cuda", torch.cuda.is_available())'
echo '=== key deps ==='; python -c 'import pytorch_lightning as pl; print("lightning", pl.__version__)' 2>&1 | tail -1
python -c 'import anarci; print("anarci OK")' 2>&1 | tail -1
python -c 'import transformers; print("transformers", transformers.__version__)' 2>&1 | tail -1
python -c 'import Bio; print("biopython", Bio.__version__)' 2>&1 | tail -1
echo '=== igdesign import ==='; cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
PYTHONPATH=src:. python -c 'from igdesign.model_wrapper import LMDesignIFWrapper; print("igdesign import OK")' 2>&1 | tail -5""", timeout=120)
print(out["output"][:3000])
