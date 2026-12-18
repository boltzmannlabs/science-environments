# Benchmark definition — TASK-003 (Cobalt nitrile hydratase thermostability)

- **Task definition:** [TASK-003](../../tasks/TASK-003-cobalt-nitrile-hydratase-thermostability/task.md)
- **Target:** Co-type nitrile hydratase from *Pseudonocardia thermophila* JCM3095 (`Q7SID2` α, 204 aa + `Q7SID3` β, 233 aa) — αββα tetramer from PDB `1IRE` assembly 1
- **Reaction & operating conditions:** `3-cyanopyridine + H2O → nicotinamide` (EC 4.2.1.84); low-spin Co(III) canonical catalytic state; substrate binding at low-spin Co(III) catalytic site; no pH/temperature-conditioned experimental gate — folding ΔΔG (ThermoMPNN) is the only conditioned endpoint
- **Reference article:** Miyanaga, A.; Fushinobu, S.; Ito, K.; Wakagi, T. (2001) *Crystal structure of cobalt-containing nitrile hydratase.* Biochem. Biophys. Res. Commun. 288:1169–1174. DOI 10.1006/bbrc.2001.5897 · PMID 11700034. RCSB PDB `1IRE`, 1.8 Å, X-ray.
- **Required evaluation gates:**
  1. Canonical sequence identity (α/β hashes, author numbering, PDB-to-UniProt map, assembly identity).
  2. Matched parent + variant ΔΔG on identical models/structure replicates, sign convention, and metal state.
  3. Preservation gates: all cobalt ligands (αCys108, αCys111-sulfinic acid, αCys113-sulfenic acid, αHis110), modified-residue chemistry, αββα assembly, α/β interface — retained across all candidates.
  4. Screen single substitutions before any combination construction; rebuild and reassess every combination (combinations were not performed this run).
  5. Fail-closed qualification: no variant without validated ΔΔG support; no extrapolation to experimental thermostability or catalytic activity.
