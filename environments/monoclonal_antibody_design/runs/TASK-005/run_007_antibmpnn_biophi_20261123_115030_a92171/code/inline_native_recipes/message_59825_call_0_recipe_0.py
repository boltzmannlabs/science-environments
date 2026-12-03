p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
c=open(p).read()
c=c.replace("SELECT finding_id FROM findings", "SELECT id FROM findings")
open(p,"w").write(c)
