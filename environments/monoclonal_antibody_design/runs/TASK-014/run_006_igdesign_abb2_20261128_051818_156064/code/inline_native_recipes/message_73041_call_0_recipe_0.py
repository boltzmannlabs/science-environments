from sci_tools import terminal
cmd="""env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/envs/rl_structure/bin/python -c "
import ImmuneBuilder, os
print('pkg', ImmuneBuilder.__file__)
import ImmuneBuilder.ABodyBuilder2 as a
print('module', a.__file__)
"
"""
print(terminal(cmd)["output"][:2000])
print(terminal("find /home/boltzmann10/anaconda3/envs/rl_structure -path '*ImmuneBuilder*' -type f \\( -name '*.pkl' -o -name '*.pt' -o -name '*.ckpt' \\) -printf '%p %s\\n' 2>/dev/null | head -20")["output"])