"""Candidate-specific Vina docking: rebuild active-site receptor per shortlisted mutant, dock 3-cyanopyridine, matched conditions."""
import json, os
import numpy as np
from Bio.PDB import MMCIFParser, PDBIO, PDBParser
from vina import Vina

run=os.environ['RUN']; proc=run+'/inputs/processed'
rows=json.load(open(proc+'/stability_ranking.json'))
short=[r for r in rows if r['stabilizing']]
print('shortlisted for docking:', [r['sub'] for r in short])

p=MMCIFParser(QUIET=True)
box=json.load(open(proc+'/docking_box.json'))
c=box['center']; s=box['size_angstrom']

def prep_receptor(pdb_path, out_pdb):
    st=PDBParser(QUIET=True).get_structure('m', pdb_path)
    m=st[0]; ch={cc.id:cc for cc in m}
    for cid in list(ch):
        for r in list(ch[cid]):
            if r.get_resname()=='HOH': ch[cid].detach_child(r.id)
    # locate Co (author 301) for distance filter
    cores=[r for r in ch['A'] if r.id[1]==301]
    cod=np.array([a.coord for a in cores[0]])[0] if cores else np.array(c)
    drop=[]
    for cid in list(ch):
        for r in list(ch[cid]):
            if r.id[0]!=' ':
                drop.append((cid,r)); continue
            dmin=min(np.linalg.norm(a.coord-cod) for a in r)
            if dmin>22: drop.append((cid,r))
    for cid,r in drop: ch[cid].detach_child(r.id)
    for old,new in [('A-2','C'),('B-2','D')]:
        if old in ch: ch[old].id=new
    io=PDBIO(); io.set_structure(st)
    io.save(out_pdb)

results=[]
for r in short:
    sub=r['sub']; chain=r['chain']
    mutpdb=f"{proc}/mutants/{chain}_{sub}.pdb"
    rec_pdb=f"{proc}/receptor_{sub}.pdb"
    prep_receptor(mutpdb, rec_pdb)
    base=f"docking/receptor_{sub}"
    helper = os.environ.get('MK_PREPARE_RECEPTOR')
    if helper:
        cmd = f"{helper} --read_pdb {rec_pdb} -o {base} -p {base}.pdbqt --write_pdb {base}_write.pdb"
    else:
        try:
            import meeko  # noqa: F401
            cmd = f"python3 -m meeko.cli.mk_prepare_receptor --read_pdb {rec_pdb} -o {base} -p {base}.pdbqt --write_pdb {base}_write.pdb"
        except ImportError:
            raise RuntimeError('meeko not importable in this Python; set MK_PREPARE_RECEPTOR to a mk_prepare_receptor CLI (e.g. from the meeko env) to prepare receptors')
    os.system(f"{cmd} > /dev/null 2>&1")
    if not os.path.exists(base+'.pdbqt'):
        print('FAILED receptor prep', sub); continue
    v=Vina(sf_name='vina', seed=42, verbosity=0)
    v.set_receptor(base+'.pdbqt')
    v.set_ligand_from_file(run+'/docking/ligand.pdbqt')
    v.compute_vina_maps(center=c, box_size=s)
    v.dock(exhaustiveness=8, n_poses=9)
    e=v.energies()
    affs=[float(row[0]) for row in e]
    best=min(affs)
    r['candidate_best_affinity_kcal_mol']=best
    r['candidate_all_affinities']=affs
    r['docking_receptor']=base+'.pdbqt'
    results.append(r)
    print(sub, 'best affinity:', best, 'parent best: -5.41', 'delta:', round(best-(-5.41),3))

json.dump(results, open(run+'/raw/vina_docking_shortlist.json','w'), indent=1)
json.dump(results, open(proc+'/shortlist_docked.json','w'), indent=1)
print('done')
