from pathlib import Path
import json
from sci_tools import terminal
# check state.db structure to see if native receipts are consumable by controller
out=terminal("sqlite3 /home/boltzmann10/.sci/state.db '.tables' 2>/dev/null || echo NO_SQLITE3")
print(out['output'])
# Use python instead
o=terminal("/home/boltzmann10/anaconda3/bin/python -c \"import sqlite3; c=sqlite3.connect('/home/boltzmann10/.sci/state.db'); print([r[0] for r in c.execute('SELECT name FROM sqlite_master WHERE type=\\\"table\\\"')])\"")
print(o['output'])
