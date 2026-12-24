# Reference Data (Evaluator-Only): TASK-014

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Rapp, Bremer & Romero (2024), *Self-driving laboratories to autonomously navigate the protein fitness landscape*, *Nature Chemical Engineering* 1:97–107. DOI: [`10.1038/s44286-023-00002-4`](https://doi.org/10.1038/s44286-023-00002-4)
- **Target / Dataset:** *Streptomyces* sp. Bgl3 $\beta$-glucosidase combinatorial thermostability ($T_{50}$) landscape (simulated `SAMPLE` autonomous BO loop over the Bgl3 chimeric/combinatorial space; budget $N=100$ evaluations across 10 rounds of $B=10$).
- **In Silico Metrics & Acceptance Thresholds:** - Max $T_{50}$ improvement discovered ($\Delta T_{50} \ge +8.0\,^\circ\text{C}$ over WT)
