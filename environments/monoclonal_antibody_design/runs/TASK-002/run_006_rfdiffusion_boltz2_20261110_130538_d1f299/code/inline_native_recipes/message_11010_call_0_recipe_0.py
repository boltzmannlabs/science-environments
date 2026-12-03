import sys, json, subprocess
from pathlib import Path
res=Path(sys.argv[1]); out=Path(sys.argv[2]); prodigy=sys.argv[3]
code=res.parent.parent.parent.parent.parent.parent/'src/task_002_pdl1_epitope_targeted_scfv_design/code/benchmark_task002_open_source.py'
# Import by path without changing the source package.
import importlib.util
spec=importlib.util.spec_from_file_location('bench', code)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
records=[]
for name,p in [('h5_native_35TL',res/'evidence/reference/35TL.pdb'),('h5_boltz2_prediction',res/'evidence/reference/task002_h5_pdl1_model_0.pdb')]:
    c,a,g=mod.split_chains(p,out,name)
    im=mod.interface_metrics(c,{37,39,41,96,98})
    fs=mod.freesasa_metrics(c,a,g)
    cp=subprocess.run([prodigy,str(c),'--selection','B,C','A'],capture_output=True,text=True)
    (out/f'{name}_prodigy.stdout.txt').write_text(cp.stdout)
    (out/f'{name}_prodigy.stderr.txt').write_text(cp.stderr)
    pr=mod.parse_prodigy(cp.stdout); pr['returncode']=cp.returncode; pr['tool_status']='executed' if cp.returncode==0 else f'failed_{cp.returncode}'
    records.append({'name':name,'structure':str(p),'interface':im,'freesasa':fs,'prodigy':pr})
(out/'reference_metrics.json').write_text(json.dumps({'records':records},indent=2)+'\n')
print(json.dumps({'n_records':len(records),'path':str(out/'reference_metrics.json')}))
