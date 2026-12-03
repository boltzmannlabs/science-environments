from pathlib import Path
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
bm = ENV/"benchmark/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement"
cmp_file = bm/"comparison.md"
t = cmp_file.read_text()
add = """

## run_003_antibmpnn_e1matched (2026-11-24)

A third completed workflow evaluates the AntiBMPNN 40-candidate library (reused by scientific identity from terminal-Success job 6b001b888113790ff9a8b5d5) on a paper-exact E1 spine (mature 202-281) with full-side-chain complexes, a frozen Man5GlcNAc2-scale glycan proxy, Prodigy, 21/21 MD replicas (3 seeds x 1.0 ns GBn2 per arm) and MolProbity QC, against CTRL-REF (WT) and the Mut1 published control.

| Arm | Role | Contacts <=5 A | E1 contacts | H-bonds | Prodigy dG | rank-1 ipTM | AFM on-E1 models | MD max iRMSD | MD all <=5 A |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| CTRL-REF | reference | 838 | 35 | 5 | -17.2 | 0.30 | 5/5 | 5.86 A | no |
| CTRL-MUT1 | published control | 760 | 23 | 6 | -17.4 | 0.72 (off-E1) | 0/5 | 4.83 A | yes |
| G3BP-F1-02 | candidate | 628 | 18 | 4 | -16.2 | 0.28 | 0/5 | 4.10 A | yes |
| G3BP-F1-15 | candidate | 680 | 65 | 7 | -15.9 | 0.29 | 0/5 | 4.46 A | yes |
| G3BP-F1-33 | candidate | 634 | 61 | 5 | -17.0 | 0.32 | 0/5 | 6.95 A | no |
| G3BP-F1-34 | candidate | 640 | 57 | 4 | -15.8 | 0.31 | 2/5 | 3.37 A | yes |
| G3BP-F1-37 | candidate | 657 | 51 | 6 | -16.3 | 0.31 | 0/5 | 4.14 A | yes |

Observations (metric-specific; none is an affinity measurement): **G3BP-F1-34** has the lowest worst-replica iRMSD (3.37 A), highest contact persistence (0.644) and is the only candidate with on-E1/template de novo models (2/5 incl. rank-1). **CTRL-MUT1** keeps all replicas <=5 A and the most favorable Prodigy dG (-17.4), but its de novo mode is off-E1 (flagged, never pooled). Salt bridges are 0 on every arm - in this template pose VH D58 and antigen K169 (FL K187) are ~45 A apart, so the paper's L58D-K187 bridge is geometrically absent here (template-vs-study difference, disclosed). Glycan proxy: E1 dSASA 0.0 on every arm (core conformers >=16.9 A from E1); global per-site sums 188-192 A^2; 0 glycan-antibody clashes. MolProbity clashscores 0.16-0.99 (all acceptable). Humanness NOT COVERED (BioPhi unavailable); optional StaB-ddG tier dropped with reason (tool selects its own replacements).

Standing guards unchanged: in-house 1 ns boundary outcomes are protocol-incomparable to the paper's heated hMD selection; ipTM is confidence, not affinity; the glycan proxy is never numerically compared to 2.9/~1299 A^2. Full details: [run_003 results](../../../results/task_005_gal3bp_glycan_aware_interface_refinement/run_003_antibmpnn_e1matched/report.md).
"""
if "run_003" not in t:
    cmp_file.write_text(t + add)
    print("comparison.md updated with run_003 section")
else:
    print("already present")