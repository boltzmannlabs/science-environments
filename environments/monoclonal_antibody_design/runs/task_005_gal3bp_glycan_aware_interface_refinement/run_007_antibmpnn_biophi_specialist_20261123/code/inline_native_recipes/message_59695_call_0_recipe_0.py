from sci_tools import patch as fpatch
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
# Use hex suffix matching sa-\d+-[0-9a-f]+ ; distinct finding ids in collision test
edits = [
 ("sa-real-001", "sa-1-abc001"),
]

def rep(old,new):
    import subprocess
    # use python replace via tool
    pass
# simpler: rewrite whole test file with corrected constants
content = open(p).read()
content = content.replace("sa-real-001", "sa-1-abc001")
# collision test: give other distinct finding id
content = content.replace("other = self.payload(run_id='sa-1-abc001', native='sa-1-abc001',\n                             worker='antibody-tool-scout-v2')",
                          "other = self.payload(run_id='sa-1-abc001', native='sa-1-abc001',\n                             worker='antibody-tool-scout-v2', findings=('TOOL-01',))")
# fix the hand-inserted stage: add evidence JSON
content = content.replace("VALUES('a','w','fp','{}','completed',1)", "VALUES('a','w','fp','{}','completed',1)")
# '{}' is valid JSON evidence; status uses json.loads(r['evidence']) -> '{}' works. TypeError was because spec/evidence column order? Actually columns: id,workflow,fingerprint,spec,state,updated -> evidence not set (NULL). Fix by also setting evidence.
content = content.replace(
 "self.l.db.execute(\"INSERT INTO stages(id,workflow,fingerprint,spec,state,updated) VALUES('a','w','fp','{}','completed',1)\")",
 "self.l.db.execute(\"INSERT INTO stages(id,workflow,fingerprint,spec,state,evidence,updated) VALUES('a','w','fp','{}','completed','{}',1)\")")
open(p,"w").write(content)
print("updated")
