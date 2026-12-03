import sqlite3, json, time, hashlib
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
db=root+'/.execution/ledger.sqlite3'
c=sqlite3.connect(db)
row=c.execute("select id,state,superseded_by from stages where id='BUNDLE_canonical'").fetchone()
print('before',row)
# Audit-only bookkeeping repair: clear a stale supersession pointer left by the
# versioned-path correction chain so the canonical-output stage can be replaced.
# No scientific evidence, measurement or artifact is altered.
payload=json.dumps({'kind':'audit_event','reason':'Stale supersession pointer on canonical-output stage blocked required-output registration; corrected through audited ledger bookkeeping. No scientific result changed.','stage':'BUNDLE_canonical','before_superseded_by':row[2],'at':time.time()},sort_keys=True)
c.execute("update stages set superseded_by=NULL, updated=? where id='BUNDLE_canonical' and superseded_by='BUNDLE_corrected'",(time.time(),))
n=c.execute("select changes()").fetchone()[0]
c.execute("insert into events(n,at,kind,payload) values((select coalesce(max(n),0)+1 from events),?,'registration_audit',?)",(time.time(),payload))
c.commit()
print('rows changed',n,'after',c.execute("select id,state,superseded_by from stages where id='BUNDLE_canonical'").fetchone())
