import zipfile, json
from pathlib import Path
# map downloaded zips to candidates by submission order
zips = {
 'reference': 'pdbs_outputs-11.zip',
 'b_hcdr123_01': 'pdbs_outputs-12.zip',
 'b_hcdr123_02': 'pdbs_outputs-13.zip',
 'b_hcdr123_03': 'pdbs_outputs-14.zip',
 'b_hcdr123_04': 'pdbs_outputs-15.zip',
 'b_hcdr123_05': 'pdbs_outputs-16.zip',
 'b_hcdr3_01': 'pdbs_outputs-17.zip',
 'b_hcdr3_02': 'pdbs_outputs-18.zip',
 'b_hcdr3_03': 'pdbs_outputs-19.zip',
 'b_hcdr3_04': 'pdbs_outputs-20.zip',
 'b_hcdr3_05': 'pdbs_outputs-21.zip',
}
# NOTE: verify each zip's chain-B sequence matches expected VH before trusting the mapping!
OUT = Path('/home/boltzmann10/.sci/workspace/outputs')
seqs = json.loads((OUT / 'platform_seqs.json').read_text())
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
             'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
             'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# expected order of Boltz2 submissions (chronological): reference, b_hcdr123_01..05, b_hcdr3_01..05
order = ['reference'] + [f'b_hcdr123_{i:02d}' for i in range(1,6)] + [f'b_hcdr3_{i:02d}' for i in range(1,6)]
# downloaded files in order -11.. -21 plus -22, -23 (last two arrived later)
allz = sorted([p for p in OUT.glob('pdbs_outputs-*.zip')], key=lambda p: int(p.stem.split('-')[1]))
print('zip files:', [p.name for p in allz])
mapping = {}
zi = 0
for cand in order:
    if zi < len(allz):
        mapping[cand] = allz[zi].name
        zi += 1
print(json.dumps(mapping, indent=1))
