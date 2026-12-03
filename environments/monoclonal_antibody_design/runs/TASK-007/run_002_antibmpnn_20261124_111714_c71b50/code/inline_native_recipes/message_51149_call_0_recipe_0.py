import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# Did the coordinator produce its JSON consolidation anywhere? Check for the delegation result delivered to the specialist session (sa-0-a1211fa2)
# Also check the .sci/cache/delegation dir for this tree
import glob, os, json
for p in sorted(glob.glob("/home/boltzmann10/.sci/cache/delegation/live/*/task-0.log"), key=os.path.getmtime)[-10:]:
    print(p, os.path.getmtime(p), os.path.getsize(p))
con.close()
