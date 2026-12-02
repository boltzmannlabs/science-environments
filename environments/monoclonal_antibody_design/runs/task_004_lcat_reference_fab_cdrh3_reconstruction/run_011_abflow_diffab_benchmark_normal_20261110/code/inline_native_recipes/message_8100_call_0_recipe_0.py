
import numpy as np, glob, os, json

SKIP = set(('HOH','WAT','EDO','GLC','NAG','BME','CLR','SUL','PO4','NA','CL'))
H_STARTS = ('H','H1','H2','H3','HG1','HG2','HD1','HD2','HE1','HE2','HZ')

def heavy_atoms(path, chain, res_range=None):
    pts, res_ids = [], []
    with open(path) as fh:
        for line in fh:
            if not line.startswith('ATOM'): continue
            resn = line[17:20].strip()
            if resn in SKIP: continue
            an = line[12:16].strip()
            if any(an.startswith(h) for h in H_STARTS): continue
            if line[21] != chain: continue
            rs = int(line[22:26].strip())
            if res_range and not (res_range[0] <= rs <= res_range[1]): continue
            pts.append((float(line[30:38]),float(line[38:46]),float(line[46:54])))
            res_ids.append(rs)
    return np.array(pts), np.array(res_ids)

# Native interface (5BV7): CDR-H3 = C:96-114 vs antigen A
nc, nr = heavy_atoms('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb','C',(96,114))
na, nr_a = heavy_atoms('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb','A')
D = np.sqrt(((nc[:,None,:]-na[None,:,:])**2).sum(-1))
native_contact_res = sorted(set(nr[D.min(1) < 5.0].tolist()))
print("Native CDR-H3 residues with >=1 heavy-atom contact <5A to antigen:", native_contact_res, f"({len(native_contact_res)}/19)")
print("Native total heavy-atom contact pairs <4A:", int((D < 4.0).sum()), " <5A:", int((D < 5.0).sum()))

results = []
base = '/home/boltzmann10/.sci/cache/scratch/lcat_task/agcdr_results/generated_structures'
for fp in sorted(glob.glob(base+'/generated_sample_*.pdb'), key=lambda x: int(''.join(filter(str.isdigit, os.path.basename(x))))):
    gc, gr = heavy_atoms(fp,'A',(96,114))
    ga, gr_a = heavy_atoms(fp,'C')
    Dg = np.sqrt(((gc[:,None,:]-ga[None,:,:])**2).sum(-1))
    dmin = Dg.min(1)
    contact_res = sorted(set(gr[dmin < 5.0].tolist()))
    results.append({
        'sample': os.path.basename(fp),
        'contact_pairs_4A': int((Dg < 4.0).sum()),
        'contact_pairs_5A': int((Dg < 5.0).sum()),
        'cdrh3_residues_contacting_5A': len(contact_res),
        'min_cdrh3_to_antigen_dist_A': round(float(Dg.min()),2),
    })

results.sort(key=lambda x: -x['contact_pairs_5A'])
print(f"\n{'Sample':<26} {'pairs<4A':>9} {'pairs<5A':>9} {'res<5A':>7} {'minD(A)':>8}")
for r in results:
    print(f"{r['sample']:<26} {r['contact_pairs_4A']:>9} {r['contact_pairs_5A']:>9} {r['cdrh3_residues_contacting_5A']:>7} {r['min_cdrh3_to_antigen_dist_A']:>8}")
n = len(results)
print(f"\nMean pairs<5A: {sum(r['contact_pairs_5A'] for r in results)/n:.0f} | best {max(r['contact_pairs_5A'] for r in results)}")
print(f"Mean minD: {sum(r['min_cdrh3_to_antigen_dist_A'] for r in results)/n:.2f} A")

# native min dist
print("Native min CDR-H3-to-antigen dist:", round(float(D.min()),2), "A")
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/interface_contacts.json','w') as f:
    json.dump({'native': {'contact_pairs_5A': int((D<5.0).sum()), 'contact_residues_5A': native_contact_res, 'min_dist_A': round(float(D.min()),2)},
               'generated': results}, f, indent=2)
print("Saved interface_contacts.json")
