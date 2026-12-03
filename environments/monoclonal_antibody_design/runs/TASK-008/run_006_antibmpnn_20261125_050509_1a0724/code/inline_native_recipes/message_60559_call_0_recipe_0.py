from sci_tools import terminal
SRC='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
out=terminal(f'find {SRC} -type f | sort')
print(out['output'][:3000])
out2=terminal(f'grep -rlE "nxst|pI|MW|ProteinAnalysis|noncanonical|developab|liabilit" {SRC} 2>/dev/null')
print("=== files mentioning liability computation ===")
print(out2['output'][:2000])
