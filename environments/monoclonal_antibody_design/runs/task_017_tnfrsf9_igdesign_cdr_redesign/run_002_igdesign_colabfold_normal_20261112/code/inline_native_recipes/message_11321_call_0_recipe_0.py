from sci_tools import terminal
# find which python env has igdesign installed (site-packages or egg-link)
out = terminal("""for e in /home/boltzmann10/anaconda3/envs/*/; do
  if [ -e "$e/lib/python3.*/site-packages/igdesign" ] || [ -e "$e/lib/python3.*/site-packages/igdesign.egg-link" ] || [ -e "$e/lib/python3.*/site-packages/__editable__.igdesign*" ]; then echo "FOUND: $e"; fi
done; echo '---'; /home/boltzmann10/anaconda3/bin/python -c 'import igdesign, sys; print(sys.executable, igdesign.__file__)' 2>&1 | tail -2""")
print(out["output"][:2000])
