from sci_tools import terminal
import importlib.util, json, sys
from pathlib import Path
ARCH=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture")
TRANSPORT=ARCH.parent/"fresh_mab_campaign_20261120T071458Z/monitor"
sys.path.insert(0,str(TRANSPORT))
import native_helpers as native
spec=importlib.util.spec_from_file_location("ctrl",ARCH/"native_campaign/controller.py")
ctrl=importlib.util.module_from_spec(spec); spec.loader.exec_module(ctrl)
import sqlite3
home=Path("/home/boltzmann10/.sci")
with closing(sqlite3.connect(home/"state.db" if (home/"state.db").exists() else home/"state_v2.db")) as db:
    pass
# find the actual db path used by controller
r=terminal(f"grep -n 'state.db\\|sqlite3.connect\\|DB' /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor/native_helpers.py | head")
print(r["output"])
