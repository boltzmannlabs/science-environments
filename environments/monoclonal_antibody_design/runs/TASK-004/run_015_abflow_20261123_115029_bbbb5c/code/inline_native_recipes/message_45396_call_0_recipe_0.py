# Decode the 19 S tokens with the AbFlow VOCAB (find its mapping in code)
import subprocess, re
src=subprocess.run(['grep','-rn','MASK','--include=*.py','-l'],capture_output=True,text=True,cwd='/home/boltzmann10/lcat_task004/AbFlow').stdout
print(src[:500])
r=subprocess.run(['grep','-rn','idx_to_word\\|itos\\|word2idx\\|VOCAB','--include=*.py','/home/boltzmann10/lcat_task004/AbFlow/models'],capture_output=True,text=True)
print(r.stdout[:800])
