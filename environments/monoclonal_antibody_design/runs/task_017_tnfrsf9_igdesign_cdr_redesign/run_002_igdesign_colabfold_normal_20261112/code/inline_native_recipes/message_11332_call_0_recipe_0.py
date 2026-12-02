from sci_tools import terminal
out = terminal("""nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null
echo '---torch versions in envs---'
for e in abmpnn_gpu proteinmpnn rl_igfold gearbind_gpu stabddg; do
  py=/home/boltzmann10/anaconda3/envs/$e/bin/python
  [ -x "$py" ] && echo -n "$e: " && "$py" -c 'import torch; print(torch.__version__, "cuda:", torch.cuda.is_available())' 2>/dev/null || echo "$e: n/a"
done""")
print(out["output"])
