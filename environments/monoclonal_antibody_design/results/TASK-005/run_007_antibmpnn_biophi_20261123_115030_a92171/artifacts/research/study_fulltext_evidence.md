# Study full-text evidence — retrieved 2026-11-20 via search-index extraction

Source PDF: https://repositorio.usp.br/directbitstream/383020dc-ab48-4ab6-9bf9-81898eee73c7/3292201.pdf
DOI: 10.1016/j.compbiomed.2026.111550 (CC-BY 4.0, Elsevier; PubMed 41690254; not in PMC)
Retrieval: USP host unreachable by direct curl (timeout); ScienceDirect captcha-walled; text recovered through
web search-index snippets of the same PDF (multiple independent query retrievals, consistent across hits).

## Resolved gaps (previously NEEDS_INPUT)

### E1 epitope residue list (paper-reported numbering, standardized to reference PDB)
E1 (BACK domain, glycan-free): Thr220, Phe227, Asp254, Ser256, Phe257, Met259, Pro260, Tyr264, Gln292-Val299.
E2 (context only): Trp258, Leu265, Ala292, Leu294, Glu295, Leu297, Cys298, Leu302, Ser330-Glu337.
Global glycan ΔSASA ~1299 A^2; E1 ΔSASA 2.9 A^2; E2 ΔSASA 7.0 A^2.
NOTE: paper numbering convention (full-length vs mature) still to be pinned against the local AF-Q08380
construct before epitope mapping is used; the interaction-analysis section states numbering was
"standardized to match the reference PDB".

### Mut1 definition (published control, NOT a new design)
Mut1 = BDBV-43 + two point mutations from Ab-SELDON mutagenesis module: **L58D in CDR-H2** and **Y91D in CDR-L3**.
- L58D established a persistent salt bridge with antigen Lys187 (50% of sampled conformations).
- Y91D (CDR-L3) introduced no novel stable interactions; light chain retained persistent contacts.
- Mut1 OASis percentile/identity comparable to native BDBV-43 (humanness preserved).
- 161 (native) -> 165 (Mut1) unique interactions; ~67% hydrogen-bond share; no hMD replica >5 A iRMSD.
Position numbering in the interaction text follows the antibody analysis scheme (CDR-L2 Arg54, CDR-L3
Tyr92, CDR-H3 Tyr101/Ile103/Arg106/Trp109 style positions); paper states IMGT CDR definitions for BioPhi.
Mapping to local BDBV-43 construct must be verified (expected WT residues L at H58 and Y at L91 under the
matching scheme) before use.

## Published key contact pairs (antibody-antigen, GaMD/PLIP analysis, 3x200ns replicas)
- CDR-L2 Arg54 - Glu338 (preserved native pair; also Arg54-Asp302 H-bond 83% / salt bridge 79%)
- Ser76 - Glu337 (preserved native pair)
- L58D - Lys187 salt bridge (50% prevalence)
- CDR-L3 Tyr92 - Arg105 H-bond 55% / pi-cation 49%
- CDR-H3 Ile103 - Lys229 38%; Arg106 - Ala233 75%; Trp109 - Ala269 34%

## Methods anchors (for matched-comparison framing)
- Docking: HADDOCK, site-directed; top 250 water-refined; REF15 ranking; dHADDOCK <= 15 criterion.
- hMD (AMBER24): FF14SB / TIP3P / GLYCAM06; PDB2PQR pH 6.8; 12 A octahedral box; 0.15 M; HMR 4 fs;
  310 K 30 ns -> 330 K 12.5 ns -> 360 K 12.5 ns -> 390 K 15 ns (Radom protocol); 3 replicas; iRMSD 5 A
  cutoff; interface residues = within 8 A of partner.
- Engineering: Ab-SELDON mutagenesis module only (repurposed scaffolds); RAbD seq_design_cdrs (5 designs/run,
  100 outer cycles, no Pro/Cys); BioPhi humanness, IMGT CDR definition, OASis relaxed >= 10%.
- GaMD: 400 ps equil + 400 ps collection + 3.6 ns GaMD equil + 3x200 ns dual-boost production; sigma0P/sigma0D
  6 kcal/mol; PLIP 3.12; 100 snapshots/replica (frames every 400 steps).
- BDBV-43 context: Zernike search over AbSet (cutoff 2.5) -> 6B3S, 6VGR, 7KEW, 7UVO, 8EPA; filtered to 7KEW
  (human, kappa, no gaps). Scaffold is computational starting point; not an experimentally established Gal-3BP binder.
