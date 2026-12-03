# boltz fasta parser: entity type inferred from header suffix after '|' — must be 'protein' etc.
# Fix: use '>antigen_protein|...' style? Check parse rules: header format >name|entity_type or >description.
p='code/W2_S2_boltz2_prediction.sh'
s=open(p).read()
s=s.replace("f.write(f'>antigen|{CID}\\n{ag}\\n>heavy|{CID}\\n{h_des}\\n>light|{CID}\\n{l}\\n')",
            "f.write(f'>{CID}_antigen|protein\\n{ag}\\n>{CID}_heavy|protein\\n{h_des}\\n>{CID}_light|protein\\n{l}\\n')")
open(p,'w').write(s)
print('fasta headers fixed')
