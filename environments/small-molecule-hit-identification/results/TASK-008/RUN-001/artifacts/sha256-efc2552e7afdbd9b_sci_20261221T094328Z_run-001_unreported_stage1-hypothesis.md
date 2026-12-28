# Stage 1 — Hypothesis: Multi-Objective Lead Optimization of MRT67307 (Pan-SIK)

## Starting lead
MRT67307 — `C1CC(C1)C(=O)NCCCNC2=NC(=NC=C2C3CC3)NC4=CC=CC(=C4)CN5CCOCC5` (MW 464.6). Cyclopentyl acyl amide, pyridazine core, phenol ether-like tail. Known to inhibit pan-SIK (SIK1/2/3) but with severe off-target kinase liabilities (TBK1, IKKε, MARK1, AMPKα1, ABL1, ALK5/TGFBR1) and poor PK (low solubility, high lipophilicity/clearance risk, hERG-class liabilities).

## Hypotheses

H1 (Pan-SIK potency): The MRT67307 pyridazine scaffold positions a hydrogen-bond donor/acceptor motif into the ATP-competitive hinge-adjacent region of the SIK kinase cleft (PDB 8OKU). Small, chemistry-compatible R-group modifications on the phenyl ring / amide chain can preserve or improve predicted SIK binding without losing the core pharmacophore.

H2 (Selectivity): Off-target kinases (TBK1, IKKε, MARK1, AMPKα1, ABL1, ALK5) differ from SIKs in pocket residues (Phe/Leu in the gatekeeper region, DFG/APE conformation, hydrophobic depth). Introducing polarity/geometry-adjusting substituents (e.g., hydroxyl, amine, amide, fluorine, ring-size/heteroatom changes at the amide tail or phenyl tail) should improve the SIK-vs-offtarget selectivity over MRT67307 without destroying on-target activity.

H3 (PK/ADMET): MRT67307 is lipophilic and likely has poor solubility/permeability balance and hERG/CYP risk. Replacing the flexible alkyl side chain with polar/heteroaromatic groups, reducing lipophilicity, and removing PAINS-like motifs should improve oral-bioavailability-relevant metrics (Bioavailability, Solubility, PAMPA/CaCo2 permeability, Half Life, Clearance, BBB) and reduce hERG/AMES/DILI/ClinTox flags.

H4 (Novelty/diversity): Genuinely novel analogs — multiple modification classes (amide-chain extension/cyclization, phenyl-tail polarity shifts, core heteroatom or ring-size changes, solubilizing/ionizable groups) — rather than trivial repeats of the starting lead.

## Falsifiable success criteria
- Pan-SIK: predicted SIK potency (global_ic50 vs SIK1/2/3 sequences) improved vs MRT67307 control (higher pIC50 / lower predicted IC50).
- Kinome selectivity: predicted SIK-vs-offtarget selectivity (potency ratio MRT67307 vs analogs across TBK1/IKKε/MARK1/AMPKα1/ABL1/ALK5) improved; target ≥3-fold selectivity gain vs MRT67307 baseline.
- PK/ADMET: candidate must pass a risk-screen gate — predicted Bioavailability ≥ baseline, Solubility ≥ baseline, hERG/AMES/DILI flags not worse than MRT67307; log actual values, do not invent.
- Novelty: Tanimoto/scaffold distance vs MRT67307 and vs prior SIK clinical inhibitors, with modification-class diversity in the Top-10.
- Calibration: every claim gated on the MRT67307 control numbers (same tools, same settings); no claim without control.
