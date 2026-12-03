# Root cause: chain selection used FULL native heavy length (228) and picked antigen E (176).
# Fix: select chain by best identity to native VARIABLE-domain sequence prefix (first n_var), via quick alignment score.
p='code/W1_S2_convert.py'
s=open(p).read()
old="""        chains = parse_chains(designed)
        # choose designed chain matching native FULL heavy length
        native_h_len = len(h_ca)
        best = min(channels := list(chains.keys()), key=lambda ch: abs(len(chains[ch]) - native_h_len))
        res_list = chains[best]"""
new="""        chains = parse_chains(designed)
        # choose designed chain by alignment score of its sequence to the native variable-domain sequence
        native_var_seq = h_seq_full[:n_var]
        def chain_score(ch):
            sq = ''.join(SEQ3TO1.get(r[1], 'X') for r in chains[ch])
            mp = align_designed_to_native(sq, native_var_seq)
            return sum(1 for di, nj in enumerate(mp) if nj is not None and sq[di] == native_var_seq[nj])
        best = max(chains.keys(), key=chain_score)
        res_list = chains[best]"""
s=s.replace(old,new)
# remove now-duplicate native_var_seq definition later in body
s=s.replace("""        # map designed residues -> native full-chain index
        native_var_seq = h_seq_full[:n_var]
        mapping_var = align_designed_to_native(pred_seq, native_var_seq)""",
"""        # map designed residues -> native var-domain index (var prefix == full-chain index)
        mapping_var = align_designed_to_native(pred_seq, native_var_seq)""")
open(p,'w').write(s)
print('chain selection fixed')
