import re
p = "/home/boltzmann10/.sci/cache/scratch/build_submission.py"
src = open(p).read()
src = src.replace('"igdesign": "sha256:" + sha256(f"{ROOT}/../src/task_014_fxi_igdesign_cdr_redesign/code/run_igdesign.py"),',
                  '"igdesign": "sha256:" + sha256(f"{ROOT}/../../src/task_014_fxi_igdesign_cdr_redesign/code/run_igdesign.py"),')
open(p, "w").write(src)
print("patched rev path")