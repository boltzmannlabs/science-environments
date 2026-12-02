# Execution summary — task_020 / run_001_subagent_20261129T105945Z

Prepared 2026-11-29 UTC. Scope: assess the released anti-VEGF G6.31 expression panel (4,275 complete paired sequences) without redesign.

Inputs: pinned FLAb commit e05e3f0135783ffb7de412df6a1467e7a0031911 CSV (sha256 7ec320e663f01f1bfeee9c62eb2520d602a11e3cf12d8ca93a714e89ccb48e4b; 4,275 rows, source metadata 4,276 not authoritative). Scoring panel was label-free (heavy/light/ID only); `fitness`/`enrichment ratio` were quarantined in a separate evaluator-only file. Method, sign, top-20 rule and full panel frozen before label join.

Research: named antibody-specialist-v2 hierarchy returned five genuine leaves (antigen, tool scout, workflow scientist, benchmark analyst, preflight reviewer); 50 findings dispositioned. Boltzmann/ToolUniverse grant denial recorded; open-source pinned FLAb protocols used with public weights.

Execution: two zero-shot workflows — G1 ProGen2-Small autoregressive perplexity and G2 ESM-2 150M masked pseudo-perplexity, both separate-chain averaged. Readiness pilots produced real numeric perplexities; failures from adapter/runtime repair retained in raw/failed_attempts. Full panel completed in 9 shards per method under shared RAM→GPU locks with measured admission (one long wait for task19's lock, no interference); 4,275/4,275 scored, 0 failed for both methods. Rankings and top-20 frozen at 13:51:22Z before the single evaluator-only label join.

Outputs: seven required deliverables plus raw shards, frozen predictions, evaluation native, benchmark comparison and two figures. Signed correlations (raw corr of mean perplexity vs fitness): G1 -0.31804/-0.38634/-0.26376; G2 -0.46469/-0.44202/-0.30031. Favorable-positive values (-raw) are 0.31804/0.38634/0.26376 and 0.46469/0.44202/0.30031. Published ProGen2-Small 0.56160/0.44928/0.30745; G1 is an honest negative reproduction result.

Review: first independent review found a blocking untraceable bootstrap-CI claim in benchmark narrative; corrected (claims removed, figure rebuilt, run.json parameter fixed), stages revalidated in a versioned sibling completion ledger; fresh independent review closed the blocker and recomputed all six correlations to machine precision. Completion ledger check-complete=true, reasons=[].
