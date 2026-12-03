# mask_check.py -- count IgDesign-visible tokens for HCDR123 masks (0-based positions in the truncated variable domain)
# batch tokenized_sequences = light + heavy + antigen-crop (PdbAntibodyDataset chains order: heavy, light? -> check get_item)
# From pdb_antibody get_item: item['chains'] order = heavy, light, antigens (add_immunoglobulin for heavy then light)
# BUT chain order in concat = [heavy, light] + antigens? add_immunoglobulin called for ('heavy','light') in order, then add_antigens.
# However task_015 wrapper computed light_offset = (chain_ids==0).sum() -> light first. Verify at runtime instead.
# Token budget only:
hcdr1 = list(range(25,33)); hcdr2 = list(range(50,58)); hcdr3 = list(range(96,111))
print("hcdr1 len", len(hcdr1), "hcdr2", len(hcdr2), "hcdr3", len(hcdr3))
print("total VH domain 122; VL 107; crop 200 -> LM sees", 122+107+200, "tokens < 1024 OK")
