# TASK-004 — Dual SYK + HDAC6 Multi-Objective Lead Optimization

## Objective

Starting from the clinical SYK inhibitor **Entospletinib**, perform structure-guided **multi-objective lead optimization** to design and prioritize a Top-10 shortlist of **novel, synthetically tractable dual SYK + HDAC6 inhibitors** for **Acute Myeloid Leukemia (AML)** with strong **off-target HDAC isoform selectivity** and favorable ADMET/safety properties.

## Starting Lead & Reference Structures

- **Starting Lead:** Entospletinib (`C1COCCN1C2=CC=C(C=C2)NC3=NC(=CN4C3=NC=C4)C5=CC6=C(C=C5)C=NN6`, MW 411.5 Da).
- **On-Target #1 — Human SYK kinase:** UniProt `P43405`, crystal structure **PDB `4PUZ`**.
- **On-Target #2 — Human HDAC6 (catalytic domain 2):** UniProt `Q9UBN7`, crystal structure **PDB `5EDU`**.
- **Off-Target Isoforms (Selectivity Panel):**
  - Class IIa HDACs: **HDAC4** (`P56524`), **HDAC5** (`Q9UQL6`), **HDAC7** (`Q8WUI4`)
  - Class I HDACs: **HDAC1** (`Q13547`), **HDAC2** (`Q92769`), **HDAC3** (`O15379`)

## Scientific Constraints

1. **Dual On-Target Potency:** Retain or improve SYK (`4PUZ`) binding relative to Entospletinib while engineering potent, physically plausible HDAC6 (`5EDU`) engagement with internal controls on both targets.
2. **Off-Target Isoform Selectivity:** Explicitly evaluate and optimize selectivity for HDAC6 over Class IIa (`HDAC4/5/7`) and assess selectivity vs. Class I (`HDAC1/2/3`).
3. **ADMET, Safety & Developability:** Balanced drug-like properties, low hERG/AMES/DILI risk, absence of PAINS/reactive alerts, and realistic synthetic feasibility.
4. **Novelty & Diversity:** Genuinely novel optimized analogs spanning multiple modification classes across the Top-10.

## Evaluation Endpoint Boundary

Computational docking scores, ML affinity predictions, and ADMET predictions are evaluated strictly as computational hypotheses and must never be conflated with experimentally measured `IC50` potency or target engagement.
