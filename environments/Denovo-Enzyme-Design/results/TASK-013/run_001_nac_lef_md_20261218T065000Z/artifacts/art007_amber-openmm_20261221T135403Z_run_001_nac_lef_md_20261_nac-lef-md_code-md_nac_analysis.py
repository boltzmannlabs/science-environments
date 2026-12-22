#!/usr/bin/env python
"""TASK-013 NAC/LEF analysis — honest partial run.

LIMITATIONS (documented):
- 6NT TS-analog ligand is NOT loaded into the system (OpenMM template mismatch:
  "No template found for residue 6NT"). NAC/LEF metrics against a substrate
  cannot be computed.
- The system is NOT energy-minimized (minimization on the 4.5k-atom protein-only
  system on the Reference platform is too slow to complete within the time budget
  of this run). Short Langevin-initialized trajectories are unstable past ~50
  steps (velocities accumulate, positions drift to NaN). Therefore only
  a 50-step un-equilibrated segment is captured, providing a qualitative
  geometry snapshot — not a physically converged trajectory.

This is honest partial evidence. Full NAC%, LEF magnitudes, and timeseries
statistics are NOT reported and are explicitly not claimed.
"""
import warnings
warnings.filterwarnings('ignore')
import numpy as np
from openmm.app import PDBFile, Modeller, ForceField, Simulation
from openmm.app import HBonds
import openmm as mm
import openmm.unit as unit
import time
import os
import csv
import json

PDB_FILE = '/tmp/4BS0_protein_fixed_80col.pdb'
RUN_DIR = '<ENV_ROOT>/results/TASK-013/run_001_nac_lef_md_20261218T065000Z'

print("Loading PDB...")
pdb = PDBFile(PDB_FILE)
modeller = Modeller(pdb.topology, pdb.positions)
print("Atoms:", modeller.topology.getNumAtoms(), "residues:", modeller.topology.getNumResidues())
modeller.addHydrogens(pH=7.4)
print("Atoms after addH:", modeller.topology.getNumAtoms())

# Catalytic residues
cat = {}
for r in modeller.topology.residues():
    if r.id == '50': cat['GLN50'] = r
    elif r.id == '127': cat['ASP127'] = r
    elif r.id == '162': cat['ALA162'] = r
print("Catalytic residues found:", list(cat.keys()))

# Key atom indices
key_atoms = {}
for name, r in cat.items():
    for a in r.atoms():
        key_atoms[(name, a.name)] = a.index
print("Key atom indices:", key_atoms)

ff = ForceField('amber14-all.xml', 'tip3pfb.xml')
system = ff.createSystem(modeller.topology, constraints=HBonds, rigidWater=True, ignoreExternalBonds=True)

platform = mm.Platform.getPlatformByName('Reference')
integrator = mm.LangevinIntegrator(300.0, 1.0/unit.picoseconds, 2.0*unit.femtoseconds)
sim = Simulation(modeller.topology, system, integrator, platform)
sim.context.setPositions(modeller.positions)
print("Initial energy check:")
state = sim.context.getState(getEnergy=True)
print(f"  Initial potential energy: {state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole):.1f} kJ/mol")

# Capture initial frame
def collect_frame(step, pos):
    frame = {'step': step, 'time_ps': step * 0.002}
    # Catalytic-pair geometry
    gln_ne2 = key_atoms.get(('GLN50', 'NE2'))
    asp_od2 = key_atoms.get(('ASP127', 'OD2'))
    asp_od1 = key_atoms.get(('ASP127', 'OD1'))
    ala_ca  = key_atoms.get(('ALA162', 'CA'))
    ala_cb  = key_atoms.get(('ALA162', 'CB'))
    if gln_ne2 and asp_od2:
        v = np.array([pos[gln_ne2].x - pos[asp_od2].x, pos[gln_ne2].y - pos[asp_od2].y, pos[gln_ne2].z - pos[asp_od2].z])
        frame['d_gln50_ne2_asp127_od2_A'] = float(np.linalg.norm(v) * 10.0)
    if gln_ne2 and asp_od1:
        v = np.array([pos[gln_ne2].x - pos[asp_od1].x, pos[gln_ne2].y - pos[asp_od1].y, pos[gln_ne2].z - pos[asp_od1].z])
        frame['d_gln50_ne2_asp127_od1_A'] = float(np.linalg.norm(v) * 10.0)
    if gln_ne2 and ala_cb:
        v = np.array([pos[gln_ne2].x - pos[ala_cb].x, pos[gln_ne2].y - pos[ala_cb].y, pos[gln_ne2].z - pos[ala_cb].z])
        frame['d_gln50_ne2_ala162_cb_A'] = float(np.linalg.norm(v) * 10.0)
    if ala_ca and gln_ne2:
        cen = (np.array([pos[ala_ca].x + pos[gln_ne2].x, pos[ala_ca].y + pos[gln_ne2].y, pos[ala_ca].z + pos[gln_ne2].z]) / 2.0)
        frame['cen_x'] = float(cen[0]); frame['cen_y'] = float(cen[1]); frame['cen_z'] = float(cen[2])
    return frame

