import json, subprocess
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
Root = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"

# finding_id -> (decision, reason, stages)
D = {
 # antigen researcher
 "AR-01-identity": ("incorporated", "UniProt Q08380 identity/numbering authority; FL=mature+18 kept in numbering map", ["p0-intake","p0-numbering"]),
 "AR-02-glycosites": ("incorporated", "7 glycosites frozen; ER-04 corrected >=16.9A floor folded into glycan convention", ["p0-glycan","e-tc03-sasa"]),
 "AR-03-e1-mapping": ("incorporated", "E1 frozen paper-exact mature 202-281 (16 residues) as sole E1 authority", ["p0-numbering"]),
 "AR-04-e2-numbering-conflict": ("incorporated", "E2 endpoints blocked: no E2 computation vs 7.0 A^2 until mapping resolved", ["e-benchmark-csv"]),
 "AR-05-mut1": ("incorporated", "CTRL-MUT1 = VH L58D + VL Y91D reconstructed labeled published-control, never ranked", ["p0-controls"]),
 "AR-06-pdb-coverage": ("incorporated", "All antigen coordinates labeled predicted; 6GFB/1BY2 experimental context only", ["p0-intake","e-bundle"]),
 "AR-07-study-template": ("incorporated", "Reference complex labeled modeled; comparisons reference-anchored, not study reproduction", ["e-benchmark-csv","e-bundle"]),
 "AR-08-oligomer": ("incorporated", "Monomeric antigen stated; oligomeric accessibility not assessed in metrics.json", ["e-bundle"]),
 "AR-09-convention-consistency": ("incorporated", "Superseded E1approx 276-350 never reused; proxy convention labeled per own convention", ["e-tc03-sasa","e-benchmark-csv"]),
 "AR-10-model-confidence": ("incorporated", "E1-region pLDDT (min 81.8/mean 92.0) recorded; truncation flagged", ["p0-intake","e-bundle"]),
 # tool scout
 "TS-001-generation-primary-antibmpnn": ("incorporated", "AntiBMPNN primary; prior terminal-Success 40-candidate job reused by scientific identity (same input hash/masks/tool) instead of duplicate submission", ["ga-reuse-library"]),
 "TS-002-generation-secondary-igdesign-agcdr": ("incorporated", "igdesign local route = WF-B branch; agcdr_diff conditional only", ["gb-generate"]),
 "TS-003-eval-multimer-ipsae-boltz2": ("incorporated", "Multimer + Boltz2 lanes verified; off-E1 modes flagged never pooled", ["e-s1-control","e-tc01-predict"]),
 "TS-004-eval-energy-endpoints": ("incorporated", "Prodigy local CLI + optional StaB-ddG with first-batch sign verification", ["e-tc05-prodigy","e-stabddg-optional"]),
 "TS-005-eval-md-sampling": ("incorporated", "Local OpenMM 3-seed protocol under shared GPU lock; protocol-incomparability declared", ["e-tc04-md"]),
 "TS-006-glycan-sasa-gap": ("incorporated", "freesasa + frozen proxy convention; no numeric comparison to paper dSASA", ["e-tc03-sasa"]),
 "TS-007-sequence-quality-tools": ("incorporated", "Antibody_Numbering/abnumber + Netsolp/local liabilities, same definitions all arms", ["e-seq-quality"]),
 "TS-008-interaction-counting-and-template-frame": ("incorporated", "One frozen counting string per artifact; conventions never mixed in one table", ["e-tc02-chem","e-benchmark-csv"]),
 "TS-009-canonical-catalog-crosscheck": ("incorporated", "Exact job names re-confirmed against live boltzmann:tools before submission", ["p0-toolcheck"]),
 "TS-010-tooluniverse-tier-unavailable": ("inapplicable", "Tier-2 discovery not required: Boltzmann+local lanes cover the spine; humanness candidate implementation found locally (rl_biophi env) pending verification", []),
 "TS-011-missing-grants": ("incorporated", "MAIN loads its own live boltzmann:tools module; scout limitation resolved MAIN-side", ["p0-toolcheck"]),
 "TS-012-coverage-list-pending": ("incorporated", "Analyst coverage reconciled TC-01..TC-11; adopted", ["p0-conventions"]),
 "TS-013-tc01-complex-prediction": ("incorporated", "TC-01 spine: fresh reference/control arms, identical predictor, E1 retention verified, off-E1 flagged", ["e-tc01-predict"]),
 "TS-014-tc02-interface-chemistry": ("incorporated", "EP-INT source frozen to predictor-model full side chains; counting string per row", ["p0-conventions","e-tc02-chem"]),
 "TS-015-tc03-sasa-glycan-proxy": ("incorporated", "Conformer set frozen at Man5GlcNAc2 scale (regenerated) with documented fallback; identical set all arms", ["p0-glycan","e-tc03-sasa"]),
 "TS-016-tc04-md-sampling": ("incorporated", ">=3 seeds/arm, per-snapshot iRMSD + persistence arrays, shared lock, bounded replicas", ["e-tc04-md"]),
 "TS-017-tc05-prodigy-dg": ("incorporated", "Prodigy same structure set as TC-02, version recorded", ["e-tc05-prodigy"]),
 "TS-018-tc06-numbering-mask-verification": ("incorporated", "One caller/dataset/mask; 0-framework-edit assertion on built complexes", ["e-seq-quality"]),
 "TS-019-tc07-humanness-uncovered": ("incorporated", "Humanness gap: verify local rl_biophi env as OASis-class scanner; if unusable, labeled non-coverage (germline identity never substituted)", ["e-seq-quality"]),
 "TS-020-tc08-developability-scanner": ("incorporated", "Frozen scanner set all arms, heuristic labels", ["e-seq-quality"]),
 "TS-021-tc09-stability-ddg-optional": ("incorporated", "Optional tier; if elected, all arms + first-batch sign verification", ["e-stabddg-optional"]),
 "TS-022-tc10-qc-molprobity-new": ("incorporated", "Mol_Probity measurement_only + local <2A clash gate + iRMSD matrices", ["e-tc10-qc"]),
 "TS-023-tc11-landscape-uncovered": ("incorporated", "GaMD absent; EP-CON-02 populations-only fallback, never free-energy claim", ["e-benchmark-csv"]),
 # benchmark analyst
 "BA-01": ("incorporated", "Nine published anchors carried verbatim source_reported, never edited", ["e-benchmark-csv"]),
 "BA-02": ("incorporated", "Endpoint table adopted as completion contract (EP-* IDs)", ["p0-conventions"]),
 "BA-03": ("incorporated", "CTRL-S1 fresh + identical spine; mid-run predictor change invalidates deltas", ["e-s1-control"]),
 "BA-04": ("incorporated", "Coverage list TC-01..TC-11 adopted", ["p0-conventions"]),
 "BA-05": ("incorporated", "benchmark_comparison.csv built to frozen 13-column contract", ["e-benchmark-csv"]),
 "BA-06": ("incorporated", "Reuse verdicts adopted; E1approx-window values never pooled with E1 rows", ["ga-reuse-library","e-benchmark-csv"]),
 "BA-07": ("incorporated", "Per-sample retention mandatory; no single-model shortlist", ["e-tc04-md","e-bundle"]),
 "BA-08": ("incorporated", "Do-not-compare list frozen into every comparison table", ["e-benchmark-csv"]),
 # workflow scientist
 "WS-01-portfolio-distinct-workflows": ("incorporated", "WF-A executed this run; WF-B bounded branch; WF-C not triggered (no generation failure)", ["p0-conventions"]),
 "WS-02-matched-evaluation-spine": ("incorporated", "Single spine T5-E-01..12 with frozen gates before outcome inspection", ["e-tc01-predict"]),
 "WS-03-glycan-and-constraint-preservation": ("incorporated", "Constraints verbatim in conventions + bundle", ["p0-conventions","e-bundle"]),
 "WS-04-primary-and-fallbacks": ("incorporated", "WF-A primary with documented fallback triggers", ["ga-reuse-library"]),
 "WS-05-resource-plan": ("incorporated", "Lock discipline: check resources, bounded stages, E75 requeue", ["e-tc04-md","gb-generate"]),
 "WS-06-non-coverage-and-open-decisions": ("incorporated", "Defaults adopted: predictor-model EP-INT source, Man5 conformers, TC-07 verify-or-label", ["p0-glycan","p0-conventions"]),
 "WS-07-reuse-boundaries": ("incorporated", "Reuse provenance recorded per value; hashes re-verified at adoption", ["ga-reuse-library","p0-intake"]),
 # evidence reviewer
 "ER-01-record-integrity": ("incorporated", "Leaf records verified; analyst receipt sa-1-c4a5e0e0 used for consolidation", []),
 "ER-02-overall-verdict": ("incorporated", "ACCEPT-WITH-CAVEATS research verdict; execution proceeds under stated defaults", ["p0-conventions"]),
 "ER-03-e1-mapping-verified": ("incorporated", "E1 freeze verified end-to-end", ["p0-numbering"]),
 "ER-04-glycan-distance-floor-correction": ("incorporated", "Floor wording corrected to >=16.9 A min heavy-atom (>=17.2 A to CA) in glycan_convention.json", ["p0-glycan"]),
 "ER-05-e1-span-wording": ("incorporated", "Report wording: endpoint distance 28.4 A; max pairwise CA span 32.8 A", ["e-bundle"]),
 "ER-06-glycosites-verified": ("incorporated", "7-site list adopted unchanged", ["p0-glycan"]),
 "ER-07-mut1-and-e2-verified": ("incorporated", "Mut1 construct + E2 block adopted", ["p0-controls"]),
 "ER-08-reuse-verdicts-verified": ("incorporated", "Hashes re-verified at P0 intake", ["p0-intake"]),
 "ER-09-antibmpnn-receipt-verified": ("incorporated", "Reuse of job 6b001b888113790ff9a8b5d5 documented with provenance", ["ga-reuse-library"]),
 "ER-10-afm-truncation-and-mut1-mode-verified": ("incorporated", "E1 retention re-verified on returned models; off-E1 modes flagged", ["e-tc01-predict"]),
 "ER-11-tool-claims-verified": ("incorporated", "Live boltzmann:tools re-confirmation before first submission", ["p0-toolcheck"]),
 "ER-12-cited-metrics-verified": ("incorporated", "Citations trusted as accurately transcribed", []),
 "ER-13-cross-worker-consistency": ("incorporated", "numbering_map.json single authority", ["p0-numbering"]),
 "ER-14-constraint-preservation": ("incorporated", "Constraints preserved through execution", ["e-bundle"]),
 "ER-15-path-spelling-anomaly": ("incorporated", "Checksums canonical; paths resolved against new_agent_scienece_env root", ["p0-intake"]),
 "ER-16-run-id-and-lock-status": ("incorporated", "run_003_antibmpnn_e1matched confirmed free; lock created at first GPU stage", ["p0-intake"]),
 "ER-17-leaf-digests": ("incorporated", "ER-17 digests used as consolidated child digests", []),
}

results = {}
for fid, (dec, reason, stages) in D.items():
    cmd = [Py, Ledger, "--root", Root, "decide", "--finding-id", fid, "--decision", dec, "--reason", reason]
    for s in stages:
        cmd += ["--stages", s]
    r = subprocess.run(cmd, capture_output=True, text=True)
    results[fid] = (r.returncode, (r.stdout or r.stderr).strip()[:120])
bad = {k: v for k, v in results.items() if v[0] != 0}
print("total:", len(results), "failed:", len(bad))
print(json.dumps(bad, indent=1)[:2000])