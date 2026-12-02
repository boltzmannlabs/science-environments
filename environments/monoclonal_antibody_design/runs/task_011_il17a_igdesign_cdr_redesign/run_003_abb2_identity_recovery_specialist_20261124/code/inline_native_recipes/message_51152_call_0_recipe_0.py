# Verify the session DB still holds the snapshot and check WHEN capture happens for
# this continuation: is this a fresh process (new PID) or the same one?
import sqlite3, json, os
db=sqlite3.connect('/home/boltzmann10/.sci/state.db')
mc=json.loads(db.execute("select model_config from sessions where id='20261124_111938_b27932'").fetchone()[0])
print("saved_specialists present:", 'saved_specialists' in mc, "| n=", len(mc.get('saved_specialists',{})))
print("current agent pid:", os.getpid())
