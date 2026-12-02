from sci_tools import terminal
out = terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/tnfrsf9/fetch_results.py", timeout=600)
print(out["output"][:3000])
