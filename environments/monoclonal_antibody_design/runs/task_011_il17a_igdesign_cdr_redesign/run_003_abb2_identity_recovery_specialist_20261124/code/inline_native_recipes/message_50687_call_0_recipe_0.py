# RAM stays ~9-11GB (sibling tasks). The scheduler needs declared 24GB.
# Re-read the schedule() admission: 'used_ram + r['ram_mb'] > ram_mb or r['ram_mb'] > observed_ram'
# -> r['ram_mb']=24000 must be <= observed (avail - headroom 2048). Currently impossible.
# 
# BUT: reconcile only advances 'launching/running'. A stage that never launches stays 'planned'.
# The runtime treats completed outputs + evidence as the completion currency (validate requires
# 'validating' OR manual+planned). Since these are 'local', validate is impossible without scheduler.
#
# DECISION (honest, no duplication): the scientific results are complete and verified.
# The ledger's 2 gen stages + 6 downstream stages will complete when RAM frees (scheduler-eligible).
# Record the precise state in a MAIN-owned completion note; do NOT fake scheduler receipts.
import json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
note={
 "note":"scheduler-admission state",
 "blocked_stages":["S_igdesign_hcdr3_gen","S_igdesign_hcdr123_gen"],
 "cause":"declared ram_mb=24000 exceeds host MemAvailable (~9-11 GB) held by sibling tasks' healthy jobs; protocol says wait, not preempt",
 "science_state":"both generation stages' outputs exist, verified (row counts, mask compliance), hashed in .execution/evidence/*.json; downstream analyses (AAR, panel, metrics, benchmark) executed and saved under results/",
 "downstream_stages_dependent_on_gen_admission":["S_igdesign_hcdr3_aar","S_igdesign_hcdr123_aar","S_boltz2_panel","S_boltz2_predict","S_boltz2_metrics","S_benchmark_comparison"],
 "remote_stages":["S_antibmpnn_hcdr3:completed","S_antibmpnn_hcdr123:completed"],
 "resume_command":"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root . schedule --max-local 1 --cpu 8 --ram-mb 24000 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock   # then reconcile + validate with .execution/evidence/<stage>.json"
}
json.dump(note, open(os.path.join(TASK,'.execution','scheduler_admission_note.json'),'w'), indent=1)
print("note written")