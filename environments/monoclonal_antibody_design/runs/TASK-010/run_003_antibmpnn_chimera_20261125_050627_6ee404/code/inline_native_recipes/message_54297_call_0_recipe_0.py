from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== all pilot outputs ==='
find {OUT}/pilot_empty_v1 -type f | grep -E 'predictions|\\.cif|\\.pdb' | sort
echo '=== confidence summary ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import json, glob
p=glob.glob("{OUT}/pilot_empty_v1/**/confidence_*.json", recursive=True)
for f in p:
    d=json.load(open(f))
    print(f.split('/')[-1], 'keys:', list(d.keys()))
    for k in ('plddt','ptm','iptm'):
        if k in d:
            v=d[k]
            print(' ',k, (sum(v)/len(v)) if isinstance(v,list) else v)
PY
""", timeout=60)
print(r["output"][:4000])
