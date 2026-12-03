three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
import json
nat = json.loads(open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.json').read())
for f in ['gen_diffab_n32/5bv7_diffab_000.pdb']:
    seqs = {}
    for line in open(f):
        if line.startswith('ATOM') and line[12:16].strip()=='CA':
            seqs.setdefault(line[21], []).append((line[22:27].strip(), three2one.get(line[17:20].strip(),'X')))
    for ch, ress in seqs.items():
        s = ''.join(a for _,a in ress)
        print(f, 'chain', ch, 'len', len(s), 'match_native_H' if s==nat['heavy_chain_seq'] else ('match_native_L' if s==nat['light_chain_seq'] else ('antigen' if len(s)==377 else 'other')))
        # H3 region check for heavy
        if len(s)==126:
            print('  H3[95:114]:', s[95:114], '| native:', nat['heavy_chain_seq'][95:114])
