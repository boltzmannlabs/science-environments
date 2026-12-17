"""Run existing CCTBX geometry minimization with captured native logs, no MD."""
import os,subprocess,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'prepared/cctbx_refined';OUT.mkdir(exist_ok=True)
py=ROOT/'tooling/annotation_env/bin/python'
env=os.environ.copy();env['MMTBX_CCP4_MONOMER_LIB']=str(ROOT/'tooling/standard_monomers');env['OMP_NUM_THREADS']='4';env['OPENBLAS_NUM_THREADS']='4'
args=[str(py),'-m','mmtbx.command_line.geometry_minimization',str(ROOT/'analysis/cctbx_refinement.phil')]
start=time.monotonic()
with (ROOT/'logs/cctbx_geometry_refinement.log').open('w') as log:r=subprocess.run(args,cwd=OUT,env=env,stdout=log,stderr=subprocess.STDOUT)
record={'implementation':'cctbx-base 2025.11 mmtbx.geometry_minimization','command':args,'exit_code':r.returncode,'elapsed_seconds':time.monotonic()-start,'log_path':str(ROOT/'logs/cctbx_geometry_refinement.log'),'dynamics_steps':0,'status':'EXECUTED_STATIC_GEOMETRY_REFINEMENT' if r.returncode==0 else 'FAILED_NO_COMPLETION_CLAIM','output_files':[str(p) for p in OUT.iterdir() if p.is_file()]}
(OUT/'execution.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2));raise SystemExit(r.returncode)
