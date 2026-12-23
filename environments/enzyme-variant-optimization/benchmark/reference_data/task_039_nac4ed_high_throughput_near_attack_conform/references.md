# Reference Data (Evaluator-Only): task_039_nac4ed_high_throughput_near_attack_conform

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Zhang, C., Feng, Y., Zhu, Y., Gong, L., Wei, H., & Zhang, L. (2024). *NAC4ED: A high-throughput computational platform for the rational design of enzyme activity and substrate selectivity*. *mLife*. DOI: [10.1002/mlf2.12154](https://doi.org/10.1002/mlf2.12154)
- **Target / Dataset:** Prochiral ketone/ester hydrolase or reductase modeled with $(R)$- and $(S)$-enantiomer poses in MD.
- **In Silico Metrics & Acceptance Thresholds:** - Compute Near-Attack Conformation (NAC) population ($d_{\text{attack}} \le 3.5\text{ \AA}$, attack angle $90^\circ\text{–}120^\circ$) from MD ensembles for $(R)$ and $(S)$ substrates; engineered variant achieves $\text{NAC}_{\text{pro-R}} / \text{NAC}_{\text{pro-S}} \ge 5.0$ (or inverted $\le 0.20$) with $\text{NAC}_{\text{major}} \ge 15\%$ of frames.
