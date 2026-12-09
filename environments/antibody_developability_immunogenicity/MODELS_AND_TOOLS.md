# Antibody Developability and Immunogenicity — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Antibody numbering & annotation | ANARCI (IMGT/Kabat/Chothia), AbNumber | Verified VH/VL boundaries, CDR/FR masks and Vernier-zone maps |
| 3D structure & surface patches | ABodyBuilder2, IgFold, Boltz-2, TAP (OPIG), SAP/BioLuminate-style open equivalents | Structure confidence, CDR length, PSH, PPC, PNC and SFvCSP surface metrics |
| Sequence fitness & PLMs | ESM-2, AntiBERTy, IgLM, ProGen2, AbLang2, ProteinMPNN, ESM-IF | Zero-shot log-likelihoods, perplexity, inverse-folding stability scores |
| Humanization & humanness | BioPhi (Sapiens / OASis), Hu-mAb, AbNatiV | OASis identity/percentile, germline identity, Vernier-zone preservation |
| Immunogenicity (MHC-II) | NetMHCIIpan, MixMHC2pred, IEDB MHC-II tools | Peptide-MHC-II binding ranks across HLA-DR/DP/DQ reference alleles |
| PTM & chemical liabilities | Sequence/structure motif scanners + SASA (FreeSASA / MDTraj) | Solvent-exposed Asn deamidation, Asp isomerization, Met/Trp oxidation, N-glycan flags |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
