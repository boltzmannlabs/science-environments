import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# check background chat registry: is this session a background chat the monitor can steer?
# background chats are in a different db — check gateway heartbeats or a chats table
rows = con.execute("SELECT * FROM gateway_heartbeats LIMIT 3").fetchall()
cols = [c[1] for c in con.execute("PRAGMA table_info(gateway_heartbeats)")]
print("heartbeats cols:", cols)
# session 20261124_111714 message 45643 was the original prompt; where is the /new equivalent?
# Check how session was created: created_source cli. When monitor starts chat with -c task7_subagent --create-if-missing it's a background chat.
# Look for the background chat service DB
import os
for candidate in ["/home/boltzmann10/.sci/cache/exec", "/home/boltzmann10/.sci/background_chats"]:
    print(candidate, os.path.exists(candidate), os.listdir(candidate)[:10] if os.path.exists(candidate) else "")
con.close()
