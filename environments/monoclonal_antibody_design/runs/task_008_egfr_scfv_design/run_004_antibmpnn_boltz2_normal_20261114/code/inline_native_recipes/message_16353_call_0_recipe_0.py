from anarci import run_anarci
import json
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARALTYYDYEFAYWGQGTLVTVSA'
vl='DILLTQSPVILSVSPGERVSFSCRASQSIGTNIHWYQQRTNGSPRLLIKYASESISGIPSRFSGSGSGTDFTLSIMGVESEDIADYYCQQNNNWPTTFGAGTKLELK'
res = run_anarci([('VH', vh), ('VL', vl)], scheme='chothia', database='ALL')
numbering, hit_info, chain_info = res[0], res[1], res[2]
print('n chains numbered:', len(numbering))
print('hit_info[0] sample:', str(hit_info[0])[:200])
dump=[]
for num_list in numbering:
    dump.append([[list(pos[0]), pos[1]] for pos in num_list if pos])
json.dump(dump, open('anarci_numbering.json','w'))
for ci, num_list in enumerate(numbering):
    s=''.join(p[1] for p in num_list if p)
    print('chain', ci, 'numbered len', len(s))
