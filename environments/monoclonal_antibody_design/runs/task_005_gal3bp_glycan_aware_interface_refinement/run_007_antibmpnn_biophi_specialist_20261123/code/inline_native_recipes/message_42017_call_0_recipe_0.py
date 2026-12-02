import json, subprocess
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
Root = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"

stage_map = {
 "p0-intake":"p0-intake","p0-numbering":"p0-intake","p0-controls":"p0-intake","p0-glycan":"p0-glycan","p0-conventions":"p0-intake","p0-toolcheck":"p0-intake",
 "ga-reuse-library":"ga-reuse-library","gb-generate":"ga-reuse-library",
 "e-s1-control":"e-s1-control","e-tc01-predict":"e-tc01-predict","e-tc02-chem":"e-tc02-chem","e-tc03-sasa":"e-tc03-sasa","e-tc04-md":"e-tc04-md",
 "e-tc05-prodigy":"e-tc05-prodigy","e-tc10-qc":"e-tc10-qc","e-seq-quality":"e-seq-quality","e-stabddg-optional":"e-stabddg-optional","e-benchmark-csv":"e-benchmark-csv","e-bundle":"e-benchmark-csv",
}
decisions = [
 ("AR-01-identity","incorporated","UniProt Q08380 identity authority; FL=mature+18 in numbering map"),
 ("AR-02-glycosites","incorporated","7 glycosites frozen; ER-04 corrected >=16.9A floor in glycan convention"),
 ("AR-03-e1-mapping","incorporated","E1 frozen paper-exact mature 202-281 (16 residues)"),
 ("AR-04-e2-numbering-conflict","incorporated","E2 endpoints blocked pending resolved mapping; no E2 computation vs 7.0 A^2"),
 ("AR-05-mut1","incorporated","CTRL-MUT1 = VH L58D + VL Y91D reconstructed labeled published-control, never ranked"),
 ("AR-06-pdb-coverage","incorporated","All antigen coordinates labeled predicted; experimental context only 1BY2/6GFB"),
 ("AR-07-study-template","incorporated","Reference complex labeled modeled; comparisons reference-anchored, not study reproduction"),
 ("AR-08-oligomer","incorporated","Monomeric antigen stated; oligomeric accessibility not assessed"),
 ("AR-09-convention-consistency","incorporated","Superseded E1approx 276-350 never reused; proxy per own convention"),
 ("AR-10-model-confidence","incorporated","E1-region pLDDT recorded; truncation flagged"),
 ("TS-001-generation-primary-antibmpnn","incorporated","AntiBMPNN primary; terminal-Success library job 6b001b888113790ff9a8b5d5 adopted by scientific identity, no duplicate submission"),
 ("TS-002-generation-secondary-igdesign-agcdr","incorporated","WF-B igdesign local route documented as fallback branch; WF-C not triggered"),
 ("TS-003-eval-multimer-ipsae-boltz2","incorporated","Multimer lane chosen for TC-01; off-E1 modes flagged never pooled"),
 ("TS-004-eval-energy-endpoints","incorporated","Prodigy local CLI; StaB-ddG optional with first-batch sign verification"),
 ("TS-005-eval-md-sampling","incorporated","Local OpenMM 3-seed protocol under shared lock; protocol-incomparability declared"),
 ("TS-006-glycan-sasa-gap","incorporated","freesasa + frozen proxy; never numerically compared to paper dSASA"),
 ("TS-007-sequence-quality-tools","incorporated","anarcii + local liabilities + Netsolp platform; same definitions all arms"),
 ("TS-008-interaction-counting-and-template-frame","incorporated","One frozen counting string; conventions never mixed in one table"),
 ("TS-009-canonical-catalog-crosscheck","incorporated","Exact job names re-confirmed against live boltzmann:tools (this session, ER-11 obligation)"),
 ("TS-010-tooluniverse-tier-unavailable","inapplicable","Tier-2 discovery not required: Boltzmann+local lanes cover the spine"),
 ("TS-011-missing-grants","incorporated","MAIN loaded live boltzmann:tools itself; limitation resolved MAIN-side"),
 ("TS-012-coverage-list-pending","incorporated","Analyst coverage TC-01..TC-11 adopted"),
 ("TS-013-tc01-complex-prediction","incorporated","Fresh TC-01 arms; E1 retention verified; off-E1 flagged"),
 ("TS-014-tc02-interface-chemistry","incorporated","Full side chains via identical PDBFixer rebuild for all arms; counting string per row"),
 ("TS-015-tc03-sasa-glycan-proxy","incorporated","Man5GlcNAc2-scale conformers regenerated on mature reference; identical set all arms"),
 ("TS-016-tc04-md-sampling","incorporated","3 seeds/arm, per-snapshot iRMSD + persistence arrays, shared lock, bounded"),
 ("TS-017-tc05-prodigy-dg","incorporated","Prodigy on identical structure set, version recorded"),
 ("TS-018-tc06-numbering-mask-verification","incorporated","anarcii IMGT; 0-framework-edit assertion on built complexes"),
 ("TS-019-tc07-humanness-uncovered","incorporated","BioPhi env broken (verified this session); EP-SEQ-04 recorded as labeled non-coverage unless a working scanner is found; germline identity never substituted"),
 ("TS-020-tc08-developability-scanner","incorporated","Frozen scanner set all arms, heuristic labels"),
 ("TS-021-tc09-stability-ddg-optional","incorporated","Optional tier; if elected all arms + sign verification"),
 ("TS-022-tc10-qc-molprobity-new","incorporated","Mol_Probity measurement_only + local <2A clash gate + model-agreement matrices"),
 ("TS-023-tc11-landscape-uncovered","incorporated","GaMD absent; EP-CON-02 populations-only fallback"),
 ("BA-01","incorporated","Nine published anchors carried verbatim source_reported"),
 ("BA-02","incorporated","EP-* endpoint table adopted as completion contract"),
 ("BA-03","incorporated","CTRL-S1 fresh (e-s1-control stage); identical spine; mid-run change invalidates"),
 ("BA-04","incorporated","TC coverage adopted"),
 ("BA-05","incorporated","benchmark_comparison.csv 13-column contract"),
 ("BA-06","incorporated","Reuse verdicts; E1approx values never pooled"),
 ("BA-07","incorporated","Per-sample retention mandatory; no single-model shortlist"),
 ("BA-08","incorporated","Do-not-compare list frozen into tables"),
 ("WS-01-portfolio-distinct-workflows","incorporated","WF-A executed; WF-B fallback documented; WF-C not triggered (no generation failure)"),
 ("WS-02-matched-evaluation-spine","incorporated","Single spine; gates frozen before outcomes"),
 ("WS-03-glycan-and-constraint-preservation","incorporated","Constraints verbatim in conventions + bundle"),
 ("WS-04-primary-and-fallbacks","incorporated","WF-A primary; fallback triggers documented"),
 ("WS-05-resource-plan","incorporated","Lock discipline; E75 requeue; never terminate siblings"),
 ("WS-06-non-coverage-and-open-decisions","incorporated","Defaults adopted at P0 freeze"),
 ("WS-07-reuse-boundaries","incorporated","Reuse provenance recorded per value"),
 ("ER-01-record-integrity","incorporated","Leaf records verified; analyst receipt sa-1-c4a5e0e0"),
 ("ER-02-overall-verdict","incorporated","ACCEPT-WITH-CAVEATS; execution under stated defaults"),
 ("ER-03-e1-mapping-verified","incorporated","E1 freeze verified"),
 ("ER-04-glycan-distance-floor-correction","incorporated","Floor >=16.9 A heavy-atom wording in glycan convention"),
 ("ER-05-e1-span-wording","incorporated","Report wording: endpoint 28.4 A; max span 32.8 A"),
 ("ER-06-glycosites-verified","incorporated","7-site list adopted"),
 ("ER-07-mut1-and-e2-verified","incorporated","Mut1 construct + E2 block"),
 ("ER-08-reuse-verdicts-verified","incorporated","Hashes re-verified at P0 intake"),
 ("ER-09-antibmpnn-receipt-verified","incorporated","Library reuse provenance documented"),
 ("ER-10-afm-truncation-and-mut1-mode-verified","incorporated","E1 retention re-verified; off-E1 flagged"),
 ("ER-11-tool-claims-verified","incorporated","Live boltzmann:tools loaded; contracts confirmed this session"),
 ("ER-12-cited-metrics-verified","incorporated","Citations trusted"),
 ("ER-13-cross-worker-consistency","incorporated","numbering_map single authority"),
 ("ER-14-constraint-preservation","incorporated","Constraints preserved through execution"),
 ("ER-15-path-spelling-anomaly","incorporated","Checksums canonical; sciece root used"),
 ("ER-16-run-id-and-lock-status","incorporated","run_003_antibmpnn_e1matched confirmed free; lock at first GPU stage"),
 ("ER-17-leaf-digests","incorporated","Digests used for consolidation"),
]
fail = {}
for fid, dec, reason in decisions:
    cmd = [Py, Ledger, "--root", Root, "decide", "--finding-id", fid, "--decision", dec, "--reason", reason]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        fail[fid] = (r.stdout + r.stderr).strip()[:200]
print("decisions:", len(decisions), "failed:", len(fail))
print(json.dumps(fail, indent=1)[:1500])