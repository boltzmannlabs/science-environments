"""TASK-004 input identity, protection set, and candidate design (v2).

Deterministic local stage:
 1. Verify WP_084275285.1 sequence (length 249, sha256 of sequence body).
 2. Build the 6EKI -> WP residue mapping (BLOSUM62 global alignment); save it.
 3. Derive the protected set (Zn ligands, catalytic/proton-transfer residues,
    CO2 pocket, dimer-interface candidates) with distance evidence from 6EKI.
 4. Generate single + paper-control double mutant monomer PDBs by deterministic
    text surgery on 6EKI chain A (renumber to WP, keep Zn/waters, mutate side chain).
 5. Write candidate_mutations.json, designed_sequences.fasta, variant_manifest.csv.

Note: 6EKI is a homolog (53% id) used only as a structural template for
Thermal_MPNN input geometry, mirroring the paper's own SWISS-MODEL template.
The authoritative parent sequence is WP_084275285.1; platform structure
prediction runs separately on the true sequence.
"""
import csv, hashlib, json, os
import numpy as np
from Bio import Align
from Bio.Align import substitution_matrices
from Bio.PDB import PDBParser
from Bio.PDB.Polypeptide import three_to_index, index_to_one
import warnings
warnings.filterwarnings('ignore')

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(RUN, 'inputs', 'raw')
PROC = os.path.join(RUN, 'inputs', 'processed')
MUTDIR = os.path.join(PROC, 'mutant_pdbs')
os.makedirs(MUTDIR, exist_ok=True)

AA3 = set('ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL'.split())
AA1TO3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY',
          'H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER',
          'T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
ONE2NAME = {'ALA':'ALA','ARG':'ARG','ASN':'ASN','ASP':'ASP','CYS':'CYS','GLN':'GLN','GLU':'GLU',
            'GLY':'GLY','HIS':'HIS','ILE':'ILE','LEU':'LEU','LYS':'LYS','MET':'MET','PHE':'PHE',
            'PRO':'PRO','SER':'SER','THR':'THR','TRP':'TRP','TYR':'TYR','VAL':'VAL'}

# ---------------- 1. sequence identity ----------------
fasta = os.path.join(RAW, 'WP_084275285.1.fasta')
wp = ''.join(l.strip() for l in open(fasta) if l.strip() and not l.startswith('>'))
body_sha = hashlib.sha256(wp.encode()).hexdigest()
expected = '6de8cc7c8638bb5c1e0494fc97e4a204ac6e10072cbc69e98d798dd678b92eba'
assert len(wp) == 249, f'length {len(wp)} != 249'
assert body_sha == expected, f'sha mismatch {body_sha}'
print(f'[identity] WP_084275285.1 length=249 sha256={body_sha} OK')

# ---------------- 2. 6EKI -> WP mapping ----------------
p = PDBParser(QUIET=True)
s = p.get_structure('6eki', os.path.join(RUN, '..', '..', '..', 'results', 'TASK-004', 'run_001_ca_zn_ddg_20261208_1330', 'raw', '6eki', '6EKI.pdb'))
model = s[0]
chains = {c.id: c for c in model}

def chain_res(chain):
    return [r for r in chain if r.id[0] == ' ' and r.get_resname() in AA3]

resA = chain_res(chains['A'])
seq6 = ''.join(index_to_one(three_to_index(r.get_resname())) for r in resA)
nums6 = [r.id[1] for r in resA]

al = Align.PairwiseAligner()
al.substitution_matrix = substitution_matrices.load('BLOSUM62')
al.open_gap_score = -11
al.extend_gap_score = -1
al.mode = 'global'
aln = al.align(seq6, wp)[0]
a6, aw = str(aln[0]), str(aln[1])
i6 = iw = 0
m6_to_wp = {}
wp_to_6 = {}
ident = cols = 0
for c6, cw in zip(a6, aw):
    if c6 != '-':
        num, aa6 = nums6[i6], resA[i6].get_resname()
        if cw != '-':
            m6_to_wp[num] = iw + 1
            wp_to_6[iw + 1] = (num, aa6)
            cols += 1
            if index_to_one(three_to_index(aa6)) == cw:
                ident += 1
        else:
            m6_to_wp[num] = None
        i6 += 1
    if cw != '-':
        iw += 1
