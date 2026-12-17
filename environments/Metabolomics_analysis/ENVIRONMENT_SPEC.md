# Environment Specification

This environment contains saved metabolomics analysis outputs, answer keys derived from published
studies, and a standalone scorer. It is not packaged as an installable Python application and does
not include a dependency lockfile.

## Recommended environment

- **Python:** 3.11 or newer
- **Operating system:** Linux, macOS, or Windows with a standard Python 3 installation
- **Input formats:** ISA-Tab tab-separated text (`.txt`) and metabolite assignment files (`.tsv`)
- **Hardware:** No GPU or other specialized hardware is required

## Python packages

To run the scorer:

```bash
python -m pip install numpy pandas scipy
```

| Package | Used for |
| --- | --- |
| NumPy | Numeric arrays, AUROC and averaging |
| pandas | Reading ISA-Tab and assignment files, matching metabolites |
| SciPy | Statistical tests in reference analyses |

No plotting library is required. The scorer implements Benjamini–Hochberg correction directly and
does not require statsmodels.

## Packages used by the agents

Tasks 01a, 02, 03, 04, 05 and 06 were completed with Python only. Task 01b prescribes the R package
**ropls**, which the agent installed at version 1.6.0 (the task asks for 1.6.2 or the nearest
installable version, with the version used reported). Running task 01b as specified therefore also
requires R and Bioconductor.

Note that `ropls` is a Bioconductor package and cannot be installed with pip. One run reported it as
unavailable after attempting `pip install ropls`; see STATUS.md.

## Input data

Task input data is committed under `tasks/<task>/data/`, except for task 04, which receives
accession numbers only and retrieves its data from the MetaboLights public FTP area at
`https://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/<accession>/`.

The committed snapshots have had publication, author, funder and related-data fields removed from
`i_Investigation.txt` so that the task's no-lookup rule is not undermined by the input files
themselves. See STATUS.md for the scope and known limits of that cleaning.
