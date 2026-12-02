# RAM available fluctuates ~11GB. Stages declare 24GB (modeled for full model reload).
# The scheduler's admission is by DECLARED resources. With only ~11GB free, admission waits.
# This is a real cooperative-lock behavior: sibling tasks hold RAM. Options per protocol: wait.
# Poll briefly for RAM to free, else record precise blocker.
import time, subprocess, json
def avail():
    return int(subprocess.run(['awk','/MemAvailable/{print int($2/1024)}','/proc/meminfo'],capture_output=True,text=True).stdout.strip())
for i in range(6):
    a=avail()
    if a>=24000+2048:
        print("RAM available:",a); break
    time.sleep(20)
else:
    print("insufficient after polling:",a,"MB; recording blocker")