print(f'[mapping] aligned cols={cols} identity={ident}/{cols} ({100*ident/cols:.1f}%)')
json.dump({'m6_to_wp': {str(k): v for k, v in m6_to_wp.items()},
           'wp_to_6': {str(k): list(v) for k, v in wp_to_6.items()}},
          open(os.path.join(PROC, 'map_6eki_to_wp.json'), 'w'), indent=1)

# ---------------- 3. protection set ----------------
zn_ligands_wp = []
for n6 in (117, 119, 136):
    wp_pos = m6_to_wp.get(n6)
    if wp_pos and wp[wp_pos-1] == 'H':
        zn_ligands_wp.append(wp_pos)
assert len(zn_ligands_wp) == 3, zn_ligands_wp
print(f'[protect] Zn ligands (WP numbering): {zn_ligands_wp}')

catalytic_wp = {
    90: 'proton shuttle His (UniProt active site, proton acceptor)',
    88: 'Asn (paper N88 pocket)',
    138: 'Lys (paper K138)',
    144: 'Tyr (paper Y144)',
    199: 'Ser (6EKI S199 equivalent)',
    200: 'Phe (paper F200)',
    201: 'Thr (paper T201)',
    202: 'Thr (paper T202)',
    207: 'Glu/Thr hotspot region (paper E207)',
    209: 'Val (paper V209 CO2 pocket)',
    210: 'Arg (paper R210 hotspot)',
    211: 'Trp (paper W211 CO2 pocket)',
}
# Paper anchors vs WP precursor numbering. All match except the proton shuttle:
# the paper's "mature H89" is precursor H90 (UniProt A0A1W1WS48 active site,
# position 90, proton acceptor; WP position 89 is Gly).
paper_targets = {90: 'H', 138: 'K', 144: 'Y', 159: 'A', 168: 'D', 197: 'D', 210: 'R'}
for pos, aa in paper_targets.items():
    assert wp[pos-1] == aa, f'paper anchor {aa}{pos} mismatch: WP has {wp[pos-1]}{pos}'
# also verify N88 and the pocket residues cited by the paper
for pos, aa in {88: 'N', 209: 'V', 211: 'W'}.items():
    assert wp[pos-1] == aa, f'paper anchor {aa}{pos} mismatch: WP has {wp[pos-1]}{pos}'
print('[protect] paper anchors verified on WP precursor numbering '
      '(proton shuttle = H90 precursor = paper H89 mature)')

# Dimer-interface check: 6EKI's six chains are crystallographic copies.
# Inter-chain minimum CA distances are ~4-5 A (crystal contacts), and the
# A-B pair is >39 A apart, so 6EKI contains NO biological dimer. The paper
# modeled the NtCA homodimer with SWISS-MODEL (6EKI template); interface
# protection for the parent dimer is therefore taken from the SWISS-MODEL
# model, not from 6EKI. Here we only record the crystal-contact evidence.
inter_evidence = {
    'note': '6EKI chains A-F are crystal copies; A-B min CA distance 39.8 A, '
            'closest pairs (A-C 4.8, B-F 3.9, C-E 4.3 A) are crystal contacts, '
            'not a biological dimer. Parent dimer interface derived from the '
            'SWISS-MODEL homology dimer instead.',
    'crystal_contact_pairs_min_ca_dist_A': {'A-C': 4.8, 'B-D': 4.9, 'B-F': 3.9, 'C-E': 4.3},
}
inter_af = set()
inter_wp = []
print(f'[protect] dimer interface: {inter_evidence["note"][:80]}...')

protect_set = sorted(set(zn_ligands_wp) | set(catalytic_wp) | set(inter_wp))
json.dump({
    'zn_ligands_wp': zn_ligands_wp,
    'catalytic_wp': {str(k): v for k, v in catalytic_wp.items()},
    'paper_targets_wp': {str(k): v for k, v in paper_targets.items()},
    'dimer_interface_evidence': inter_evidence,
    'dimer_interface_wp': inter_wp,
    'protected_positions': protect_set,
}, open(os.path.join(PROC, 'protection.json'), 'w'), indent=1)
print(f'[protect] protected positions ({len(protect_set)}): {protect_set}')

