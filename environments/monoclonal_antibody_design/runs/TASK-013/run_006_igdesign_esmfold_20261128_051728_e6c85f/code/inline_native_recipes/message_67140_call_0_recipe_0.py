from sci_tools import terminal
import time, os, hashlib, json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def admit():
    r=terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits; free -m | sed -n '2p'")["output"].strip().split("\n")
    u=[int(x.strip()) for x in r[0].split(",")]; return u[0],u[1],int(r[1].split()[6])
done=False
for attempt in range(40):
    mu,util,ram=admit()
    if util<90 and 24576-mu>=19524 and ram>=2048:
        print(f"[clear] attempt={attempt} gpu={mu} util={util} ram={ram}")
        cfg=f"{RUN}/configs/sampling_configs/hcdr123_pool.yaml"; out=f"{RUN}/runs/pools/hcdr123_pool.csv"; log=f"{RUN}/logs/hcdr123_pool.log"
        cmd=f"""env -u PYTHONPATH -u PYTHONHOME PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign \
flock -x /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock \
/home/boltzmann10/anaconda3/envs/igdesign/bin/python {RUN}/code/run_igdesign_task13.py --config {cfg} > {log} 2>&1; echo EXIT=$?"""
        t=time.time(); r=terminal(cmd,timeout=900); dt=time.time()-t
        ok=os.path.exists(out) and "EXIT=0" in r["output"]
        rows=sum(1 for _ in open(out))-1 if ok else 0
        print(f"[run] hcdr123_pool exit={'0' if ok else 'FAIL'} rows={rows} sec={dt:.1f}")
        if not ok: print(r["output"][-1000:]); break
        recs=json.load(open(f"{RUN}/execution/generation_receipts.json"))
        rec={"sample_scope":"hcdr123_pool","config":cfg,"config_sha256":hashlib.sha256(open(cfg,'rb').read()).hexdigest(),
             "output":out,"output_sha256":hashlib.sha256(open(out,'rb').read()).hexdigest(),"rows":rows,
             "elapsed_s":round(dt,1),"exit_code":0,"native_in_evaluator":True,"gpu_lock":"shared_gpu_stage.lock"}
        recs.append(rec)
        json.dump(recs,open(f"{RUN}/execution/generation_receipts.json","w"),indent=2)
        json.dump(rec,open(f"{RUN}/runs/pools/hcdr123_pool.receipt.json","w"),indent=2)
        done=True; break
    if attempt%5==0: print(f"[wait] attempt={attempt} util={util} gpu={mu}")
    time.sleep(20)
print("TOTAL:", sum(r["rows"] for r in json.load(open(f"{RUN}/execution/generation_receipts.json"))), "done:",done)
