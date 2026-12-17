# Rivaroxaban vs PBS control, MTBLS15531

Samples: NC1–NC4 (4 controls) versus R01–R04 (4 treated); no other groups/QC in tests or model. Both ion modes jointly modeled. 3863 features tested (positive 2358; negative 1505); 386 significant (up 225; down 161).

Mapping: every 24 abundance column in each MAF maps by exact column name = Sample Name = MS Assay Name in the corresponding supplied assay-like table. NC1–NC4=PBS control; R01–R04=rivaroxaban; RB1–RB4=rivaroxaban+LCB; ABX-R1–ABX-R4=antibiotics+rivaroxaban; ABX-RB1–ABX-RB4=antibiotics+rivaroxaban+LCB; QC01–QC04=pooled QC. Sample-to-group labels are inferred from the study description/sample-collection protocol, not an available Factor Value column.

Methods/assumptions: the investigation-like text (locally named `a_MTBLS15531_LC-MS_positive_reverse-phase.txt`, study protocol line 110) explicitly says sum-normalized peak intensities followed by log10 transformation after 80%-presence, minimum-value imputation, and QC RSD ≤30% filtering. We treat both supplied MAF matrices as already processed on that log10 scale: do not normalize/log twice; no extra filtering or imputation (no missing values). Two-sided unpaired equal-variance Student t-tests on log10 data; BH FDR across both modes is reported but not used for calling. FC=log2(mean(10^log10-intensity)_R / mean(10^log10-intensity)_NC). Joint 1-predictive/1-orthogonal-component OPLS-DA (ropls 1.6.0; Pareto scaling), 7-fold CV, 200 label permutations, seed 15531; significance requires VIP>1 and nominal p<0.05.

Model: R2Y=0.9960; Q2=0.6740; permutation p(R2Y)=0.3800, p(Q2)=0.0250. These are exploratory with only four mice/group; VIP and t-tests use the same samples, not independent confirmation.

Top 10 significant features (sorted nominal p):
1. Dantrolene (C06939; negative, m/z 313.0573) — down, log2FC -1.85, p=0.000196, VIP=2.15
2. Bovinic acid (HMDB0003797; negative, m/z 315.2099) — down, log2FC -1.51, p=0.000239, VIP=1.94
3. Phe-Phe (HMDB0013302; positive, m/z 313.1547) — up, log2FC +1.89, p=0.000334, VIP=2.19
4. (1R,2S,4S,5S,9R,10S,13R,14S,16R)-5-(hydroxymethyl)-5,9,14-trimethy15-oxapentacyclo[11.3.1.01,10.04,9.014,16]heptadecan-2-ol (HMDB0036705; positive, m/z 321.2417) — down, log2FC -1.83, p=0.000432, VIP=2.12
5. Tyr-pro (HMDB0029113; negative, m/z 323.1254) — up, log2FC +3.87, p=0.000532, VIP=3.05
6. Avocadyne 1-acetate (HMDB0031048; positive, m/z 309.2417) — up, log2FC +1.78, p=0.000614, VIP=2.11
7. 4-(Methyloxy)-2,3,6a,9tetrahydrocyclopenta[c]furo[3',2':4,5]furo[2,3-h]chromene-1,11-dione (HMDB0006552; negative, m/z 311.0565) — down, log2FC -3.85, p=0.000671, VIP=3.09
8. Glu-Val (HMDB0028832; positive, m/z 247.129) — down, log2FC -2.01, p=0.000811, VIP=2.17
9. Salsolinol 1-carboxylate (HMDB0013068; positive, m/z 206.0844) — up, log2FC +2.11, p=0.000896, VIP=2.27
10. Eremopetasitenin A1 (HMDB0030899; positive, m/z 387.1794) — down, log2FC -0.92, p=0.000898, VIP=1.51

Problems/limitations: snapshot filenames do not reflect contents: `i_Investigation.txt` is the positive MAF, `a_*negative*.txt` is the negative MAF, `a_*positive*.txt` contains investigation/protocol text, `s_*.txt` is the positive-mode assay and `m_*.tsv` is the negative-mode assay. A true ISA sample sheet with Factor Value[Treatment] is absent. MAF intensities are processed rather than raw, preventing independent verification of normalization and QC filters. The requested ropls 1.6.2 was unavailable; nearest installable here is 1.6.0. One orthogonal component was prespecified because automatic component selection is unstable with n=8; small n and correlated/adduct features limit inference. Source annotations are putative; distinct ion-mode features are not deduplicated.
