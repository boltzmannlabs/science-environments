# Boltz-2 Structure Predictions - TASK-001

**Run:** RUN-20261203-001 (updated 2026-12-07)  
**Method:** Boltz-2 complex structure prediction (9 jobs)  
**Scope:** All 7 tandem constructs + 2 IL-23 complexes

## Summary

All 9 Boltz-2 structure prediction jobs completed successfully:
- 7 constructs × TNF-alpha (binary)
- 2 constructs × IL-23 (ternary: construct + p19 + p40)

**Confidence scores (avg pLDDT):**
- Bsn1+TNF: 81.8 (1 model)
- Bsn1+IL-23: 83.4 (2 models, best)
- Bsn2+TNF: 82.2 (1 model)
- Bsn3-1+IL-23: 82.3 (2 models, best)
- Bsn3-1+TNF: 83.1 (1 model)
- Bsn4+TNF: 79.3 (1 model)
- Bsn5+TNF: 84.0 (1 model)
- Bsn6+TNF: 85.3 (1 model, highest)
- Bsn7+TNF: 82.8 (1 model)

## Boltz-2 Job IDs

| Complex | doc_id | Models | pLDDT |
|---------|--------|--------|-------|
| Bsn1_TNF | 6b163f5d53fd646b9b79fc9b | 1 | 81.8 |
| Bsn1_IL23 | 6b16414d53fd646b9b79fcfa | 2 | 83.4 |
| Bsn2_TNF | 6b164156a3ebe760abd8cf9c | 1 | 82.2 |
| Bsn3-1_IL23 | 6b1642ffa3ebe760abd8cffd | 2 | 82.3 |
| Bsn3-1_TNF | 6b164308c6a4dbe3fbcf115b | 1 | 83.1 |
| Bsn4_TNF | 6b164581774c7c28d6a0eae0 | 1 | 79.3 |
| Bsn5_TNF | 6b16458a53fd646b9b79fdf3 | 1 | 84.0 |
| Bsn6_TNF | 6b16469ec6a4dbe3fbcf1236 | 1 | 85.3 |
| Bsn7_TNF | 6b1646a60ad16cc086cefabf | 1 | 82.8 |

## Artifacts

All PDB files extracted to:
```
runs/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/boltz2_results/
├── Bsn1_TNF/boltz_pdb/1_model_0.pdb
├── Bsn1_IL23/boltz_pdb/1_model_0.pdb, 2_model_0.pdb
├── Bsn2_TNF/boltz_pdb/1_model_0.pdb
├── Bsn3-1_IL23/boltz_pdb/1_model_0.pdb, 2_model_0.pdb
├── Bsn3-1_TNF/boltz_pdb/1_model_0.pdb
├── Bsn4_TNF/boltz_pdb/1_model_0.pdb
├── Bsn5_TNF/boltz_pdb/1_model_0.pdb
├── Bsn6_TNF/boltz_pdb/1_model_0.pdb
└── Bsn7_TNF/boltz_pdb/1_model_0.pdb
```

## Notes

- Boltz-2 predicts **structure**, not binding affinity
- Published PMF values (Bai et al. Table 5) remain the only binding-energy benchmark
- Boltz-2 structures provide 3D coordinates for interface analysis and validation
- All constructs show good confidence (pLDDT > 79)
- IL-23 complexes have 2 models due to heterodimer (p19+p40) assembly