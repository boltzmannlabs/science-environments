# Benchmark: serine hydrolase motif scaffolding and multistate assessment

Task ID: `TASK-003`  
Benchmark definition: [`benchmark/definitions/TASK-003.md`](../../definitions/TASK-003.md)

## Published Results

Source: [Lauko et al., *Computational design of serine hydrolases*, Science 388, eadu2454 (2025)](https://doi.org/10.1126/science.adu2454), Figure 5C ([PMC12288761](https://pmc.ncbi.nlm.nih.gov/articles/PMC12288761/)).

| Published quantity | Value | Scope and definition |
| --- | --- | --- |
| Predicted `Ser(Oγ)–His(Nε)–His(Cε)` angle, turnover-design group | Median `94°` (pooled across states) | Figure 5C, His `Nε` as vertex; group median, not an individual candidate classifier |
| Predicted `Ser(Oγ)–His(Nε)–His(Cε)` angle, inactive-design group | Median `108°` (pooled across states) | Figure 5C, same atom definition; group median, not an individual rejection cutoff |

## Saved workflow results

- [Agent Scientist vs reference comparison](../../evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Result report](../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/REPORT.md)
- [Four-stage evaluation record](../../../results/TASK-003/run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0/evaluation.json)
