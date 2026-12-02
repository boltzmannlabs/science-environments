# wf5 — IgDesign input-contract gate check (CDR-H3-masked Fab conditioning)

Question: does IgDesign's input contract support consuming a **coordinates-removed** CDR-H3-masked Fab complex (H3 atoms deleted from chain C, IMGT 105–117) as generation conditioning? IgDesign was NOT run.

## Contract terms found (file + line citations)

1. **Input is a parsed PDB with full coordinates required per chain.** `pdb_antibody.py` `parse_chain` (lines 245–269): every configured chain with `has_coords: True` gets `coords = data.get("coords") or parsed["coords"][:, :natoms, :]` (L261) — residue rows come from the ATOM records; deleted residues leave no rows, no placeholder.
2. **Sequence/coordinates index alignment is positional.** `add_immunoglobulin` (L272–303) slices `sequence = sequence[start:end]; coords = coords[start:end]` (L289–290) on shared indices; a chain whose H3 atoms were deleted either loses those sequence positions too or misaligns sequence↔coords.
3. **Missing atoms within a residue are repaired; missing residues are not.** `structure_utils.py` `nan_to_ca` (L9–15) only overwrites atom slots whose validity mask is false with the **same residue's CA** (`coords[~mask] = ca[~mask]`, L14) — it presupposes a CA per residue. `pdb_antibody.py` L191–192 then applies `nan_to_ca` + `nan_to_num_(...,0)`. A fully deleted residue has no CA; nothing regenerates backbone for it.
4. **Random coords are a design-mode flag, not a masking mechanism.** `parse_chain` L262–268: only when `has_coords: False` are `np.random.randn` coords substituted. The prior task_015-style runs (`platform-igdesign-runs.md` L9–27) supplied a fully coordinate-populated input PDB (light=A, heavy=B, antigen=C, renumbered from 1) — the documented contract path never deletes CDR atoms.
5. **Prior-run precedent uses intact complexes.** `local-igdesign-runs.md` describes masked reconstruction via the model's own masking, and task_015 IL36R configs (`run_001_igdesign_hcdr3_native_reconstruction.json`, five-key form) plus `run_igdesign_mmap.py` confirm the input complex PDB is complete; CDR redesign happens through the tool's fixed internal CDR windows, not through physically removed coordinates.

## Verdict: **NOT_CONFIRMED**

Unconfirmed term: **conditioning on a structure with physically deleted (coordinates-removed) CDR-H3 residues is not supported** — IgDesign's contract requires complete per-residue coordinates for every chain it parses; missing atoms are only repaired within a residue that still has a CA (`nan_to_ca`, `structure_utils.py:9-15`), and missing residues are neither re-created nor masked (they shift or truncate the positional sequence↔coordinate alignment in `add_immunoglobulin`, `pdb_antibody.py:288-290`). H3 masking must instead be expressed through IgDesign's own fixed CDR-window redesign mechanism on an intact input PDB (per `platform-igdesign-runs.md` L25–27), which is a different contract than the coordinates-removed conditioning this gate asked about.
