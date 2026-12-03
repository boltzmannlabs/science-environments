import pandas as pd
d = pd.read_csv('$RES/raw/antibmpnn_results.csv')
nat_vh = 'QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS'
nat_vl = 'QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK'
print('n:', len(d))
print('all VH len 119:', all(len(h)==119 for h in d.heavy_chain), '| all VL==native:', all(l==nat_vl for l in d.light_chain))
# masks: H1 25-32 (0b), H2 50-57, H3 96-107
ok = all(h[:25]==nat_vh[:25] and h[33:50]==nat_vh[33:50] and h[58:96]==nat_vh[58:96] and h[108:]==nat_vh[108:] for h in d.heavy_chain)
print('framework preserved (all 40):', ok)
h1s=[h[25:33] for h in d.heavy_chain]; h2s=[h[50:58] for h in d.heavy_chain]; h3s=[h[96:108] for h in d.heavy_chain]
print('unique H1:', len(set(h1s)), 'H2:', len(set(h2s)), 'H3:', len(set(h3s)))
print('full-set unique:', len(set(zip(h1s,h2s,h3s))))
def aar(s,n): return sum(a==b for a,b in zip(s,n))/len(n)
print('1-shot AAR: H1 %.4f H2 %.4f H3 %.4f' % (aar(h1s[0],nat_vh[25:33]), aar(h2s[0],nat_vh[50:58]), aar(h3s[0],nat_vh[96:108])))
b1=max(h1s,key=lambda s:aar(s,nat_vh[25:33])); b2=max(h2s,key=lambda s:aar(s,nat_vh[50:58])); b3=max(h3s,key=lambda s:aar(s,nat_vh[96:108]))
print('best-of-40 AAR: H1 %.4f H2 %.4f H3 %.4f' % (aar(b1,nat_vh[25:33]), aar(b2,nat_vh[50:58]), aar(b3,nat_vh[96:108])))
import statistics
print('mean AAR: H1 %.4f H2 %.4f H3 %.4f' % (statistics.mean(aar(s,nat_vh[25:33]) for s in h1s), statistics.mean(aar(s,nat_vh[50:58]) for s in h2s), statistics.mean(aar(s,nat_vh[96:108]) for s in h3s)))
print('native full recovery anywhere:', nat_vh[25:33] in set(h1s), nat_vh[50:58] in set(h2s), nat_vh[96:108] in set(h3s))
