from anarci import run_anarci
import json
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARALTYYDYEFAYWGQGTLVTVSA'
vl='DILLTQSPVILSVSPGERVSFSCRASQSIGTNIHWYQQRTNGSPRLLIKYASESISGIPSRFSGSGSGTDFTLSINSVESEDIADYYCQQNNNWPTTFGAGTKLELK'
res = run_anarci([('VH', vh), ('VL', vl)], scheme='chothia', database='ALL')
print('outer type', type(res), len(res))
for i, part in enumerate(res):
    print(i, type(part), len(part) if hasattr(part,'__len__') else '')
    if isinstance(part, list) and part:
        print('   inner0 type', type(part[0]), 'len', len(part[0]) if hasattr(part[0],'__len__') else '')
# res[0][0] entry shape
e = res[0][0][0] if res[0] and res[0][0] else None
print('entry sample:', e)
