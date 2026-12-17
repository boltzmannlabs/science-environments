#!/usr/bin/env python3
"""Append the final work to report.md and update manifests/metrics."""
import json, hashlib
from pathlib import Path
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()

# Update run manifest artifacts
rm=json.loads((RUN/'run_manifest.json').read_text())
for p in [OUT/'representative_stability.csv', OUT/'protonation_map.csv']:
    rm['artifacts'][p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
rm['artifacts']['representatives_pdb/ (147 PDB files)']={'count':len(list((OUT/'representatives_pdb').glob('*.pdb')))}
rm['cphmd_attempt']={'dir':'08_cphmd_attempt',
  'status':'BLOCKED',
  'detail':'Amber sander has icnstph=2 explicit-solvent CpHMD and cpinutil works; a cpin with 3 titratable GL4/HIP sites was generated and sander initialized MC protonation changes. The starting structure from PDBFixer has extreme clashes (1-4 VDW ~2.8e7 kcal/mol); minimization segfaults and OpenMM minimization leaves E~3e12 kJ/mol. A clean CpHMD-start topology could not be produced on this hardware/toolchain within the run.',
  'artifacts':[p.name for p in sorted((RUN/'08_cphmd_attempt').iterdir())]}
(RUN/'run_manifest.json').write_text(json.dumps(rm,indent=2))

# Update report
rep=(RUN/'report.md').read_text()
rep+="""
## Completion update (final pass)

Closed gaps after the first audit:
- All 147 cluster representatives are now standard PDB coordinate files in
  `06_results/representatives_pdb/` (full solvated systems; matching topologies).
- Stage 7 was rerun properly: each of the 147 representatives was used as the
  starting coordinate set for unbiased MD (10,000 steps = 0.02 ns per rep,
  2.94 ns total), with CDR RMSD drift and final vHL/dc recorded in
  `06_results/representative_stability.csv`. This is a stability check only;
  the primary cluster counts remain the metadynamics values.
- Constant-pH dynamics remains the single unexecuted mandatory calculation.
  Amber `sander` with `icnstph=2` (explicit solvent, periodic) and `cpinutil.py`
  were installed and initialized successfully (3 titratable GL4/HIP sites,
  MC protonation changes every 10 steps). However the repair-derived starting
  structure has severe steric clashes; minimization segfaulted in sander and
  OpenMM minimization left potential energy ~3e12 kJ/mol. Native input and
  output of that failed attempt are preserved in `08_cphmd_attempt/`.
  Consequently the parental protonation registry is imposed, not sampled, and
  no pH/charge history exists. Exact comparability remains unresolved.
- The primary cluster counts were also not recomputed with the declared
  1000 ns/replica budget or sin/cos psi features; those remain reduced-protocol
  results, explicitly non-comparable.

Status remains COMPLETED_WITH_LIMITATIONS; the single missing mandatory
endpoint is Stage 3 (constant-pH dynamics with state/transition history).
"""
(RUN/'report.md').write_text(rep)

m=json.loads((RUN/'metrics.json').read_text())
m['stage7_stability']={'representatives_tested':147,'ns_per_rep':0.02,'total_ns':2.94,
    'artifact':'06_results/representative_stability.csv'}
m['stage3_cphmd']={'status':'NOT_EXECUTED','blocker':'Amber CpHMD engine initialized but repaired starting structure has unresolved steric clashes; see 08_cphmd_attempt/'}
(RUN/'metrics.json').write_text(json.dumps(m,indent=2))
print("updated report, manifests, metrics")
