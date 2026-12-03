import sys,inspect
sys.path.insert(0,'.')
import migrate_one as m
for fn in ['closure','routing','ledger_status','tick']:
 f=getattr(m.controller,fn)
 print('====',fn,inspect.signature(f))
 print(inspect.getsource(f)[:3500])
