# My header had a THIRD field (|antigen) which it treats as msa_id -> looks for MSA file 'antigen'. Remove third field.
p='code/W2_S2_boltz2_prediction.sh'
s=open(p).read()
s=s.replace("f.write(f'>AG|protein|antigen\\n{ag}\\n>H|protein|heavy_designed\\n{h_des}\\n>L|protein|light\\n{l}\\n')",
            "f.write(f'>AG|protein\\n{ag}\\n>H|protein\\n{h_des}\\n>L|protein\\n{l}\\n')")
open(p,'w').write(s)
print('headers v4 (2-field)')
