# Check: does the validate path allow validating the BLOCKED original directly (manual-kind exempt from reconcile?) and can 'block' be undone by re-scheduling?
# block set state='blocked'. scheduler only launches 'planned'. Is there an unblock? Search CLI actions.
src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("elif a.action=='block'")
print(src[i:i+400])
# also check the validate guard: 'validating' or manual+planned only. Blocked is neither. 
# BUT: what set e-benchmark-csv to validating? The scheduler ran it (receipt 5bf63a33 exit 0) -> reconcile set 'validating'. THEN I blocked it (mistake - it was validating, block allowed non-running states). 
# Is there a way back to validating? reconcile only handles launching/running. Hmm.
# Check the events: the block event exists. No unblock API. The runtime treats blocked as needing replacement.
print("---")
# What if the replacement v2 uses DISTINCT paths and then ANOTHER replacement of v2 (once blocked) could reuse canonical? Same scan issue.
# The real escape: replace the ORIGINAL with a v2 that keeps canonical paths for the 5 deliverables but the collision scan only triggers on paths ALSO in other stages. The original IS the stage being replaced (exempt via resolved==stage_id IF archive flag set, but then invalidate event required). The invalidate event requires completed. Dead.
# Alternative: does 'validate' work on blocked? No.
# CONCLUSION: runtime edge case. Record precisely.
print("edge case confirmed")