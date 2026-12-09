# TASK-002 inventory — TNF-α × IL-6R tandem scFv architectures

## Source
Heravi et al. 2025, Appl Microbiol Biotechnol 109, 217. DOI 10.1007/s00253-025-13596-x
Reference: Fig. 3 + Supplementary Table S6 (benchmark/definitions/TASK-002.../reference.md).

## Architecture space (from the paper's Fig. 1)
- 2 intra-scFv linker types between VL and VH: (G4S)3 or (G2S)4
- 2 histidine-tag positions (N-terminal or C-terminal on the overall construct)
- 2 VH/VL orders within each scFv
=> 2 x 2 x 2 = 8 architectures (Codes #1–#8 in the paper).
- Inter-scFv linker between the two scFvs: G4S (constant, all eight).
- Two scFv arms: Ada-scFv (anti-TNF-α, adalimumab-derived) and Toci-scFv (anti-IL-6R, tocilizumab-derived).

## Parental variable domains (from reference structures)
- TNF-α / adalimumab: chain A of 3WD5 (TNF-α, 151 residues of the 157-residue sequence under note: the 3WD5 TNF-α entity is 157 residues), adalimumab IgG chains L (213 aa: VL ~107) and H (219 aa: VH ~114).
  - TNF-α protein sequence (3WD5 chain A, entity 1):
    VRSSSRTPSDKPVAHVVANPQAEGQLQWLNDRANALLANGVELRDNQLVVPSEGLYLIYSQVLFKGQGCPSTHVLLTHTISRIAVSYQTKVNLLSAIKSPCQRETPEGAEAKPWYEPIYLGGVFQLEKGDRLSAEINRPDYLDFAESGQVYFGIIAL (157 aa)
  - Adalimumab VL (3WD5 chain L, entity 2, Leu 213 aa total):
    DIQMTQSPSSLSASVGDRVTITCRASQGIRNYLAWYQQKPGKAPKLLIYAASTLQSGVPSRFSGSGSGTDFTLTISSLQPEDVATYYCQRYNRAPYTFGQGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYPREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGE (213 aa: full IgG light chain)
  - Adalimumab VH (3WD5 chain H, entity 3, heavy 219 aa):
    EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSAITWNSGHIDYADSVEGRFTISRDNAKNSLYLDMNSLRAEDTAVYYCAKVSYLSTASSLDYWGQGTLVTVSSASTKGPSVFPLAPSSKSTSGGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKI (219 aa: full IgG heavy chain)
- IL-6R / tocilizumab: 8J6F (CDA: 226-aa heavy Fv-structured chain + 214-aa light chain) and 1N26 (IL-6R extracellular 325 aa, N-terminally truncated vs 8J6F which has an extra MLAVGCALLAALLAAPGAALAPR... signal/propeptide segment).
  - Tocilizumab VH (8J6F entity 1, chain H, 226 aa):
    QVQLQESGPGLVRPSQTLSLTCTVSGYSITSDHAWSWVRQPPGRGLEWIGYISYSGITTYNPSLKSRVTMLRDTSKNQFSLRLSSVTAADTAVYYCARSLARTTAMDYWGQGSLVTVSSASTKGPSVFPLAPSSKSTSGGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEPKSCDKTH (226 aa)
  - Tocilizumab VL (8J6F entity 2, chain L, 214 aa):
    DIQMTQSPSSLSASVGDRVTITCRASQDISSYLNWYQQKPGKAPKLLIYYTSRLHSGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQGNTLPYTFGQGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYPREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGEC (214 aa)
  - IL-6R (8J6F entity 3, chain I, 365 aa incl signal sequence; 1N26 IL-6R 325 aa, N-terminally less processed):
    MLAVGCALLAALLAAPGAALAPRRCPAQEVARGVLTSLPGDSVTLTCPGVEPEDNATVHWVLRKPAAGSHPSRWAGMGRRLLLRSVQLHDSGNYSCYRAGRPAGTVHLLVDVPPEEPQLSCFRKSPLSNVVCEWGPRSTPSLTTKAVLLVRKFQNSPAEDFQEPCQYSQESQKFSCQLAVPEGDSSFYIVSMCVASSVGSKFSKTQTFQGCGILQPDPPANITVTAVARNPRWLSVTWQDPHSWNSSFYRLRFELRYRAERSKTFTTWMVKDLQHHCVIHDAWSGLRHVVQLRAQEEFGQGEWSEWSPEAMGTPWTESRSPPAENEVSTPMQALTTNKDDDNILFRDSANATSLPGSRRRGSCGL (365 aa)

## Variable-domain extraction (approx.)
For each parental mAb, VH/VL are the first ~110-120 residues of the heavy/light chain (CDR-bearing segment). Source paper uses DrugBank sequences; exact CDR boundary is not disclosed in the article text.
- Adalimumab VL (3WD5 chain L): positions 1-107 (DIQMTQSPSS...VGKT); VH (3WD5 chain H): positions 1-114 (EVQLVE...SGSGT).
- Tocilizumab VH (8J6F chain H): positions 1-113 (QVQLQE...SGITTYNPSLKSRVTMLRDTSKNQFSL); VL (8J6F chain L): positions 1-107 (DIQMTQSPSSLS...YQQKPGKAPKLLIYYTSRLHSGVPSR).
Exact CDR/sequence boundaries are unresolved and must be verified from the supplementary sequences before quantitative comparison.

## Architecture inventory (Code #1–#8) — MODEL #1 DEFINITION UNRESOLVED
The mapping of the eight codes to the four binary design axes (linker, tag location, VH/VL order, scFv arm order in the tandem) is NOT disclosed in the open-access article body. The source table (Table 1) lists ADAM/TOCI solubility and Table 2 docking per Code #1–#8, and Fig. 3 caption/S6 detail selected model #1. The supplementary material (ESM1) is unavailable (PMC proof-of-work gate).
All eight codes retain the parental VH/VL sequences, G4S inter-scFv linker, and the eight identity permutations of the four axes above. Model #1's specific axes are NOT verified — flag for resolution before numerical completion.

## Architecture table (axis grid, unverified mapping)
| code | intra-scFv linker | histidine tag | VH-VL order | scFv tandem order |
|------|-------------------|---------------|-------------|------------------|
| #1 | (G4S)3 or (G2S)4 — unresolved | N or C terminal — unresolved | VH-VL or VL-VH — unresolved | Ada-then-Toci or Toci-then-Ada — unresolved |
| #2 | (same axes) | | | |
| #3 | | | | |
| #4 | | | | |
| #5 | | | | |
| #6 | | | | |
| #7 | | | | |
| #8 | | | | |

Note: the article text and Fig. 1 establish only that (G4S)3 and (G2S)4 were tested between VL and VH of each scFv, and G4S as the constant inter-scFv linker. The full 2x2x2x2 grid (8 combos) spans: 2 linkers x 2 tag positions x 2 VH/VL orders = 8, with scFv arm order (Ada-then-Toci vs Toci-then-Ada) being an assumed additional axis implied by the tandem architecture — flagged unresolved.
