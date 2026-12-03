p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
c=open(p).read()
c=c.replace("sorted(r['finding_id'] for r in self.l.db.execute(\n            'SELECT id FROM findings'))", "sorted(r['id'] for r in self.l.db.execute(\n            'SELECT id FROM findings'))")
open(p,"w").write(c)
