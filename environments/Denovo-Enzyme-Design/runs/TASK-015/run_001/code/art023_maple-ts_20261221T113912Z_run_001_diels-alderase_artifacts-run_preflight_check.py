"""Reproduce the agent-19 preflight check to verify our runtime setup."""
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path('<HOME>/Esther/agents/spe')
MODEL_ROOT = ROOT / 'campaign' / 'models' / 'mace_anicc'
RUNTIME = MODEL_ROOT / 'runtime' / 'e3nn044'
sys.path.insert(0, str(RUNTIME))

import e3nn
import torch
from ase.io import read
from mace.calculators import mace_anicc

print('e3nn version:', e3nn.__version__)
print('torch version:', torch.__version__)

MODEL_FILE = MODEL_ROOT / 'ani500k_large_CC.model'
print('Model file:', MODEL_FILE)
print('Size:', MODEL_FILE.stat().st_size)
print('SHA256:', hashlib.sha256(MODEL_FILE.read_bytes()).hexdigest())

# Try the exact preflight-style load
print('Loading calculator...')
t0 = time.time()
calc = mace_anicc(device='cuda', model_path=str(MODEL_FILE))
print(f'Load time: {time.time() - t0:.2f} s')

fixtures = ROOT / 'campaign' / 'fixtures' / 'structures'
water_path = fixtures / 'water.xyz'
atoms = read(str(water_path))
print(f'Atoms: {len(atoms)}, elements: {atoms.get_chemical_symbols()}')
atoms.calc = calc
E = atoms.get_potential_energy()
print(f'Water energy: {E:.6f} eV')
print(f'Water energy (Hartree): {E / 27.211386245988:.6f}')
forces = atoms.get_forces()
print(f'Forces shape: {forces.shape}')
print('Preflight OK')
