# Format: >CHAIN_ID|entity_type|description. chain_id must be unique per chain.
p='code/W2_S2_boltz2_prediction.sh'
s=open(p).read()
s=s.replace("f.write(f'>{CID}_antigen|protein\\n{ag}\\n>{CID}_heavy|protein\\n{h_des}\\n>{CID}_light|protein\\n{l}\\n')",
            "f.write(f'>AG{N}|protein|antigen\\n{ag}\\n>H|protein|heavy_designed\\n{h_des}\\n>L|protein|light\\n{l}\\n')")
# need N suffix? chain ids AG/H/L unique within file; no CID needed
s=s.replace("f.write(f'>AG{N}|protein|antigen\\n{ag}\\n>H|protein|heavy_designed\\n{h_des}\\n>L|protein|light\\n{l}\\n')",
            "f.write(f'>AG|protein|antigen\\n{ag}\\n>H|protein|heavy_designed\\n{h_des}\\n>L|protein|light\\n{l}\\n')")
open(p,'w').write(s)
print('headers v3')
