import json, dataclasses, pathlib
# Read subagent JSONs and persist saved_specialists for the ORIGINAL session (20261124_111938_b27932)
# which is the session this continuation reuses.
import sqlite3, hashlib
# Specialist.parse expects asdict shape; JSON files in .sci/subagents are the same shape.
files=list(pathlib.Path('/home/boltzmann10/.sci/subagents').glob('*.json'))
data={f.stem: json.loads(f.read_text()) for f in files}
# check field compatibility with Specialist.parse by looking at one
print(json.dumps(data['antibody-specialist-v2'], indent=1)[:400])
