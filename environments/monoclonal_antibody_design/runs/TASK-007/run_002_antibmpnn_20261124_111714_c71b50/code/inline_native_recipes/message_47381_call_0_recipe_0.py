import subprocess
r = subprocess.run("grep -n 'def steer\\|def families\\|def session_info' /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor/native_helpers.py", shell=True, capture_output=True, text=True)
print(r.stdout)
# Does steer support commands like /new? Check steer implementation
import re
txt = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor/native_helpers.py").read()
i = txt.find("def steer")
print(txt[i:i+2500])
