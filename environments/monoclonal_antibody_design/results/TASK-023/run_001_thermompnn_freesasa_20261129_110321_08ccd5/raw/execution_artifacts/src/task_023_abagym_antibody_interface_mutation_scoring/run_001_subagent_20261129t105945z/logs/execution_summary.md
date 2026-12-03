# Execution summary — task_023 / run_001_subagent_20261129T105945Z

Preparation: pinned AbAgym CSV (git blob 116477ac…, sha256 41685353…) and prepared `Cetuximab_1yy9.pdb` (git blob 39a15287…) provisioned and hash-verified. 659 unique EGFR/Cetuximab antibody H/L interface mutations selected; metadata's 608 retained as discrepancy. All 659 substitutions verified against the parent via ANARCI Kabat mapping with five documented CDR-H3 offset corrections.

Tools: research hierarchy `antibody-specialist-v2 → monoclonal-research-coordinator → five approved workers` returned genuine records (research only). Boltzmann `stability-binding-ddg` inspected but not suitable for explicit substitutions; FoldX license expired. Scientific execution used local ThermoMPNN ens1 (GPU, 659/659, 0 failures) and FreeSASA in-complex RSA (659/659, 0 failures), plus a pre-registered rank aggregate.

Outputs: WF1/WF2/WF3 raw scores, frozen score bundle and sha256 manifest (frozen 12:04:34Z before label join), isolated evaluation label table, metrics with bootstrap CIs, top-20 shortlist, seven required result files, source inventories and config.

Numeric results (pre-registered, EGFR-only, 659 evaluated, 33 disruptive / 626 retaining): WF1 ρ=0.192/AUC=0.441; WF2 ρ=0.318/AUC=0.523; WF3 ρ=0.359/AUC=0.446. Post-hoc source-implied orientation sensitivity (not selection): AUC WF1=0.532, WF2=0.652, WF3=0.626.

Decisions: no model/prompt/sign/threshold tuned from labels; negative AUC retained; source-reported mixed-target averages kept in a separate benchmark scope; benchmark reference hash discrepancy recorded.
