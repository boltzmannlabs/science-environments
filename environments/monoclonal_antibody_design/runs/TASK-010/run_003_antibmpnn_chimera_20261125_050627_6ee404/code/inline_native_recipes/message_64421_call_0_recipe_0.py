from sci_tools import terminal
import hashlib, os
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/task10_single_target_launch_20261126T072534Z"
r=terminal(f"ls -la {D}/",timeout=30)
print(r["output"][:2500])
exp={"2cd87a2eb38897f04f6c2cfbaf63b2a5ac203d821fd5c675a465f3698502ff55","24ba0b64965cc1d16f85f9e96c1a7da8f6afbc0b50eb1974eada965aa817e929","319a04525d05e9590a01acc751b7794b12829b6c1b335aa809ba6658e0dfb57b"}
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f)
    if os.path.isfile(p) and os.path.getsize(p)<100000:
        h=hashlib.sha256(open(p,'rb').read()).hexdigest()
        if h in exp: print("PINNED COPY:",f,os.path.getsize(p),h[:16])
