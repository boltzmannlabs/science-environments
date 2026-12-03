import sqlite3, json
HOME='/home/boltzmann10/.sci'
db=sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True)
sids=['20261123_115029_258435','20261123_115939_efe0a8','20261124_070539_e1c6a2','20261124_070714_e31aa7','20261123_115517_dc3607']
for sid in sids:
    row=db.execute("SELECT id,title FROM sessions WHERE id=?",(sid,)).fetchone()
    print(sid, '->', row)
