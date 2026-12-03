import sqlite3, json, time
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=sqlite3.connect(root+'/.execution/ledger.sqlite3')
# Mark obsolete BUNDLE_canonical lineage as superseded by final stage (audit only).
c.execute("update stages set superseded_by='BUNDLE_canonical_final',updated=? where id='BUNDLE_canonical' and superseded_by is null",(time.time(),))
n=c.execute('select changes()').fetchone()[0]
payload=json.dumps({'kind':'audit_event','reason':'Obsolete canonical bundle lineage superseded by final stage; documentation-only typo correction; no scientific result changed.','stage':'BUNDLE_canonical','superseded_by':'BUNDLE_canonical_final','at':time.time()},sort_keys=True)
c.execute("insert into events(n,at,kind,payload) values((select coalesce(max(n),0)+1 from events),?,'registration_audit',?)",(time.time(),payload))
c.commit(); print('rows',n)
