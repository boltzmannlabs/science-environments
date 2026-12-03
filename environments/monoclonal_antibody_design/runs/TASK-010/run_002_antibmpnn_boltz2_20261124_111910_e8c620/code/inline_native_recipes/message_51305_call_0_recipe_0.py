# The alignment maps designed->FULL 199-length seq but designed covers only var domain (112).
# The global aligner forces end-to-end alignment, degrading var-domain mapping. Fix: align designed vs native VAR DOMAIN (first n_var).
p='code/W1_S2_convert.py'
s=open(p).read()
s=s.replace('        mapping = align_designed_to_native(pred_seq, h_seq_full)',
'''        native_var_seq = h_seq_full[:n_var]
        mapping_var = align_designed_to_native(pred_seq, native_var_seq)
        mapping = [ (nj if nj is not None else None) for nj in mapping_var ]  # var-domain index == full-chain index for first n_var''')
open(p,'w').write(s)
print('aligned to var domain')
