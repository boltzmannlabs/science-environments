import pandas as pd
d = pd.read_csv('$RES/raw/antibmpnn_results.csv')
NAT_H = 'QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVV FYGEPYFPYWGQGTLVTVSS'.replace(' ','')
nat_h = 'QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS'
nat_l = d.iloc[0].light_chain
print('VL identical across all 40:', (d.light_chain==nat_l).all(), '| VL==6u6u L(214):', len(nat_l)==214)
ok_fw = all(h[:96]==nat_h[:96] and h[108:]==nat_h[108:] for h in d.heavy_chain)
ok_len = all(len(h)==221 for h in d.heavy_chain)
print('framework+CH1 preserved (all 40):', ok_fw, '| length 221:', ok_len)
h3s = [h[96:108] for h in d.heavy_chain]
import collections
print('unique HCDR3:', len(set(h3s)), 'native recovered:', 'TVVFYGEPYFPY' in set(h3s))
best = max(h3s, key=lambda s: sum(a==b for a,b in zip(s,'TVVFYGEPYFPY')))
print('best recovery HCDR3:', best, sum(a==b for a,b in zip(best,'TVVFYGEPYFPY'))/12)
print('1-shot (row0) HCDR3:', h3s[0], 'AAR:', sum(a==b for a,b in zip(h3s[0],'TVVFYGEPYFPY'))/12)
