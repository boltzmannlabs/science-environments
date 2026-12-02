from sci_tools import terminal
import os, hashlib, json, time
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
receipts=[]
for name in ["hcdr3_1shot","hcdr3_pool","hcdr123_1shot","hcdr123_pool"]:
    cfg=f"{RUN}/configs/sampling_configs/{name}.yaml"
    out=f"{RUN}/runs/pools/{name}.csv"
    log=f"{RUN}/logs/{name}.log"
    # admission check
    st=terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits; free -m | sed -n '2p'")["output"].strip().split("\n")
    used=[int(x.strip()) for x in st[0].split(",")]; avail=int(st[1].split()[6])
    print(f"[admission] {name}: gpu_used={used[0]}MiB util={used[1]}% ram_avail={avail}MiB")
    if used[1] >= 90 or 24576-used[0] < 17500+2048 or avail < 2048:
        print("DEFERRED - insufficient capacity"); continue
    cmd=f"""env -u PYTHONPATH -u PYTHONHOME PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign \
flock -x /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock \
/home/boltzmann10/anaconda3/envs/igdesign/bin/python {RUN}/code/run_igdesign_task13.py --config {cfg} > {log} 2>&1; echo EXIT=$?"""
    t=time.time(); r=terminal(cmd, timeout=900); dt=time.time()-t
    ok = os.path.exists(out) and "EXIT=0" in r["output"]
    rows = sum(1 for _ in open(out))-1 if ok else 0
    print(f"[run] {name}: exit={'0' if ok else 'FAIL'} rows={rows} sec={dt:.1f}")
    if not ok: print(r["output"][-1500:]); continue
    h=hashlib.sha256(open(out,'rb').read()).hexdigest()
    rec={"sample_scope":name,"config":cfg,"config_sha256":hashlib.sha256(open(cfg,'rb').read()).hexdigest(),
         "output":out,"output_sha256":h,"rows":rows,"elapsed_s":round(dt,1),"exit_code":0,
         "native_in_evaluator":True,"gpu_lock":"shared_gpu_stage.lock"}
    receipts.append(rec)
    json.dump(rec, open(f"{RUN}/runs/pools/{name}.receipt.json","w"), indent=2)
json.dump(receipts, open(f"{RUN}/execution/generation_receipts.json","w"), indent=2)
print("total samples generated:", sum(r["rows"] for r in receipts))
