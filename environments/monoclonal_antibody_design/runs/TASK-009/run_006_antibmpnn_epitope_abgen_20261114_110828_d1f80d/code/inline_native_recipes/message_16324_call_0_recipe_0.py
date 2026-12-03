import re
for f in ['ref_esmfold.cif','ref_boltz2.cif']:
    print("="*20, f)
    txt = open(f, errors='replace').read()
    # list all atom_site columns
    for m in re.finditer(r'_atom_site\.[A-Za-z_0-9]+', txt):
        pass
    cols = sorted(set(re.findall(r'_atom_site\.[A-Za-z_0-9]+', txt)))
    print(cols)
    # any confidence-related categories
    for cat in ['ma_qa_metric','pdbx_plddt','confidence','B_factor','plddt','ptm','pae']:
        if cat in txt:
            print("mentions:", cat)
