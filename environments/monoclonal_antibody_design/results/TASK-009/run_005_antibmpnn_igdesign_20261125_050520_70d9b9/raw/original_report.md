# task_009_trem2_scfv_design — consolidated matched report

## Result

Across four completed, echo-sequence-verified design routes (15 candidate complexes), the highest matched Boltz2 ipTM was **cand067 ipTM 0.8618** (Δ vs matched control -0.0369). The unmodified reference control scored ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424 (raw 0-1), PDE 0.3989. **No candidate improved interface confidence over the reference.** This is a valid negative computational outcome, preserved rather than optimized away.

## Matched protocol and scope

Every candidate and the reference used the same prepared TREM2 construct (Q9NZC2 17-142 + His6) and the same Boltz2 complex-prediction protocol; only the scFv sequence differed. Submitted scFv sequences were verified against PDB echoes before inclusion. Chain roles: TREM2 = antigen, scFv = binder. Scores are reported on their native scales (ipTM/pTM 0-1; complex pLDDT raw 0-1; PDE lower is better).

## Routes and editing scope

- R1 AntiBMPNN backbone-first CDR design: 4 evaluated candidates; best cand10_T009-C10 ipTM 0.7969.
- R2 IgDesign VH-CDR redesign (v3 echo-verified): 4 evaluated candidates; best cand067 ipTM 0.8618.
- R3 agCDR backbone + local AntiBMPNN: 4 evaluated candidates; best cand032 ipTM 0.7413.
- R4 local epitope-conditioned backbone + AntiBMPNN: 3 evaluated candidates; best s2_cand13 ipTM 0.6039.

The scFv is VH 1-123 / (G4S)3 linker 124-138 / VL 139-245. Edits are CDR-local; framework, linker, pairing and conserved cysteines are preserved. Per-candidate edits and exclusions are in reference_comparison.csv and shortlist.csv.

## Claims and limits

- Published catalog values (ipTM 0.90096, pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are external context; identical catalog processing settings are not established, so all deltas use the matched execution control.
- ESMFold pLDDT is 0-100 and ProteinMPNN scores/recovery belong to separate source calculations; they are not mixed with Boltz2 complex scores.
- Computational scores do not establish experimental affinity, TREM2 agonism/antagonism or cellular activity.
- No glycans or experimental epitope map were supplied; interface inspection is in the predicted extracellular construct context only.

## Evidence

designed_sequences.fasta, metrics.json, benchmark_comparison.csv and reference_comparison.csv are generated directly from the four accepted run packages listed in metrics.json provenance.
