# Agent-scientist activity log (retrospective summary)

- Research phase dispatched through antibody-specialist-v2 -> monoclonal-research-coordinator
  -> five approved workers (native run IDs sa-0-64213dca, sa-1-2b4e3cf4, sa-0-aad488aa,
  sa-2-67f27c00, sa-0-ffd3256c); consolidated return relayed via dispatch vehicle.
- Plan imported to the task execution ledger (12 stages, 16 endpoints; frozen sha 16bb2890...).
- SN0/SN1/SN3 executed and validated; SN2 mask-gate probe (job 6b05b5b61715676d0340605a)
  froze the AntiBMPNN mask encoding; SN4 native control (3 Boltz2 jobs).
- WF-A (GPU, scheduler-held exclusive lock; first attempt self-deadlocked on a double
  flock authoring defect, replaced by v3 without scientific loss), WF-B after GPU release.
- WF-C/WF-D: 4 remote AntiBMPNN jobs; outputs verified (counts, mask conformance, VL receipt).
- EVAL: 8 cells, 402/402 samples pass integrity; AAR endpoints computed.
- STRUCT: 9 shortlisted candidates x 3 Boltz2 replicates (27 jobs) downloaded and scored.
- REPORT: five canonical deliverables assembled and hash-verified.
- All stages validated in the ledger; final result review dispatched through the hierarchy.
