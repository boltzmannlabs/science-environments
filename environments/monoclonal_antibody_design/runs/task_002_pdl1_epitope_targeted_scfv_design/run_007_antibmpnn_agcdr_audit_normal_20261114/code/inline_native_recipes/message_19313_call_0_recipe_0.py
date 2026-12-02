from Bio.PDB import MMCIFParser, PDBIO
import json, os
p = MMCIFParser(QUIET=True)
s = p.get_structure('ref', 'inputs/ref_boltz2.cif')
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
mask = json.load(open('inputs/cdr_mask.json'))
scfv_chain = s[0]['B']
seqB = ''.join(three2one.get(r.resname.strip(),'X') for r in scfv_chain)
ref = mask['reference_scFv']
assert seqB == ref['scFv'], 'chain B != reference scFv'
# split: VH (1-123) as chain H, linker (124-138) dropped, VL (139-245) as chain L
residues = [r for r in scfv_chain]
VH = residues[:123]; VL = residues[138:]
assert ''.join(three2one.get(r.resname.strip(),'X') for r in VH) == ref['VH']
assert ''.join(three2one.get(r.resname.strip(),'X') for r in VL) == ref['VL']
# TREM2 chain A: construct 17-142 + His-tag; keep extracellular domain as antigen, renumber 1..126
ag = [r for r in s[0]['A']]
os.makedirs('inputs/prepared', exist_ok=True)
with open('inputs/prepared/trem2_antibody_HL.pdb','w') as f:
    f.write('REMARK   1 task_009 AntiBMPNN input: VH=H (1-123), VL=L (1-107) from ref_boltz2.cif chain B; linker dropped\n')
    for ch_id, res_list in [('H', VH), ('L', VL)]:
        for i, r in enumerate(res_list, 1):
            for atom in r:
                if atom.element != 'H':
                    x,y,z = atom.coord
                    f.write(f"ATOM  {atom.serial_number%100000:5d} {atom.name:>4s} {r.resname.strip():3s} {ch_id}{i%10000:4d}    {x:8.3f}{y:8.3f}{z:8.3f}{1.00:6.2f}{atom.bfactor:6.2f}          {atom.element:>2s}\n")
with open('inputs/prepared/trem2_antigen.pdb','w') as f:
    f.write('REMARK   1 task_009 antigen: TREM2 construct 17-142(+tag) from ref_boltz2.cif chain A, renumbered 1-126\n')
    for i, r in enumerate(ag, 1):
        for atom in r:
            if atom.element != 'H':
                x,y,z = atom.coord
                f.write(f"ATOM  {atom.serial_number%100000:5d} {atom.name:>4s} {r.resname.strip():3s} A{i%10000:4d}    {x:8.3f}{y:8.3f}{z:8.3f}{1.00:6.2f}{atom.bfactor:6.2f}          {atom.element:>2s}\n")
print('H residues', len(VH), 'L residues', len(VL), 'antigen residues', len(ag))
# placed complex for downstream structure work
with open('inputs/prepared/placed_complex.pdb','w') as f:
    for fn in ['inputs/prepared/trem2_antigen.pdb','inputs/prepared/trem2_antibody_HL.pdb']:
        f.write(open(fn).read())
print('prepared files written')
