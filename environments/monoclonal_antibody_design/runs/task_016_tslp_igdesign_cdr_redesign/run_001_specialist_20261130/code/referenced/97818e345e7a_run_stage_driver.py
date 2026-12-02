#!/usr/bin/env python3
"""Compatibility entry point registered in the frozen stage manifest.

Delegates to the task-owned driver at
<task_root>/code/stage_driver.py.  Kept at the originally planned absolute path
so no frozen ledger record has to be rewritten.
"""
import sys
from pathlib import Path

TASK_ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z')

def main():
    args = sys.argv[1:]
    if args and args[0] == '--stage':
        stage = args[1]
    else:
        stage = args[0] if args else ''
    sys.argv = [str(TASK_ROOT/'code/stage_driver.py'), stage] + args[2:]
    sys.path.insert(0, str(TASK_ROOT/'code'))
    import stage_driver
    stage_driver.main()

if __name__ == '__main__':
    main()
