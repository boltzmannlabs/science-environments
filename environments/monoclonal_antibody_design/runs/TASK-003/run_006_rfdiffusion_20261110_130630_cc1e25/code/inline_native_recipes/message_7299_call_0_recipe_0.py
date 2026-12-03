import json
for e in [1,2]:
    d=json.load(open(f'/home/boltzmann10/.sci/cache/scratch/4zqk_e{e}.json'))
    poly=d['entity_poly']
    print(f"--- entity {e} ---")
    print('type:', poly.get('rcsb_entity_polymer_type'))
    print('n monomers:', poly.get('nstd_monomer'))
    ids=d.get('rcsb_polymer_entity_container_identifiers',{})
    print('pdbx_strand_id:', ids.get('pdbx_strand_id_in_detail'))
    print('uniprot:', ids.get('uniprot_ids'))
    print('pdbx_description:', ids.get('pdbx_description'))
    seq=poly.get('pdbx_seq_one_letter_code_can','')
    print('seq:', seq)
    # muts
    print('pdbx_seq_diff:', d.get('rcsb_polymer_entity',{}).get('pdbx_seq_one_letter_code_can','')[:0] or 'n/a')
