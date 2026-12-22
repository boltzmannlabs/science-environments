import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

DIENE_SMILES = 'C=CC=CC(=O)NCc1ccccc1'
DIENOPHILE_SMILES = 'O=C1C=CC(=O)N1C'

def embed(smiles, seed=42):
    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)
    res = AllChem.EmbedMolecule(mol, randomSeed=seed)
    assert res == 0, f'embed failed for {smiles}'
    AllChem.UFFOptimizeMolecule(mol, maxIters=200)
    return mol

def heavy_atoms(mol):
    atoms = []
    conf = mol.GetConformer()
    for at in mol.GetAtoms():
        if at.GetAtomicNum() == 1:
            continue
        pos = conf.GetAtomPosition(at.GetIdx())
        atoms.append((at.GetSymbol(), np.array([pos.x, pos.y, pos.z])))
    return atoms

def atoms_xyz(atoms, path):
    with open(path, 'w') as f:
        f.write(f'{len(atoms)}\n')
        f.write(path + '\n')
        for sym, p in atoms:
            f.write(f'{sym} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n')

if __name__ == '__main__':
    d = embed(DIENE_SMILES)
    p = embed(DIENOPHILE_SMILES)
    d_heavy = heavy_atoms(d)
    p_heavy = heavy_atoms(p)
    print(f'diene heavy atoms: {len(d_heavy)}, dienophile heavy atoms: {len(p_heavy)}')
    atoms_xyz(d_heavy, 'artifacts/diene_reactant.xyz')
    atoms_xyz(p_heavy, 'artifacts/dienophile_reactant.xyz')
