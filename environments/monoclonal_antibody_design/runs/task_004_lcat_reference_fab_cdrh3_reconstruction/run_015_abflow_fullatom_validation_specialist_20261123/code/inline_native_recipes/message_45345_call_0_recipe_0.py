# fingerprint is UNIQUE and computed from the spec's scientific identity (not id/outputs).
# My replacement differs from the original only in id/outputs -> same fingerprint -> IntegrityError.
# Look at _spec fingerprint computation to see which fields count.
src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i=src.find('def _spec')
seg=src[i:i+2500]
j=seg.find('fp_spec')
print(seg[max(0,j-900):j+400])
