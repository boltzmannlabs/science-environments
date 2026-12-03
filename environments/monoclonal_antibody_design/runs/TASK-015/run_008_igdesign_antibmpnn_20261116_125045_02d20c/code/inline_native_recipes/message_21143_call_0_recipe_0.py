import pandas as pd
d = pd.read_csv('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/raw/antibmpnn_results.csv')
# cropped variable domains (AntiBMPNN output scope, documented)
nat_vh = 'QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS'
nat_vl = 'QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK'
print('VH len', len(nat_vh), 'VL len', len(nat_vl))
print('all H len 119:', all(len(h)==119 for h in d.heavy_chain), '| all L len 108:', all(len(l)==108 for l in d.light_chain))
print('VL == native VL (all 40):', all(l==nat_vl for l in d.light_chain))
print('HCDR1/2 + framework preserved (all 40):', all(h[:96]==nat_vh[:96] and h[108:]==nat_vh[108:] for h in d.heavy_chain))
h3s = [h[96:108] for h in d.heavy_chain]
print('unique HCDR3:', len(set(h3s)), '| native TVVFYGEPYFPY recovered:', 'TVVFYGEPYFPY' in set(h3s))
print('1-shot AAR:', sum(a==b for a,b in zip(h3s[0],nat_vh[96:108]))/12, h3s[0])
best = max(h3s, key=lambda s: sum(a==b for a,b in zip(s,nat_vh[96:108])))
print('best-of-40 AAR:', sum(a==b for a,b in zip(best,nat_vh[96:108]))/12, best)
print('mean AAR:', sum(sum(a==b for a,b in zip(s,nat_vh[96:108]))/12 for s in h3s)/40)
