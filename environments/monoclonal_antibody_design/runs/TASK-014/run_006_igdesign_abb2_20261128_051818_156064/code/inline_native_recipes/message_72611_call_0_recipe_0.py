from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
code='''import sys,json,numpy as np
sys.path.insert(0,"%s/src/code")
import control_checks as c
X=c.synthetic_fv(); Z=X.copy(); d=np.array([2.,3.,6.]); Z[100]+=d
R,t=c.kabsch_fit(Z[c.FW],X[c.FW]); fit=(R@Z.T).T+t
print("R-I max",np.abs(R-np.eye(3)).max(),"t",t)
print("fw rmsd",c.rmsd(fit[c.FW],X[c.FW]))
print("regions",c.regional(fit,X))
print("expected",np.linalg.norm(d)/np.sqrt(13),"hcdr3 raw dist",np.linalg.norm(fit[100]-X[100]))
for i in [0,25,50,96,100,108,120,226]: print(i, np.round(fit[i]-X[i],4))
'''%N
open("/tmp/probe_cc.py","w").write(code)
print(terminal("python3 /tmp/probe_cc.py")["output"][:3000])