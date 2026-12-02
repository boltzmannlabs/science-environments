
import numpy as np, glob, os, json

def kabsch(P, Q):
    cp = P.mean(0); cq = Q.mean(0)
    Pc, Qc = P-cp, Q-cq
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    D = np.diag([1,1,np.sign(np.linalg.det(Vt.T @ U.T))])
    R = Vt.T @ D @ U.T
    Pa = (Pc @ R.T) + cq
    return Pa, float(np.sqrt(np.mean(np.sum((Pa-Q)**2, axis=1))))

def tm_score(P, Q, n):
    d0 = 0.33*(n-15)**0.67 + 0.5
    d = np.sqrt(np.sum((P-Q)**2, axis=1))
    return float(np.mean(1.0/(1.0+(d/d0)**2)))

def ca_atoms(path, chain, lo, hi):
    pts = []
    with open(path) as f:
        for line in f:
            if not line.startswith('ATOM'): continue
            if line[12:16].strip() != 'CA': continue
            if line[21] != chain: continue
            rs = int(line[22:26].strip())
            if lo <= rs <= hi:
                pts.append([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    return np.array(pts)

# Native CDR-H3: PDB 97-115
native = ca_atoms('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb','C',97,115)
n = len(native)
print(f"Native CDR-H3 CA (PDB 97-115): {n} atoms")

results = []
for fp in sorted(glob.glob('/home/boltzmann10/.sci/cache/scratch/lcat_task/agcdr_results/generated_structures/generated_sample_*.pdb'),
                key=lambda x: int(''.join(filter(str.isdigit, os.path.basename(x))))):
    gen = ca_atoms(fp,'A',97,115)
    if len(gen) != n: continue
    aligned, rmsd = kabsch(gen, native)
    tms = tm_score(aligned, native, n)
    results.append({'sample': os.path.basename(fp), 'rmsd': rmsd, 'tm_score': tms})

results.sort(key=lambda x: x['rmsd'])
print(f"\n{'Sample':<25} {'RMSD(A)':>8} {'TM-score':>9}")
for r in results:
    print(f"{r['sample']:<25} {r['rmsd']:>8.3f} {r['tm_score']:>9.4f}")
rmsds=[r['rmsd'] for r in results]; tms=[r['tm_score'] for r in results]
print(f"\nMean RMSD: {np.mean(rmsds):.3f} A | Best: {np.min(rmsds):.3f} A")
print(f"Mean TM-score: {np.mean(tms):.4f} | Best: {np.max(tms):.4f}")
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/agcdr_rmsd_correct.json','w') as f:
    json.dump(results, f, indent=2)
print("Saved agcdr_rmsd_correct.json")
