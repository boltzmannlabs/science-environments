# The pinned repo's baselines/chimera_utils.py imports 'benchmark.evaluation.metrics' but the repo ships 'chimera_bench/metrics.py'.
# Solution WITHOUT modifying the pinned source: create a 'benchmark' package alias on sys.path pointing to repo root with evaluation/metrics re-export.
# We'll create work/benchmark_shim/benchmark/__init__.py + benchmark/evaluation/__init__.py + metrics.py that imports from chimera_bench.metrics.
import os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
shim=os.path.join(R,'work/benchmark_shim')
os.makedirs(os.path.join(shim,'benchmark/evaluation'),exist_ok=True)
open(os.path.join(shim,'benchmark/__init__.py'),'w').write('')
open(os.path.join(shim,'benchmark/evaluation/__init__.py'),'w').write('')
open(os.path.join(shim,'benchmark/evaluation/metrics.py'),'w').write(
 'from chimera_bench.metrics import *  # re-export from pinned repo package (alias shim; pinned sources unmodified)\n')
print('shim written at', shim)
