import sys, os, json
sys.path.insert(0, "/home/boltzmann10/Agent-Scientist")
os.environ["SCI_HOME"] = "/home/boltzmann10/.sci"
import sci_bootstrap
from sci_cli.background_chats import request

chats = request("status", home="/home/boltzmann10/.sci")["chats"]
for c in chats:
    if c.get("session_id") == "20261124_144106_4b9a2f" or c["id"] in ("ad82c0b4dbb84e94b06587b7a652a1fa", "eb5aba51d32c4dcc9265f288345e6bde"):
        print(json.dumps(c))
