# Label exposure and isolation record (task 022, run run_001_subagent_20261129T105945Z)

Written 2026-11-29T11:10Z / verified `date -u`. Honest disclosure required by the
startup verification message and the execution contract.

## What was exposed

During initial terminal inspection of a *local, non-pinned* ProtAttBA copy of
`AB-Bind_experimental_data.csv` (sha256 `57120bfacb46ca3ee60ce12436bc7e65925069b382b7e30f4ba59af5400a5f71`;
34 1N8Z rows), the raw `ddG(kcal/mol)` outcome column was displayed in MAIN's
terminal output for 34 HER2/trastuzumab source rows. No experimental labels were
placed in any delegation, scoring assignment, research-worker context, or child
artifact. The exposed local copy is NOT the frozen panel: it lacks four
multi-substitution records present in the pinned upstream revision.

## Frozen authoritative panel

- Source: /home/boltzmann10/.sci/cache/scratch/abbind_pinned.csv
- URL: https://raw.githubusercontent.com/sarahsirin/AB-Bind-Database/f5af13df80000ad9e438a6ccf1147bd5f9d55dba/AB-Bind_experimental_data.csv
- SHA-256: 078ab9b5c64459d5aa2e39cfdfbabdedcd946fa6bccfb49d81f59df2e175e29f
- Exact `#PDB == 1N8Z` records: 38 (4 multi-substitution, 34 single-substitution).

## Isolation rules after disclosure

1. Scoring contexts receive `unlabeled_panel.json` (mutation strings, assay provenance, row IDs only).
2. Labels live solely in `evaluation_labels.json` and are joined by MAIN only after raw predictions
   are computed and frozen with their own hash.
3. MAIN has prior visual knowledge of the local labels; therefore the run cannot claim strict
   blinding of MAIN. Any method choice made after inspection is documented as potentially influenced
   by that exposure; no signs, transforms, row exclusions or model winners were selected from the
   exposed values. The frozen method was fixed before scoring and no label-driven tuning is performed.
4. Research workers receive only unlabeled panel metadata and task/benchmark text; they never receive
   per-variant outcome values.
5. The independent reviewer must explicitly assess this limitation.
