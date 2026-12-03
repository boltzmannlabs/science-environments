import csv, pathlib
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
BENCH=BASE/'benchmark/monoclonal_antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign'
RES=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
rows=list(csv.DictReader((RES/'benchmark_comparison.csv').open()))
def val(end,reg,src):
 return [r['value'] for r in rows if r['endpoint']==end and r['region']==reg and r['source'].startswith(src)][0]
text='# Comparison: VISTA / SNS-101 six-CDR reconstruction\n\n'
text+='Run group: `run_001_subagent_20261128T051639Z`. Two branches: WF-A plain IgGM co-design and WF-B IgGM with a reference framework-only backbone prior. Five fixed seeds per branch.\n\n'
text+='## Amino-acid recovery (per CDR)\n\n| CDR | Paper IgGM, SAb-2023H2-Ab (source-reported) | New 8TBQ, run_001 (computed, n=10) |\n|---|---:|---:|\n'
for c in ['H1','H2','H3','L1','L2','L3']:
 text+=f'| {c} | {val("AAR",c,"paper")} | {val("AAR",c,"computed")} |\n'
text+='\n## Backbone RMSD (per CDR, Å)\n\n| CDR | Paper IgGM, SAb-2023H2-Ab (source-reported) | New 8TBQ, run_001 (computed, N/CA/C framework fit) |\n|---|---:|---:|\n'
for c in ['H1','H2','H3','L1','L2','L3']:
 text+=f'| {c} | {val("backbone_RMSD",c,"paper")} | {val("backbone_RMSD",c,"computed")} |\n'
text+='\n## Interpretation\n\nPaper values are ICLR 2025 Table 2 population aggregates over 60 SAb-2023H2-Ab antibodies and are not thresholds for this case. The new values are single-case measurements from ten generated models and are not a reproduction of that population or a significance test.\n\n'
text+='All ten candidates failed E6 native-CDR-length compliance (zero framework edits, but altered CDR lengths), so none is eligible as a native-length reconstruction. Framework-fit RMSD ranged ~2.2–43 Å; the best framework fits occurred in WF-B seeds 20261130/31. This is a valid negative result for the tested configuration, not evidence that six-CDR reconstruction is impossible.\n\n'
text+='IgGM emits N/CA/C but no O atoms; the declared N/CA/C/O RMSD was computed on the common N/CA/C triple, a recorded deviation. 8TBQ held-out status is unverified. Structural recovery does not establish SNS-101 pH-selective binding.\n\n'
text+='Figure: `figures/task018_run001_cdr_aar.png` compares per-CDR source-reported and computed recovery.\n'
(BENCH/'comparison.md').write_text(text)
print(text[:900])