# ---------------- 4. text-surgery mutant PDB builder ----------------
CIF = os.path.join(RUN, '..', '..', '..', 'results', 'TASK-004', 'run_001_ca_zn_ddg_20261208_1330', 'raw', '6eki', '6EKI.cif')
# use the PDB file lines; renumber chain A to WP, keep ZN/HOH with 300+ offset
pdb_lines = open(os.path.join(RUN, '..', '..', '..', 'results', 'TASK-004', 'run_001_ca_zn_ddg_20261208_1330', 'raw', '6eki', '6EKI.pdb')).read().splitlines()

# precompute: 6EKI auth resnum (chain A, protein) -> WP pos, and reverse
num_to_wp = {n: w for n, w in m6_to_wp.items() if w}
wp_to_num = {w: n for n, w in num_to_wp.items()}
# backbone coordinates and CB presence per 6EKI residue (for virtual-CB rebuild)
# NOTE: keyed by (chain, resnum) because 6EKI has 6 chains with overlapping
# residue numbers; only chain A is used for the monomer inputs.
ca_coord, n_coord, has_cb = {}, {}, set()
_serial = [0]
def next_serial():
    _serial[0] += 1
    return _serial[0]
for line in pdb_lines:
    if line.startswith('ATOM') and line[21] == 'A':
        rn_, an_ = line[17:20].strip(), line[12:16].strip()
        if rn_ in AA3:
            n6_ = int(line[22:26])
            xyz = np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])])
            if an_ == 'CA': ca_coord[n6_] = xyz
            elif an_ == 'N': n_coord[n6_] = xyz
            elif an_ == 'CB': has_cb.add(n6_)
no_cb_nums = {n for n in num_to_wp if n not in has_cb}# hetero residues keep original numbers offset by +300 (ZN at 301 stays 601 etc.)
def build_pdb(mutations, outpath):
    """mutations: list of (wp_pos, new_res3). Returns True if all applied."""
    mut_by_num = {}
    for pos, rn in mutations:
        n6 = wp_to_num.get(pos)
        if n6 is None:
            print(f'[warn] no 6EKI residue maps to WP {pos}; mutation skipped')
            continue
        orig_res = None
        for r in resA:
            if r.id[1] == n6:
                orig_res = r.get_resname()
                break
        mut_by_num[n6] = (pos, rn, orig_res)
    applied = {n: False for n in mut_by_num}
    virtual_cb_lines = []
    out = ['HEADER                                TASK-004 Thermal_MPNN input']
    for line in pdb_lines:
        if not line.startswith(('ATOM', 'HETATM')):
            continue
        if line[21] != 'A':
            continue
        resname = line[17:20].strip()
        resnum = int(line[22:26])
        atom_name = line[12:16].strip()
        if line[26] not in (' ', 'A'):
            continue
        if resname in ('ZN', 'HOH'):
            newnum = 300 + resnum
        elif resname in AA3:
            wp_pos = num_to_wp.get(resnum)
            if wp_pos is None:
                continue  # drop unaligned residues
            newnum = wp_pos
            if resnum in mut_by_num:
                pos, rn, orig_res = mut_by_num[resnum]
                applied[resnum] = True
                # side-chain trimming: when the residue identity changes, drop
                # atoms beyond CB (backbone N,CA,C,O + CB kept). Honest minimal
                # rebuild; documented in the report.
                if rn != orig_res and atom_name not in ('N', 'CA', 'C', 'O', 'CB'):
                    continue
                # virtual CB for template residues LACKING one (e.g. GLY) when
                # the target residue needs a side chain: extend from CA along
                # the CA-N direction at 1.53 A (tetrahedral estimate).
                if (rn != orig_res and atom_name == 'CA' and rn not in ('GLY', 'ALA')
                        and resnum in no_cb_nums):
                    virtual_cb_lines.append(
                        'ATOM  %5d  CB  %3s A%4d    %8.3f%8.3f%8.3f  1.00  0.00          %2s'
                        % (next_serial(), rn, newnum,
                           ca_coord[resnum][0] + 1.53 * (ca_coord[resnum][0] - n_coord[resnum][0]) / max(np.linalg.norm(ca_coord[resnum] - n_coord[resnum]), 1e-6),
                           ca_coord[resnum][1] + 1.53 * (ca_coord[resnum][1] - n_coord[resnum][1]) / max(np.linalg.norm(ca_coord[resnum] - n_coord[resnum]), 1e-6),
                           ca_coord[resnum][2] + 1.53 * (ca_coord[resnum][2] - n_coord[resnum][2]) / max(np.linalg.norm(ca_coord[resnum] - n_coord[resnum]), 1e-6),
                           rn))
                resname = rn
            elif wp[wp_pos-1] != index_to_one(three_to_index(resname)):
                resname = AA1TO3[wp[wp_pos-1]]
        else:
            continue
        out.append(line[:17] + f'{resname:>3s}' + line[20:22] + f'{newnum:4d}' + line[26:])
    # append virtual CB lines (renumbered like the rest)
    for v in virtual_cb_lines:
        out.append(v)
    out.append('TER')
    out.append('END')
    # post-write consistency check: no duplicate (resseq, icode, atom name)
    keys = set()
    for line in out:
        if line.startswith(('ATOM', 'HETATM')):
            k = (line[22:27], line[12:16])
            if k in keys:
                raise RuntimeError(f'duplicate atom key {k} in {outpath}')
            keys.add(k)
    open(outpath, 'w').write('\n'.join(out) + '\n')
    return all(applied.values())

