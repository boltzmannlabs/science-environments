import shutil
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
V2=ORIG/"benchmark_recovery_20261126T050919Z_v2"
if V2.exists():
    # move to a clearly non-authoritative scratch archive so it cannot be mistaken for the recovery record
    dest=Path("/home/boltzmann10/.sci/cache/scratch/task5_v2_superseded_20261126T0520Z")
    if not dest.exists(): shutil.move(str(V2),str(dest))
    print("moved non-authoritative copy to",dest)
print("recovery root intact:",(ORIG/'benchmark_recovery_20261126T050919Z/.execution/ledger.sqlite3').exists())