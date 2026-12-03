import sqlite3, json
db=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
sid='20261124_111957_ed3122'
row=db.execute('select id, title, message_count, model_config from sessions where id=?',(sid,)).fetchone()
print('session:',row['id'],row['title'],'msgs:',row['message_count'])
mc=json.loads(row['model_config']) if row['model_config'] else {}
print('model_config keys:',sorted(mc.keys()))
ss=mc.get('saved_specialists','<absent>')
print('saved_specialists type:',type(ss).__name__)
if isinstance(ss,dict):
    print('names:',list(ss.keys()))
    for k,v in ss.items(): print(' ',k,'enabled=',v.get('enabled'),'revision=',v.get('revision'),'children=',v.get('children'))
