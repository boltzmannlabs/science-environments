from sci_tools import terminal
C="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign"
r=terminal(f"grep -rn 'def families\\|def session_info\\|delegate_task\\|session_id' {C}/../../ --include='native*.py' 2>/dev/null | head -20; echo '=== find native module ==='; find /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture -name 'native*.py' -o -name '*native*.py' | head")
print(r["output"][:3000])
