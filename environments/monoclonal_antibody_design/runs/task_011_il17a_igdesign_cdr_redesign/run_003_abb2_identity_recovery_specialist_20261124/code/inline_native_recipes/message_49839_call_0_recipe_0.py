# The model has NATIVE HCDR3 - that means the job doc 6b05a6bc... is actually the native seq!
# Check: which submission had the native seq? The FIRST submission 6b05a633 (failed, excluded) was native.
# But 6b05a6bc was submitted with hcdr3_top1 VH... Let me check what I actually submitted.
# I submitted: job b9cca3 = ARDIGGFGEFYWNFGL? Let me re-check the submitted payload for 6b05a6bc.
# From the transcript: b9cca3 payload VH CDR3 was "...CARDIGGFGEFYWNFGLWG..." -> that IS native!
print("Analysis: doc 6b05a6bc (b9cca3) was submitted with the NATIVE VH, not hcdr3_top1.")
print("The hcdr3_top1 VH (ARDLGGAGQYYFVFDL) was never submitted: my two corrupted attempts (f6a9d6, 721003) were excluded.")
print("Actions: 1) relabel 6b05a6bc as native_reference_duplicate? NO - we already have native 6b05b0b5.")
print("2) Submit hcdr3_top1 properly now.")
