from Bio.PDB import MMCIFParser, PDBIO, Select
p = MMCIFParser(QUIET=True)
s = p.get_structure('ref', 'inputs/ref_boltz2.cif')
chain_ids = [c.id for c in s[0]]
print('chains:', chain_ids, 'lengths:', {c.id: len(c) for c in s[0]})
# sequence check
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
for c in s[0]:
    seq = ''.join(three2one.get(r.resname.strip(),'X') for r in c)
    print(c.id, len(seq), seq[:40])
