import pandas as pd
d = pd.read_csv('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/raw/antibmpnn_results.csv')
h0 = d.iloc[0].heavy_chain; l0 = d.iloc[0].light_chain
print('H len:', len(h0), 'L len:', len(l0))
print('H:', h0)
print('L:', l0)
nat_h = 'QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS'
nat_l = 'QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYPREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGEC'
print('H is prefix of native H:', nat_h.startswith(h0), '| L prefix of native L:', nat_l.startswith(l0))
