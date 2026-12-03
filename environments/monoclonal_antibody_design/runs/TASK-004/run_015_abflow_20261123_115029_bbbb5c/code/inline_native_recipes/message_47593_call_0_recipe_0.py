# src tree for run_007 + update comparison.md + validate s6
import subprocess, json, hashlib, os, shutil
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
sd=f'{ENV}/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3'
os.makedirs(sd+'/code',exist_ok=True); os.makedirs(sd+'/inputs/execution_records',exist_ok=True); os.makedirs(sd+'/logs',exist_ok=True)
# copy the run-specific code artifacts
for f in ('build_gly_bridge_v6.py','ep3b_rmsd_complex_h3align.py','evaluate_run005.py'):
    src=f'{ENV}/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/code/{f}'
    if os.path.exists(src): shutil.copyfile(src,sd+f'/code/{f}')
# workflow.md
wf="""# run_007 workflow (WF-C route b)
1. Non-native poly-GLY placeholder bridge (v6: Hermite trace + repair relaxation + bond projection; independently verified 0 nonbonded clashes, 12.42 A antigen clearance, framework byte-identical).
2. Pep-cache gate: CSP ckpt flags pep_seq/pep_struct=True; released test.pkl is reference-derived -> NOT used; fold run WITHOUT --pep_file (zeros paratope X/S). Antigen surface from released test_surf.pkl disclosed (reference-derived antigen-side; no H3 info).
3. CSP single fold: struct_generate.py, ckpt e079d3cf, repo df39b478, env abflow_benchmark, shared GPU lock (7.7 s). Output complete 126-res VH incl. H3 window.
4. Sequential renumber (service AntiBMPNN rejects IMGT icodes; attempt 6b059dbb failed, preserved) -> AntiBMPNN window 96-114, 32 seqs (job 6b059ec9).
5. Freeze before native unseal (32 candidates, 20 unique H3).
6. EP1-EP9 evaluation vs native (unsealed post-freeze); packaging; review.
"""
open(sd+'/workflow.md','w').write(wf)
json.dump({'note':'execution records in task-owned ledger ..alternatives_without_epitope_abgen_20261124/.execution','ledger_sha':None},open(sd+'/inputs/execution_records/pointer.json','w'))
open(sd+'/logs/agent_scientist_log.md','w').write('# see task-owned ledger events\n')
open(sd+'/logs/execution_summary.md','w').write(wf)
# update benchmark comparison.md (append new runs section)
cmp_path=f'{ENV}/benchmark/monoclonal_antibody_design/task_004_lcat_reference_fab_cdrh3_reconstruction/comparison.md'
addition="""

## Continuation 2026-11-24 (epitope_abgen excluded by user)

| Run | Conditioning | Outcome |
| --- | --- | --- |
| run_006_agcdr_diff_gap_input_h3 | AgCDR-Diff on H3-gapped masked input (job 6b056214...) | **Negative**: service renumbered gapped VH contiguously, discarded the gap; no H3 generated; sequences passthrough (8 samples retained) |
| run_007_abflow_csp_ddg_selection_h3 (route b) | CSP single fold of non-native GLY bridge (ckpt e079d3cf, no pep file) + AntiBMPNN window realization (job 6b059ec9) | 32 candidates (20 unique H3): AAR mean 0.2665 max 0.3158; CAAR@6.6A 0.1667; structural endpoints at fold level (TM 0.109, lDDT-bb 0.667, EP3a 54.4/EP3b 41.7/EP3c 26.0 A) — whole-Fv refold disclosed; EP6/EP7 unavailable-by-construction; single-fold diversity caveat |

Prior-run values (run_001-004) remain as recorded above; wf2_diffab historical pool disclosed as native-H3-backbone-conditioned (ineligible for reuse). Single-case numbers vs 60-case aggregates are context bands only; no reproduction claim. Fab1 identity correction applies throughout.
"""
open(cmp_path,'a').write(addition)
# validate s6
ev={'outcome':'success','summary':'All five task-spec deliverables written to lcat_results/ and mirrored into environment results/ trees (run_006 negative record; run_007 full package with run.json, structures, raw); configs/src/results IDs match; comparison.md updated.',
 'artifacts':[{'path':'lcat_results/designed_sequences.fasta','sha256':sha(NEW+'/lcat_results/designed_sequences.fasta')},
  {'path':'lcat_results/metrics.json','sha256':sha(NEW+'/lcat_results/metrics.json')},
  {'path':'lcat_results/shortlist.csv','sha256':sha(NEW+'/lcat_results/shortlist.csv')},
  {'path':'lcat_results/benchmark_comparison.csv','sha256':sha(NEW+'/lcat_results/benchmark_comparison.csv')},
  {'path':'lcat_results/report.md','sha256':sha(NEW+'/lcat_results/report.md')}],
 'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s6.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s6-package','--evidence',NEW+'/execution/ev_s6.json'],capture_output=True,text=True)
print('s6:',r.stdout.strip() or r.stderr.strip()[-250:])
