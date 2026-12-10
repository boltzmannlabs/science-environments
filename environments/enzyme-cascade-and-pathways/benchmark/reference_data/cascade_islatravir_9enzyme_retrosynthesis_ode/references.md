# Reference Data (Evaluator-Only): cascade_islatravir_9enzyme_retrosynthesis_ode

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Huffman, Fryszkowska et al. (2019), *"Design of an in vitro biocatalytic cascade for the manufacture of islatravir"*, *Science*, DOI: `10.1126/science.aay8484`; analytical & minor-enantiomer control follow-up (2023), *J. Pharm. Biomed. Anal.*, DOI: `10.1016/j.jpba.2023.115536`.
- **Target / Dataset:** Full 9-enzyme one-pot biocatalytic cascade from 2-ethynylglycerol to islatravir: galactose oxidase (GOase) + catalase + horseradish peroxidase (HRP) + pantothenate kinase (PanK) + deoxyribose-5-phosphate aldolase (DERA) + phosphopentomutase (PPM) + purine nucleoside phosphorylase (PNP) + sucrose phosphorylase (SP) + acetate kinase (AcK) for ATP/phosphate/$\mathrm{H}_2\mathrm{O}_2$ management.
- **In Silico Metrics & Acceptance Thresholds:** Overall 5-step cascade conversion to islatravir `>= 85%`; minor enantiomer / diastereomer side-product fraction `<= 1.5%`; peak toxic $\mathrm{H}_2\mathrm{O}_2$ concentration `<= 0.5 mM` and peak aldehyde intermediate `<= 10 mM`; ATP/phosphate/carbon balance residuals `< 1e-6 M`; space-time yield `>= 1.5 g·L^-1·h^-1`; global Sobol/FCC sensitivity ranking of all 9 enzyme loadings.
