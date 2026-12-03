mins = {}
for fn, want in [('pd1_antigen.pdb', 'P'), ('fv_scaffold.pdb', 'H'), ('fv_scaffold.pdb', 'L')]:
    rs = set()
    for line in open(fn):
        if line.startswith('ATOM') and line[12:16].strip() == 'CA' and line[21] == want:
            rs.add(int(line[22:26]))
    print(fn, want, min(rs), '-', max(rs), 'count', len(rs))
