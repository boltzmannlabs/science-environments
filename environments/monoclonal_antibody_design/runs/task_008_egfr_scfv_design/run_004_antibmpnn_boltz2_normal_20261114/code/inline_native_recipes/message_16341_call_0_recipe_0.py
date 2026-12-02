from anarci import run_anarci
vh='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTNYGVHWVRQSPGKGLEWLGVIWSGGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARALTYYDYEFAYWGQGTLVTVSA'
vl='DILLTQSPVILSVSPGERVSFSCRASQSIGTNIHWYQQRTNGSPRLLIKYASESISGIPSRIPSRFSGSGSGTDFTLSINSVESEDIADYYCQQNNNWPTTFGAGTKLELK'
numbering, hit_info, chain_info = run_anarci([('VH', vh)], scheme='chothia', database='ALL')
out=[]
for pos in numbering[0]:
    if pos: out.append(f'{pos[0][0]}{pos[0][1] or ""}{pos[1]}')
print('VH chothia:', ' '.join(out))
numbering, hit_info, chain_info = run_anarci([('VL', vl)], scheme='chothia', numbering =True)
