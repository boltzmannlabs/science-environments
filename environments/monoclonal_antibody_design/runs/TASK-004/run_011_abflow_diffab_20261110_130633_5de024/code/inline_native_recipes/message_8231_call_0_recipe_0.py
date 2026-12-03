
import json
# CDR_Generator
d = json.load(open('/home/boltzmann10/.sci/cache/scratch/lcat_task/cdr_generator_aar.json'))
print("cdr_generator_aar.json type:", type(d))
if isinstance(d, dict):
    print("keys:", list(d.keys()))
    cands = d.get('candidates', d)
else:
    cands = d
# normalize
if isinstance(cands, dict):
    items = list(cands.values()) if all(isinstance(v,dict) for v in cands.values()) else [cands]
else:
    items = cands
# find sequences
def get_seq(x): return x.get('cdrh3') or x.get('seq') or x.get('cdr') or x.get('sequence')
def get_aar(x): return x.get('aar')
seqs = [(get_seq(x), get_aar(x), x.get('id')) for x in items if get_seq(x)]
seqs.sort(key=lambda t: -(t[1] or 0))
print(f"CDR_Generator n={len(seqs)}")
for s in seqs[:6]: print("  ", s)
aars=[s[1] for s in seqs if s[1] is not None]
print(f"  AAR mean {sum(aars)/len(aars):.4f} best {max(aars):.4f}")

# AntiBMPNN top
d2 = json.load(open('/home/boltzmann10/.sci/cache/scratch/lcat_task/antibmpnn_aar.json'))
d2s = [(x['cdrh3'], x['aar'], x['id'], x['pdb']) for x in d2]
d2s.sort(key=lambda t: -t[1])
print(f"\nAntiBMPNN n={len(d2s)}")
for s in d2s[:5]: print("  ", s)
