import json, subprocess
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
Root = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
# stage assignments per finding (frozen stage ids)
S = {
 "AR-01-identity":["p0-intake"],"AR-02-glycosites":["p0-glycan","e-tc03-sasa"],"AR-03-e1-mapping":["p0-intake"],"AR-04-e2-numbering-conflict":["e-benchmark-csv"],
 "AR-05-mut1":["p0-intake"],"AR-06-pdb-coverage":["p0-intake","e-benchmark-csv"],"AR-07-study-template":["e-benchmark-csv"],"AR-08-oligomer":["e-benchmark-csv"],
 "AR-09-convention-consistency":["e-tc03-sasa","e-benchmark-csv"],"AR-10-model-confidence":["p0-intake","e-benchmark-csv"],
 "TS-001-generation-primary-antibmpnn":["ga-reuse-library"],"TS-002-generation-secondary-igdesign-agcdr":["ga-reuse-library"],"TS-003-eval-multimer-ipsae-boltz2":["e-s1-control","e-tc01-predict"],
 "TS-004-eval-energy-endpoints":["e-tc05-prodigy","e-stabddg-optional"],"TS-005-eval-md-sampling":["e-tc04-md"],"TS-006-glycan-sasa-gap":["e-tc03-sasa"],
 "TS-007-sequence-quality-tools":["e-seq-quality"],"TS-008-interaction-counting-and-template-frame":["e-tc02-chem","e-benchmark-csv"],"TS-009-canonical-catalog-crosscheck":["p0-intake"],
 "TS-010-tooluniverse-tier-unavailable":[],"TS-011-missing-grants":["p0-intake"],"TS-012-coverage-list-pending":["p0-intake"],"TS-013-tc01-complex-prediction":["e-tc01-predict"],
 "TS-014-tc02-interface-chemistry":["e-tc02-chem","e-build-arms"],"TS-015-tc03-sasa-glycan-proxy":["p0-glycan","e-tc03-sasa"],"TS-016-tc04-md-sampling":["e-tc04-md"],
 "TS-017-tc05-prodigy-dg":["e-tc05-prodigy"],"TS-018-tc06-numbering-mask-verification":["e-seq-quality"],"TS-019-tc07-humanness-uncovered":["e-seq-quality"],
 "TS-020-tc08-developability-scanner":["e-seq-quality"],"TS-021-tc09-stability-ddg-optional":["e-stabddg-optional"],"TS-022-tc10-qc-molprobity-new":["e-tc10-qc"],
 "TS-023-tc11-landscape-uncovered":["e-benchmark-csv"],
 "BA-01":["e-benchmark-csv"],"BA-02":["p0-intake"],"BA-03":["e-s1-control"],"BA-04":["p0-intake"],"BA-05":["e-benchmark-csv"],"BA-06":["ga-reuse-library","e-benchmark-csv"],
 "BA-07":["e-tc04-md","e-benchmark-csv"],"BA-08":["e-benchmark-csv"],
 "WS-01-portfolio-distinct-workflows":["p0-intake"],"WS-02-matched-evaluation-spine":["e-tc01-predict"],"WS-03-glycan-and-constraint-preservation":["e-benchmark-csv"],"WS-04-primary-and-fallbacks":["ga-reuse-library"],
 "WS-05-resource-plan":["e-tc04-md"],"WS-06-non-coverage-and-open-decisions":["p0-glycan","p0-intake"],"WS-07-reuse-boundaries":["ga-reuse-library","p0-intake"],
 "ER-01-record-integrity":["p0-intake"],"ER-02-overall-verdict":["p0-intake"],"ER-03-e1-mapping-verified":["p0-intake"],"ER-04-glycan-distance-floor-correction":["p0-glycan"],
 "ER-05-e1-span-wording":["e-benchmark-csv"],"ER-06-glycosites-verified":["p0-glycan"],"ER-07-mut1-and-e2-verified":["p0-intake"],"ER-08-reuse-verdicts-verified":["p0-intake"],
 "ER-09-antibmpnn-receipt-verified":["ga-reuse-library"],"ER-10-afm-truncation-and-mut1-mode-verified":["e-tc01-predict"],"ER-11-tool-claims-verified":["p0-intake"],
 "ER-12-cited-metrics-verified":["p0-intake"],"ER-13-cross-worker-consistency":["p0-intake"],"ER-14-constraint-preservation":["e-benchmark-csv"],"ER-15-path-spelling-anomaly":["p0-intake"],
 "ER-16-run-id-and-lock-status":["p0-intake"],"ER-17-leaf-digests":["p0-intake"],
}
reasons = {
 "AR-01-identity":"UniProt Q08380 identity authority; FL=mature+18 in numbering map","AR-02-glycosites":"7 glycosites frozen; ER-04 corrected >=16.9A floor in glycan convention",
 "AR-03-e1-mapping":"E1 frozen paper-exact mature 202-281 (16 residues)","AR-04-e2-numbering-conflict":"E2 endpoints blocked pending resolved mapping",
 "AR-05-mut1":"CTRL-MUT1 = VH L58D + VL Y91D labeled published-control, never ranked","AR-06-pdb-coverage":"All antigen coordinates labeled predicted",
 "AR-07-study-template":"Reference complex labeled modeled; reference-anchored comparisons","AR-08-oligomer":"Monomeric antigen stated; oligomeric accessibility not assessed",
 "AR-09-convention-consistency":"Superseded E1approx never reused","AR-10-model-confidence":"E1 pLDDT recorded; truncation flagged",
 "TS-001-generation-primary-antibmpnn":"AntiBMPNN primary; terminal-Success library job adopted by scientific identity, no duplicate submission",
 "TS-002-generation-secondary-igdesign-agcdr":"WF-B igdesign local route as documented fallback","TS-003-eval-multimer-ipsae-boltz2":"Multimer lane for TC-01; off-E1 modes flagged",
 "TS-004-eval-energy-endpoints":"Prodigy local; StaB-ddG optional with sign verification","TS-005-eval-md-sampling":"Local OpenMM 3-seed under shared lock; non-comparability declared",
 "TS-006-glycan-sasa-gap":"freesasa + frozen proxy; never compared numerically to paper dSASA","TS-007-sequence-quality-tools":"anarcii + liabilities + Netsolp; same definitions all arms",
 "TS-008-interaction-counting-and-template-frame":"One frozen counting string","TS-009-canonical-catalog-crosscheck":"Job names re-confirmed against live boltzmann:tools",
 "TS-010-tooluniverse-tier-unavailable":"Tier-2 discovery not required: Boltzmann+local lanes cover the spine","TS-011-missing-grants":"MAIN loaded live boltzmann:tools; resolved MAIN-side",
 "TS-012-coverage-list-pending":"TC-01..TC-11 adopted","TS-013-tc01-complex-prediction":"Fresh TC-01 arms; E1 retention verified",
 "TS-014-tc02-interface-chemistry":"Full side chains via identical PDBFixer rebuild","TS-015-tc03-sasa-glycan-proxy":"Man5GlcNAc2-scale conformers regenerated on mature reference",
 "TS-016-tc04-md-sampling":"3 seeds/arm; per-snapshot arrays; shared lock","TS-017-tc05-prodigy-dg":"Prodigy on identical structure set","TS-018-tc06-numbering-mask-verification":"anarcii IMGT; 0-edit assertion on built complexes",
 "TS-019-tc07-humanness-uncovered":"BioPhi env verified broken; EP-SEQ-04 labeled non-coverage; germline identity never substituted","TS-020-tc08-developability-scanner":"Frozen scanner set all arms",
 "TS-021-tc09-stability-ddg-optional":"Optional tier; all arms + sign verification if elected","TS-022-tc10-qc-molprobity-new":"Mol_Probity + local clash gate + matrices",
 "TS-023-tc11-landscape-uncovered":"GaMD absent; populations-only fallback","BA-01":"Nine anchors verbatim source_reported","BA-02":"EP-* endpoint table adopted",
 "BA-03":"CTRL-S1 fresh; identical spine","BA-04":"TC coverage adopted","BA-05":"13-column contract","BA-06":"Reuse verdicts; E1approx never pooled","BA-07":"Per-sample retention mandatory",
 "BA-08":"Do-not-compare list frozen","WS-01-portfolio-distinct-workflows":"WF-A executed; WF-B fallback documented","WS-02-matched-evaluation-spine":"Single spine; gates frozen before outcomes",
 "WS-03-glycan-and-constraint-preservation":"Constraints verbatim","WS-04-primary-and-fallbacks":"WF-A primary; fallback triggers documented","WS-05-resource-plan":"Lock discipline; E75 requeue",
 "WS-06-non-coverage-and-open-decisions":"Defaults adopted at P0 freeze","WS-07-reuse-boundaries":"Reuse provenance recorded","ER-01-record-integrity":"Leaf records verified",
 "ER-02-overall-verdict":"ACCEPT-WITH-CAVEATS; execution under defaults","ER-03-e1-mapping-verified":"E1 freeze verified","ER-04-glycan-distance-floor-correction":">=16.9 A heavy-atom wording",
 "ER-05-e1-span-wording":"Endpoint 28.4 A; max span 32.8 A","ER-06-glycosites-verified":"7-site list adopted","ER-07-mut1-and-e2-verified":"Mut1 + E2 block",
 "ER-08-reuse-verdicts-verified":"Hashes re-verified at P0","ER-09-antibmpnn-receipt-verified":"Library reuse provenance","ER-10-afm-truncation-and-mut1-mode-verified":"E1 retention re-verified; off-E1 flagged",
 "ER-11-tool-claims-verified":"Live boltzmann:tools confirmed","ER-12-cited-metrics-verified":"Citations trusted","ER-13-cross-worker-consistency":"numbering_map single authority",
 "ER-14-constraint-preservation":"Constraints preserved","ER-15-path-spelling-anomaly":"sciece root used; checksums canonical","ER-16-run-id-and-lock-status":"run_003 free; lock at first GPU stage",
 "ER-17-leaf-digests":"Digests used for consolidation",
}
fail = {}
for fid, stages in S.items():
    dec = "inapplicable" if fid == "TS-010-tooluniverse-tier-unavailable" else "incorporated"
    cmd = [Py, Ledger, "--root", Root, "decide", "--finding-id", fid, "--decision", dec, "--reason", reasons[fid]]
    for st in stages: cmd += ["--stages", st]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0: fail[fid] = (r.stdout + r.stderr).strip()[:200]
print("decided:", len(S), "failed:", len(fail)); print(json.dumps(fail, indent=1)[:1200])