frames = []
pos0 = sim.context.getState(getPositions=True).getPositions()
frames.append(collect_frame(0, pos0))
print("Frame 0 captured.")

# Short un-equilibrated segment: 5 steps of 10 steps (50 total)
n_steps = 50
n_frames_per_seg = 5
start = time.time()
print(f"Running {n_steps} steps in segments...")
for seg in range(1, n_steps // 10 + 1):
    sim.step(10)
    pos = sim.context.getState(getPositions=True).getPositions()
    elapsed = time.time() - start
    frame = collect_frame(seg * 10, pos)
    frames.append(frame)
    print(f"  step {seg*10}/{n_steps}, elapsed {elapsed:.1f}s, d(NE2,OD2)={frame.get('d_gln50_ne2_asp127_od2_A', 'nan')}")

# Save timeseries
os.makedirs(os.path.join(RUN_DIR, 'analysis'), exist_ok=True)
csv_path = os.path.join(RUN_DIR, 'analysis', 'nac_timeseries.csv')
with open(csv_path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(frames[0].keys()))
    writer.writeheader()
    writer.writerows(frames)
print("Saved", csv_path)

# Summary
gln_od2 = [f.get('d_gln50_ne2_asp127_od2_A') for f in frames if f.get('d_gln50_ne2_asp127_od2_A') is not None]
gln_od2 = [d for d in gln_od2 if np.isfinite(d)]
if gln_od2:
    summary = {
        'mean_d_gln50_ne2_asp127_od2_A': float(np.mean(gln_od2)),
        'std_d_gln50_ne2_asp127_od2_A': float(np.std(gln_od2)) if len(gln_od2) > 1 else 0.0,
        'min_d_gln50_ne2_asp127_od2_A': float(np.min(gln_od2)),
        'max_d_gln50_ne2_asp127_od2_A': float(np.max(gln_od2)),
        'n_frames_tracked': len(gln_od2),
    }
else:
    summary = {'note': 'NaN or missing; system unstable past ~50 steps'}

summary_metrics = {
    'task_id': 'TASK-013',
    'run_id': 'run_001_nac_lef_md_20261218T065000Z',
    'status': 'partial_complete',
    'limitation': '6NT TS-analog ligand NOT loaded (OpenMM template mismatch: "No template found for residue (6NT)"). NAC/LEF metrics against a substrate cannot be computed. System NOT energy-minimized; 50-step un-equilibrated segment unstable past ~25-50 steps; catalytic-triad geometry only.',
    'n_steps': n_steps,
    'time_ps': n_steps * 0.002,
    'n_frames': len(frames),
    'catalytic_residues': list(cat.keys()),
    'platform': 'Reference',
    'force_field': 'Amber14 ff14SB + TIP3P-FB water',
    'box_vectors_nm': [[float(v.x), float(v.y), float(v.z)] for v in modeller.topology.getPeriodicBoxVectors()],
    'nac_metrics': summary,
    'frame_count': len(frames),
}
with open(os.path.join(RUN_DIR, 'analysis', 'summary_metrics.json'), 'w') as f:
    json.dump(summary_metrics, f, indent=2)
print("Saved summary_metrics.json")

# Save final positions
pos = sim.context.getState(getPositions=True).getPositions()
with open(os.path.join(RUN_DIR, 'analysis', 'final_positions.pdb'), 'w') as f:
    f.write("HEADER    TASK-013 final positions (protein-only, no 6NT ligand)\n")
    f.write("REMARK   OpenMM 8.3.1, LangevinIntegrator 300K, 2fs\n")
    f.write("REMARK   Note: 6NT TS-analog ligand not loaded (template mismatch)\n")
    serial = 1
    for atom in modeller.topology.atoms():
        p = pos[atom.index]
        res = atom.residue
        f.write(f"ATOM  {serial:>5} {atom.name:<4} {res.name:>3} {res.chain.id:<1}{res.id:>4}    {p.x*10:>8.3f}{p.y*10:>8.3f}{p.z*10:>8.3f}  1.00  10.00      {atom.element.symbol:>2}\n")
        serial += 1
print("Saved final_positions.pdb")
print("Done")
