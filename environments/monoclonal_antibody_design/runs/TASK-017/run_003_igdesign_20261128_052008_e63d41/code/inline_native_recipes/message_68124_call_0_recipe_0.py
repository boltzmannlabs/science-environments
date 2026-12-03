import sqlite3, json, time
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=sqlite3.connect(root+'/.execution/ledger.sqlite3')
c.execute("update stages set superseded_by='BUNDLE_canonical_final', updated=? where id='BUNDLE_corrected' and state='blocked' and superseded_by is null",(time.time(),))
n=c.execute('select changes()').fetchone()[0]
payload=json.dumps({'kind':'audit_event','reason':'Obsolete versioned bundle lineage superseded by corrected canonical stage; no scientific result changed.','stage':'BUNDLE_corrected','superseded_by':'BUNDLE_canonical_final','at':time.time()},sort_keys=True)
c.execute("insert into events(n,at,kind,payload) values((select coalesce(max(n),0)+1 from events),?,'registration_audit',?)",(time.time(),payload))
c.commit()
print('rows',n,'state',c.execute("select id,state,superseded_by from stages where id='BUNDLE_corrected'").fetchone())
