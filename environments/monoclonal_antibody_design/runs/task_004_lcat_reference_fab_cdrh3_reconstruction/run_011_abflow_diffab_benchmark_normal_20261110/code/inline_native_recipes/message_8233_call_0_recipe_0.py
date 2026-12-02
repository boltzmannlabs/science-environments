
import json
d2 = json.load(open('/home/boltzmann10/.sci/cache/scratch/lcat_task/antibmpnn_aar.json'))
# best seq per top backbone
for target in ['generated_sample_16.pdb','generated_sample_22.pdb','generated_sample_15.pdb','generated_sample_19.pdb','generated_sample_9.pdb']:
    sub = [x for x in d2 if x['pdb']==target]
    if sub:
        best = max(sub, key=lambda x:x['aar'])
        print(f"{target}: best AntiBMPNN seq={best['cdrh3']} AAR={best['aar']:.4f} (n={len(sub)})")
    else:
        print(f"{target}: no AntiBMPNN seqs")
# best overall
best = max(d2, key=lambda x:x['aar'])
print(f"\nBest overall AntiBMPNN: {best['cdrh3']} AAR={best['aar']:.4f} pdb={best['pdb']}")