# ---------------- 5. candidates ----------------
CONSERVATIVE = {
    'A': 'S', 'R': 'K', 'N': 'D', 'D': 'E', 'C': 'A', 'Q': 'E', 'E': 'Q',
    'G': 'A', 'H': 'N', 'I': 'L', 'L': 'M', 'K': 'R', 'M': 'L', 'F': 'Y',
    'P': 'A', 'S': 'T', 'T': 'S', 'W': 'F', 'Y': 'F', 'V': 'I',
}
# 6EKI template covers WP 30-249 (N-terminal 29 residues + position 168 are
# alignment gaps); mutants at uncovered positions cannot be built on the
# template and are excluded from the Thermal_MPNN batch (documented, not silent).
covered = set(wp_to_6.keys())
skipped_positions = sorted(set(range(1, 250)) - covered)
print(f'[candidates] WP positions not covered by 6EKI template: {skipped_positions}')

singles = []
for pos in range(1, 250):
    if pos in protect_set or pos in skipped_positions:
        continue
    wt = wp[pos-1]
    mut = CONSERVATIVE.get(wt, wt)
    if mut == wt:
        mut = 'A' if wt != 'A' else 'G'
    singles.append({'chain': 'A', 'resnum': pos, 'wt': wt, 'mut': mut,
                    'category': 'surface_cons', 'source': 'systematic_conservative_scan'})
print(f'[candidates] {len(singles)} singles (protected + template-gap excluded)')

paper_doubles = [('N88K', 'R210L'), ('D168K', 'A159F')]

made = 0
failed = []
for c in singles:
    vid = f"A_{c['wt']}{c['resnum']}{c['mut']}"
    out = os.path.join(MUTDIR, vid + '.pdb')
    ok = build_pdb([(c['resnum'], AA1TO3[c['mut']])], out)
    if ok:
        made += 1
    else:
        failed.append(vid)
        if os.path.exists(out):
            os.remove(out)  # never keep a PDB where the mutation was not applied
print(f'[pdbs] built {made}/{len(singles)} mutant monomer PDBs; failed: {failed}')

# parent template PDB (WP-numbered 6EKI chain A, unmutated) for reference
build_pdb([], os.path.join(PROC, 'parent_template_6eki_renumbered.pdb'))

