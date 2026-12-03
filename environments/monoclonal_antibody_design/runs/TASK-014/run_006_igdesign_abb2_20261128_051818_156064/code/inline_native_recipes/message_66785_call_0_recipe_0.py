from sci_tools import terminal
import os,zipfile
for scope in ["hcdr3","hcdr123"]:
    p="/home/boltzmann10/.sci/workspace/outputs/task014_%s/antibmpnn_results.zip"%scope
    print(scope, os.path.getsize(p))
    print(terminal("unzip -l %s | head -20"%p)["output"])