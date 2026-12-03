from Bio.PDB import PDBParser
p = PDBParser(QUIET=True)
s = p.get_structure('x', '6u6u.pdb')[0]
for cid in ['H','L','R']:
    nums = [r.id[1] for r in s[cid].get_residues() if r.id[0]==' ']
    print(cid, 'n=',len(nums), 'min',min(nums),'max',max(nums), 'contiguous:', nums==list(range(min(nums),max(nums)+1)))
    # hetero residues in chain
    het = [r.id[0] for r in s[cid].get_residues() if r.id[0]!=' ']
    print('   het:', set(het) if het else 'none')
