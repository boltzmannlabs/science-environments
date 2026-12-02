# Foldseek reference and comparison basis

## Reference structure

- Reference structure: experimental PDB 35TL.
- Candidate inputs: standardized PDB files derived from the five shortlisted Boltz-2 complexes.
- Structure subsets: full complexes plus separated antibody, antigen and component-chain files.

## Tool and protocol

- Tool: Foldseek `easy-complexsearch`.
- Release: `ef4e960ab84fc502665eb7b84573dfff9c2aa89d`.
- Search mode: exhaustive structural search, one CPU thread.
- Reported fields: alignment TM-score, query/target TM-scores, LDDT, RMSD and probability.

## Result summary

The run produced 75 raw alignment rows covering the standardized candidate structures and PDB 35TL reference components. Foldseek is included as a supplementary structural-similarity analysis. Its TM-score/LDDT outputs are not relabeled as Germinal iAlign IS values.

## Evidence

- Raw result table: `../foldseek_complex.tsv`
- Execution log: `../foldseek_run.log`
- Query structures: `../foldseek_query/`
- Reference structure: `../foldseek_target/35TL.pdb`
