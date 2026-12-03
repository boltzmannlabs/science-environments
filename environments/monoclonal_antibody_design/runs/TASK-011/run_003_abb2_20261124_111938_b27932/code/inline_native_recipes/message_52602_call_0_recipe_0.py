import json
# The parent process died (600s timeout killed my foreground launcher mid-chain).
# Check run records for any recorded output
for f in ['sa-0-f7e78cfd','sa-0-20c4f8a7','sa-0-6edcdf8a']:
    d=json.load(open(f'/home/boltzmann10/.sci/subagent-runs/{f}.json'))
    print(f, d.get('specialist'), d.get('status'), '| exit:', d.get('exit_reason'), '| summary:', str(d.get('summary'))[:100])
