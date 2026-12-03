three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
import json
nat = json.loads(open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.json').read())
def seq(f, ch):
    s = ''
    for line in open(f):
        if line.startswith('ATOM') and line[21]==ch and line[12:16].strip()=='CA':
            s += three2one.get(line[17:20].strip(),'X')
    return s
dH, dL = seq('gen_diffab_n32/5bv7_diffab_000.pdb','C'), seq('gen_diffab_n32/5bv7_diffab_000.pdb','B')
nH, nL = nat['heavy_chain_seq'], nat['light_chain_seq']
print('native H len', len(nH), 'L len', len(nL))
print('diffab H len', len(dH), 'L len', len(dL))
# try alignment-free: is native H a subsequence with H3 replaced?
# align by anchors
print('first 20:', dH[:20])
print('native   :', nH[:20])
print('dH[0:95]==nH[0:95]:', dH[:95]==nH[:95])
print('dH[114:]==nH[114:]:', dH[114:] if len(dH)>114 else '-')
print('tail dH:', dH[-15:], '| tail nH:', nH[-15:])
print('dL==nL:', dL==nL, '| dL tail:', dL[-10:], '| nL tail:', nL[-10:])