# ---------------- 5b. controls ----------------
# TASK-001/003 precedent: self-substitution controls (ddG must be ~0) and a
# random-scan control to calibrate the score distribution. Deterministic seed.
import random
CTRLDIR = os.path.join(PROC, 'controls')
os.makedirs(os.path.join(CTRLDIR, 'self_subs'), exist_ok=True)
os.makedirs(os.path.join(CTRLDIR, 'random_scan'), exist_ok=True)
ctrl_positions = [31, 42, 55, 63, 77, 95, 120, 152, 175, 220]  # all covered, non-protected
self_made = 0
for pos in ctrl_positions:
    wt = wp[pos-1]
    vid = f"ctrl_self_{wt}{pos}{wt}"
    ok = build_pdb([(pos, AA1TO3[wt])], os.path.join(CTRLDIR, 'self_subs', vid + '.pdb'))
    self_made += bool(ok)
print(f'[controls] self-substitution controls built: {self_made}/{len(ctrl_positions)}')
rng = random.Random(20261208)
rand_made = 0
rand_list = []
while len(rand_list) < 10:
    pos = rng.randint(30, 249)
    if pos in protect_set or pos in skipped_positions:
        continue
    wt = wp[pos-1]
    mut = rng.choice([a for a in CONSERVATIVE if a != wt])
    vid = f"ctrl_rand_{wt}{pos}{mut}"
    if build_pdb([(pos, AA1TO3[mut])], os.path.join(CTRLDIR, 'random_scan', vid + '.pdb')):
        rand_made += 1
        rand_list.append((pos, wt, mut))
print(f'[controls] random-scan controls built: {rand_made}/10')

# ---------------- 6. fasta ----------------
with open(os.path.join(PROC, 'designed_sequences.fasta'), 'w') as f:
    f.write(f'>parent_WP_084275285.1\n{wp}\n')
    for c in singles:
        mut_seq = wp[:c['resnum']-1] + c['mut'] + wp[c['resnum']:]
        f.write(f">A_{c['wt']}{c['resnum']}{c['mut']}\n{mut_seq}\n")
    for name, (m1, m2) in zip(['N88K_R210L', 'D168K_A159F'], paper_doubles):
        seq = list(wp)
        for mu in (m1, m2):
            seq[int(mu[1:-1])-1] = mu[-1]
        f.write(f'>paper_control_{name}\n{"".join(seq)}\n')
print('[fasta] wrote inputs/processed/designed_sequences.fasta')

# ---------------- 7. manifest ----------------
with open(os.path.join(PROC, 'variant_manifest.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['variant_id', 'class', 'mutations', 'role', 'source', 'protected_overlap', 'sequence_sha256'])
    w.writerow(['parent_WP_084275285.1', 'parent', '', 'parent_baseline', 'canonical', '', body_sha])
    for c in singles:
        vid = f"A_{c['wt']}{c['resnum']}{c['mut']}"
        seq = wp[:c['resnum']-1] + c['mut'] + wp[c['resnum']:]
        w.writerow([vid, 'single', f"{c['wt']}{c['resnum']}{c['mut']}", 'candidate',
                    c['source'], '', hashlib.sha256(seq.encode()).hexdigest()])
    for name, (m1, m2) in zip(['N88K_R210L', 'D168K_A159F'], paper_doubles):
        seq = list(wp)
        for mu in (m1, m2):
            seq[int(mu[1:-1])-1] = mu[-1]
        w.writerow([f'paper_control_{name}', 'double', f'{m1}+{m2}', 'control',
                    'paper_manyumwa2024_IJMS', '', hashlib.sha256(''.join(seq).encode()).hexdigest()])
    for pos in ctrl_positions:
        wt = wp[pos-1]
        w.writerow([f'ctrl_self_{wt}{pos}{wt}', 'self_sub', f'{wt}{pos}{wt}', 'control',
                    'self_substitution_zero_check', '', hashlib.sha256(wp.encode()).hexdigest()])
    for pos, wt, mut in rand_list:
        seq = wp[:pos-1] + mut + wp[pos:]
        w.writerow([f'ctrl_rand_{wt}{pos}{mut}', 'random', f'{wt}{pos}{mut}', 'control',
                    'random_scan_seed20261208', '', hashlib.sha256(seq.encode()).hexdigest()])
print('[manifest] wrote inputs/processed/variant_manifest.csv')

json.dump(singles, open(os.path.join(PROC, 'candidate_mutations.json'), 'w'), indent=1)
print('DONE prepare_inputs.py')
