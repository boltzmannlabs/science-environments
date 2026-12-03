import numpy as np, json

THREE2ONE = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def load_pdb(path):
    chains = {}
    for line in open(path):
        if line.startswith('ATOM') and line[12:16].strip() == 'CA':
            ch = line[21]
            res = THREE2ONE.get(line[17:20].strip(), 'X')
            try:
                x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            except ValueError:
                continue
            chains.setdefault(ch, ([], []))
            chains[ch][0].append(res)
            chains[ch][1].append((x, y, z))
    return {c: (''.join(s), np.array(xy)) for c, (s, xy) in chains.items()}

def kabsch_rmsd(P, Q):
    """RMSD after optimal superposition of P onto Q."""
    P, Q = np.asarray(P, float), np.asarray(Q, float)
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    Pr = (R @ Pc.T).T
    return float(np.sqrt(((Pr - Qc)**2).sum() / len(P))), R, P.mean(0), Q.mean(0)

REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
POS = {'H1': range(26,34), 'H2': range(51,59), 'H3': range(97,112)}
FW_IDX = [i for i in range(len(REF_VH)) if not any((i+1) in r for r in POS.values())]  # 0-based

def analyze(job_dir, label):
    st = load_pdb(f'{job_dir}/boltz_pdb/1_model_0.pdb')
    vh_seq, vh_ca = st['A']; vl_seq, vl_ca = st['B']
    assert len(vh_seq) == 122, f"{label}: VH len {len(vh_seq)}"
    # reference = itself for the reference job; else align to native reference job structure
    return vh_seq, vl_seq, vh_ca, vl_ca

# Load reference (native) coordinates
ref_vh_seq, ref_vl_seq, ref_vh_ca, ref_vl_ca = analyze('job', 'ref')

def scrmsd(vh_ca, vl_ca):
    """Superpose on framework (VH FW + all VL), report per-region + Fv RMSD."""
    mob = np.vstack([vh_ca[FW_IDX], vl_ca])
    tgt = np.vstack([ref_vh_ca[FW_IDX], ref_vl_ca])
    rmsd_fw, R, pc, qc = kabsch_rmsd(mob, tgt)
    def apply(X):
        return (R @ (X - pc).T).T + qc
    vh_t, vl_t = apply(vh_ca), apply(vl_ca)
    out = {'framework_superpose_rmsd': rmsd_fw}
    for name, rng in POS.items():
        idx = [i for i in rng]
        out[f'scRMSD_{name}'] = float(np.sqrt(((vh_t[idx] - ref_vh_ca[idx])**2).sum(1).mean()))
    fv = np.vstack([vh_t, vl_t]); fvref = np.vstack([ref_vh_ca, ref_vl_ca])
    out['scRMSD_Fv'] = float(np.sqrt(((fv - fvref)**2).sum(1).mean()))
    return out

jobs = {
  'reference_native': 'job',
  'h3only_s087': 'job-1', 'h3only_s063': 'job-2', 'h3only_s005': 'job-3',
  'h123_s085': 'job-4', 'h123_s007': 'job-5', 'h123_s015': 'job-6',
}
results = {}
for label, jd in jobs.items():
    st = load_pdb(f'{jd}/boltz_pdb/1_model_0.pdb')
    vh_seq, vh_ca = st['A']; vl_seq, vl_ca = st['B']
    # sanity: VL must equal native VL; VH framework must match
    assert vl_seq == REF_VL, f"{label} VL mismatch"
    r = scrmsd(vh_ca, vl_ca)
    r['vh_seq'] = vh_seq
    results[label] = r
    print(f"{label:18s} FW {r['framework_superpose_rmsd']:.3f} | H1 {r['scRMSD_H1']:.3f} H2 {r['scRMSD_H2']:.3f} H3 {r['scRMSD_H3']:.3f} | Fv {r['scRMSD_Fv']:.3f}")

json.dump(results, open('/home/boltzmann10/.sci/workspace/outputs/scrmsd_results.json','w'), indent=1)
print("\nsaved scrmsd_results.json")
