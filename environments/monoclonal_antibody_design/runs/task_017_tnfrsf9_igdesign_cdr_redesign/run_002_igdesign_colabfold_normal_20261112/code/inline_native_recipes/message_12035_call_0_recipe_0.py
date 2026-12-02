from sci_tools import terminal
out = terminal("""echo '=== lightning saving.py load_state_dict call ==='
grep -n 'load_state_dict' /home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/pytorch_lightning/core/saving.py /home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/pytorch_lightning/core/module.py | head
echo '=== HF cache ==='
ls ~/.cache/huggingface/hub/ 2>/dev/null | head
echo '=== ESM local dirs ==='
find /home/boltzmann10 -maxdepth 3 -iname '*esm2*' -o -maxdepth 3 -iname '*esm*' -type d 2>/dev/null | grep -v conda | grep -v node_modules | head""")
print(out["output"][:2500])
