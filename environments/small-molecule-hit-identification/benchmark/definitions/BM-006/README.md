# BM-006 — SARS-CoV-2 NSP13 Helicase Virtual Screening Benchmark

- **Reference Publication:** Castañeda-Leautaud et al., *"Discovery of Tetrahydroisoquinoline-Based SARS-CoV-2 Helicase Inhibitors with Iterative, Deep Learning-Enhanced Virtual Screening"*, *Journal of Chemical Information and Modeling* (2026), DOI: `10.1021/acs.jcim.5c02059`.
- **Target:** SARS-CoV-2 nsp13 helicase (`P0DTD1`, PDB `5RMC`).
- **Paper Workflow:** Iterative DL-enhanced virtual screening of 1,303,961 Enamine+ChemBridge compounds + Glide SP/XP docking + AMBER MD (backbone RMSD ~3.0 Å) + MM/GBSA rescoring.
- **Comparison Scope:** Runs screening small fragment subsets without MD/MM-GBSA are not paper-equivalent to the 1.3M-compound + AMBER MD/MM-GBSA reference study and are evaluated strictly within their disclosed computational scope.
