import sqlite3, hashlib, json, time
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
# Prior validated report bytes (before documentation typo fix)
oldsha='d8367870ef36e41287621d35490b65fde6c1d3f28d76fefd825a440e93b6b948'
# restore from archive created in the last canonical replacement
import glob
arch=glob.glob(root+'/.execution/history/**/*report.md',recursive=True)
print('archives',arch)
for p in arch:
    if hashlib.sha256(open(p,'rb').read()).hexdigest()==oldsha:
        import shutil; shutil.copyfile(p,root+'/tnfrsf9_results/report.md')
        print('restored old report from',p)
        break
else: print('no matching archive; reconstructing')
