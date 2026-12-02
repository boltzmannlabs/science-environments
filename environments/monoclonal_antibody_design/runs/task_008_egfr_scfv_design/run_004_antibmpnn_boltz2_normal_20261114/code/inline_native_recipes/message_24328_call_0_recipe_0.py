import json
# 1) run_003 alias clean + note
p='results/task_008_egfr_scfv_design/run_003/run.json'
d=json.load(open(p))
pi=d['preparation']['prepared_inputs']
pi['eval_set']='@src/inputs/eval_set.fasta'
pi['eval_set_note']='7 entities; sequences verbatim from run_001 shortlist.csv'
json.dump(d,open(p,'w'),indent=2)
print('run_003 alias cleaned + note added')
# 2) comparison.md caption: mention local v2 0/4 QC branch
p='benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md'
t=open(p).read()
old="""*Method-to-output diagram for the three recorded runs:* run_001 (AntiBMPNN redesign →
screen → Boltz2 matched evaluation, completed), run_002 (diffusion CDR regeneration:
agcdr_diff outputs void with archived evidence, epitope_abgen pending — not a completed
evaluation), run_003 (ESMFold + ProteinMPNN benchmark endpoints, recorded open-source
fallback, completed). No figure or table claims an endpoint that was not calculated."""
new="""*Method-to-output diagram for the three recorded runs:* run_001 (AntiBMPNN redesign →
screen → Boltz2 matched evaluation, completed), run_002 (diffusion CDR regeneration:
agcdr_diff outputs void with archived evidence; remote epitope_abgen still unresolved; a
same-method local v2 replica with complete conditioning was tested and 0 of 4 eligible
samples passed structural QC, so no candidate entered evaluation), run_003 (ESMFold +
ProteinMPNN benchmark endpoints, recorded open-source fallback, completed). No figure or
table claims an endpoint that was not calculated."""
assert old in t; t=t.replace(old,new)
open(p,'w').write(t)
print('comparison.md caption updated')
