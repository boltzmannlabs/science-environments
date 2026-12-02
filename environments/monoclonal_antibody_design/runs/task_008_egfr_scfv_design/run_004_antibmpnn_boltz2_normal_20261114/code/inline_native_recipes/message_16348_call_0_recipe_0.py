from anarci import run_anarci
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARARALTYYDYEFAYWGQGTLVTVSA'
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYHRARALTYYDYEFAYWGQGTLVTVSA'
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFIMTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARALTYYDYEFAYWGQGTLVTVSA'
vl='DILLTQSPVILSVSPGERVSFSCRASQSIGTNIHWYQQRTNGSPRLLIKYASESISGIPSRFSGSGSGTDFTLSINSVESEDIADYYCQQNNNWPTTFGAGTKLELK'
res = run_anarci([('VH', vh), ('VL', vl)], scheme='chothia', database='ALL')
print(type(res), len(res) if hasattr(res,'__len__') else '')
numbering, hit_info, chain_info = res[0], res[1], res[2]
print('len numbering', len(numbering), 'chain types', [h[0]['chain_type'] if h else None for h in hit_info])
import json
dump=[]
for ci, num_list in enumerate(numbering):
    entries=[]
    for pos in num_list:
        if pos: entries.append([list(pos[0]), pos[1]])
    dump.append(entries)
json.dump(dump, open('anarci_numbering.json','w'))
for ci, num_list in enumerate(numbering):
    s=''.join(p[1] for p in num_list if p)
    print('chain', ci, 'len', len(s))
