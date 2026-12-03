import json, hashlib, os
from sci_tools import write_file, terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

task=f'{RUN}/../AGENTS.md'  # not needed
taskfile='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_016_tslp_igdesign_cdr_redesign.md'
benchfile='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_016_tslp_igdesign_cdr_redesign/reference.md'

# Frozen settings manifest (MAIN decisions closing research gates)
freeze={
 "schema_version":"1.0",
 "task_id":"task_016_tslp_igdesign_cdr_redesign",
 "run_id":"run_001_subagent_20261128T051639Z",
 "frozen_at_utc":"2026-11-28T05:50:00Z",
 "decisions":{
  "local_route":"Boltzmann/ ToolUniverse unavailable; canonical Boltzmann igdesign schema cannot express required mask/temperature/budget -> local IgDesign @70431eef and local predictors authorized under task scope.",
  "sample_budget":"10 decoding orders x 10 PMpNN x 1 LM = 100 samples per scope; lmdesign_num_lm_seqs=1. Resolves scout.003 (which wrote 10) vs task/bench aar.01 best-of-100: 100 rows matches best-of-100 and released protocol. No 1000-row factor.",
  "total_independent_CE":"sum over ce_loss_independent_<region> columns emitted by IgDesign independent_loss=true (one column per edited region, per generated row). Lower is better.",
  "AAR":"per-CDR position-wise identity fraction vs native CDR at declared positions; 1-shot = lowest-total-CE sample, best-of-100 = per-CDR max over 100 samples; fraction 0..1; separate columns.",
  "dedup":"exact CDR-string tuple for the declared scope; shortlist top-5 per scope by total independent CE after dedup; native reference carried as separate positive control.",
  "diversity":"Hamming distance between shortlisted CDR strings per scope (reported, not mixed into rank).",
  "scRMSD":"Kabsch superposition on all 230 Fv CA (VH122+VL108) of prediction onto 5J13 crystal Fv; region CA RMSD HCDR1 [25,33) HCDR2 [50,58) HCDR3 [96,111) union HCDR123 and whole Fv; Angstrom; identical atoms/alignment/region for native control and candidates; drop residues absent from a prediction.",
  "chain_map":"reference PDB chain C=VH, B=VL, A=TSLP antigen; IgDesign internal config uses A=antigen,H=heavy,L=light; sequence anchor mature VH index 0 = Q; edit mask 0-based 25-32/50-57/96-110.",
  "predictors":["ABB2 (ImmuneBuilder, rl_structure env, rank-0 unrefined)","ABB3 (onehot, Zenodo 11354577)","ABB3-LM (language-loss + ProtT5)","ESMFold (esmfold_3B_v0, VH:VL 25xG linker, 3 recycles)"],
  "ranking":"mean HCDR123 scRMSD across four predictors, ascending; AAR and CE reported separately; WF-A crystal-referenced primary; WF-B self-reference diagnostic labelled non-comparable to released values."
 },
 "inputs":{
  "task_file":{"path":taskfile,"sha256":sha(taskfile)},
  "benchmark_reference":{"path":benchfile,"sha256":sha(benchfile)},
  "structure_cif":{"path":f'{RUN}/inputs/5J13.cif',"sha256":sha(f'{RUN}/inputs/5J13.cif')},
  "structure_pdb_converted":{"path":f'{RUN}/inputs/5J13.pdb',"sha256":sha(f'{RUN}/inputs/5J13.pdb')},
  "csv":{"path":f'{RUN}/inputs/Tezepelumab-TSLP.csv',"sha256":sha(f'{RUN}/inputs/Tezepelumab-TSLP.csv')},
  "native_cdrs":{"path":f'{RUN}/inputs/native_cdrs.json',"sha256":sha(f'{RUN}/inputs/native_cdrs.json')}
 }
}
write_file(f'{RUN}/inputs/execution_records/stage_manifest.json', json.dumps(freeze,indent=2))
print('freeze written', sha(f'{RUN}/inputs/execution_records/stage_manifest.json'))
