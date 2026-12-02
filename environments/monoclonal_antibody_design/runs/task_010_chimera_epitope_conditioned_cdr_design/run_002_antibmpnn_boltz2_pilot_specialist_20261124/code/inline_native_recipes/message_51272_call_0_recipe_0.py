# DiffAb designed PDB contains only variable-domain-ish residues (112 for 2q8b) because design_pdb
# runs ANARCI renumbering and keeps only the variable domain (or the structure only has Fab).
# Fix: align designed var-domain seq to native FULL seq; H3 idx are within first n_var so mapping works; relax threshold.
p='code/W1_S2_convert.py'
s=open(p).read()
s=s.replace('        if n_mapped < 0.8 * len(h_ca):\n            raise ValueError(f"alignment mapped only {n_mapped}/{len(h_ca)} residues")',
'''        var_mapped = sum(1 for i in range(n_var) if pred_seq_on_native[i] != '-')
        if var_mapped < 0.9 * n_var:
            raise ValueError(f"variable-domain alignment mapped only {var_mapped}/{n_var}")''')
open(p,'w').write(s)
print('threshold fixed to var-domain coverage')
