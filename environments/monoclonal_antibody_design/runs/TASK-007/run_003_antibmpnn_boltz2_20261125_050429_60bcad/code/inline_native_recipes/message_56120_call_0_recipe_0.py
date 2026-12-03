from sci_tools import terminal
# Extract coefficient tables directly from the installed library (no transcription)
code = '''
import json, sys
sys.path.insert(0, "/home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages")
from peptides import tables
out = {
 "PD1": tables.PHYSICAL_DESCRIPTORS["PD1"],
 "PD2": tables.PHYSICAL_DESCRIPTORS["PD2"],
 "charge_sign": tables.CHARGE["sign"],
 "pK_Lehninger": tables.PK["Lehninger"],
}
print(json.dumps(out, indent=1))
'''
r = terminal(f"/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c '{code}'")
print(r["output"])
