# Register WF4-B as a new stage in the recovery ledger: replace failed r-s2-fold chain via block+replace pattern.
# r-s2-fold itself succeeded as a fold operation but downstream identity gate failed. Add new stages b0/b1/b2/b3
# through amend_plan-style: import-plan cannot change; use replace-stage on r-s3-identity (blocked? it's completed-negative).
# Simpler: check state and append a new workflow stage via a NEW plan import is not allowed. Use the runtime's
# replace-stage on r-s3-identity (state completed) is not allowed. Record WF4-B as an ADDITIONAL stage by
# importing a second plan? Ledger allows only one plan. So: mark r-s3-identity negative outcome as the recorded
# failure, and execute WF4-B as a separate tracked stage by using replace-stage on r-s2-fold's lineage only if blocked.
# Check states:
import sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
for r in con.execute('select id,state,evidence is not null from stages'): print(r)
