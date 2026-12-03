import json, glob
try:
    cs = json.load(open('/home/boltzmann10/.sci/cache/scratch/boltz2_confidence/confidence_summary.json'))
    for k in sorted(cs):
        print(f"{k:22s} plddt={cs[k].get('plddt'):.3f} ptm={cs[k].get('ptm'):.3f} iptm={cs[k].get('iptm'):.3f}")
except FileNotFoundError:
    print("no summary; files:", glob.glob('/home/boltzmann10/.sci/cache/scratch/boltz2_confidence/*'))
