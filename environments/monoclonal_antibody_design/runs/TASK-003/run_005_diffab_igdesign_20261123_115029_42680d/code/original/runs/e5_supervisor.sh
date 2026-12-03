#!/bin/bash
# E5 supervisor: rerun the fair driver until 10/10 done or max passes.
# Per-record flock admission is unchanged (inside e5_run.sh); this only repeats
# passes so deferred records get their turn against sibling lock holders.
set -u
T=/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison
MAX_PASSES=20
for i in $(seq 1 $MAX_PASSES); do
  n=$(find "$T/runs/EVAL/boltz2" -name .done 2>/dev/null | wc -l)
  echo "[supervisor $(date -u +%T)] pass $i: done=$n/10" >> "$T/runs/e5_supervisor.log"
  if [ "$n" -ge 10 ]; then echo "[supervisor] COMPLETE" >> "$T/runs/e5_supervisor.log"; break; fi
  ( cd "$T" && env -u PYTHONPATH -u PYTHONHOME bash runs/e5_run.sh ) >> "$T/runs/e5_wrapper.log" 2>&1
  n=$(find "$T/runs/EVAL/boltz2" -name .done 2>/dev/null | wc -l)
  if [ "$n" -ge 10 ]; then echo "[supervisor] COMPLETE after pass $i" >> "$T/runs/e5_supervisor.log"; break; fi
  sleep 120
done
n=$(find "$T/runs/EVAL/boltz2" -name .done 2>/dev/null | wc -l)
echo "[supervisor $(date -u +%T)] final done=$n/10" >> "$T/runs/e5_supervisor.log"
exit $([ "$n" -ge 10 ] && echo 0 || echo 75)
