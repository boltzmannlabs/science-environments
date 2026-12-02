# Fix: rewrite graft with correct column layout (resseq cols 23-26, icode col 27)
import glob, json, hashlib
from pathlib import Path
DIFFAB = Path('/home/boltzmann10/lcat_task004/run_5bv7_diffab')
KEYS = ['2','3','4','5','6','7','8','9','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','35','36','37','38','39','40','41','42','43','44','45','46','47','48','49','50','51','52','53','54','55','56','57','58','59','62','63','64','65','66','67','68','69','70','71','72','74','75','76','77','78','79','80','81','82','83','84','85','86','87','88','89','90','91','92','93','94','95','96','97','98','99','100','101','102','103','104','105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117','118','119','120','121','122','123','124','125','126','127','128','129']
H3_KEYS = KEYS[95:114]
h3_keyset = set(H3_KEYS)
native_lines = open(DIFFAB/'native_5bv7_complex.pdb').read().splitlines()

def split_key(k):
    num = ''.join(c for c in k if c.isdigit())
    icode = ''.join(c for c in k if c.isalpha()) or ' '
    return num, icode

def sha256(p):
    h = hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda: f.read(1<<20), b''): h.update(c)
    return h.hexdigest()

three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

rows = []
srcs = sorted(glob.glob(str(DIFFAB/'gen_diffab_n32/5bv7_diffab_*.pdb')))
out_root = DIFFAB/'gen_diffab_grafted'
for i, src in enumerate(srcs):
    d_map, d_order = {}, []
    for line in open(src):
        if line.startswith('ATOM') and line[21]=='C':
            k = line[22:27].strip()
            if k not in d_map:
                d_map[k] = []; d_order.append(k)
            d_map[k].append(line)
    h3_src = d_order[95:114]
    assert len(h3_src)==19
    block = []
    for newkey, srckey in zip(H3_KEYS, h3_src):
        num, icode = split_key(newkey)
        for line in d_map[srckey]:
            block.append(line[:22] + f'{int(num):4d}' + icode + line[27:])
    out_lines, emitted = [], False
    for line in native_lines:
        if line.startswith('ATOM') and line[21]=='C' and line[22:27].strip() in h3_keyset:
            if not emitted:
                out_lines.extend(block); emitted = True
            continue
        out_lines.append(line)
    p = out_root/f'5bv7_diffab_g{i:03d}.pdb'
    p.write_text('\n'.join(out_lines)+'\n')
    seq = ''
    for k in h3_src:
        for line in d_map[k]:
            if line[12:16].strip()=='CA':
                seq += three2one.get(line[17:20].strip(),'X')
    rows.append({'candidate_id': f'5bv7_diffab_g{i:03d}', 'h3_sequence': seq,
                 'pdb': str(p), 'pdb_sha256': sha256(p)})
json.dump(rows, open(DIFFAB/'diffab_grafted_manifest.json','w'), indent=2)
print('regrafted', len(rows), '| sample H3:', rows[0]['h3_sequence'])
# parse check with Bio.PDB
import sys
sys.path.insert(0, '/home/boltzmann10/lcat_task004/AbFlow')
from Bio.PDB import PDBParser
s = PDBParser(QUIET=True).get_structure('x', str(out_root/'5bv7_diffab_g000.pdb'))
ch = [c.id for c in s[0]]
print('Bio.PDB parse OK, chains:', ch, '| C len:', len(list(s[0]['C'])))
