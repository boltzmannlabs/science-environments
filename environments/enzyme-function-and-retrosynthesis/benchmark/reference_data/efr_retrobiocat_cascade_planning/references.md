# Reference Data (Evaluator-Only): efr_retrobiocat_cascade_planning

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Finnigan, W., Hepworth, L. J., Flitsch, S. L., & Turner, N. J. (2021), *"RetroBioCat as a computer-aided synthesis planning tool for biocatalytic reactions and cascades"*, *Nature Catalysis*, 4, 98–104, DOI: [`10.1038/s41929-020-00556-z`](https://doi.org/10.1038/s41929-020-00556-z); RetroBioCat Database (2023), *ACS Catalysis*, DOI: [`10.1021/acscatal.3c01418`](https://doi.org/10.1021/acscatal.3c01418).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Non-P450 cascade solve rate `>= 95%` (paper baseline `100%` on non-P450 validation cascades), literature-aligned pathway in `Top-3` (`Hit@3 >= 0.85`), and `100%` RDKit-valid, enzyme-class-consistent reaction steps.
