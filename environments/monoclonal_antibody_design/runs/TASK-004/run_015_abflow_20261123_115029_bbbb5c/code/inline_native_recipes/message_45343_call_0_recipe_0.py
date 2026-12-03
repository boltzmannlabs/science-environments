# The INSERT hit an IntegrityError -> likely unique fingerprint constraint (identical spec except id?).
# Check what uniqueness exists on stages
import sqlite3
con=sqlite3.connect('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/.execution/ledger.sqlite3')
for r in con.execute("SELECT sql FROM sqlite_master WHERE type='index' OR type='table' AND name='stages'"):
    print(r[0])
