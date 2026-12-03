# Check: does the framework PDB need its CDRs DELETED (gaps) so _merge_framework_cdr inserts virtual CDRs?
# From code: it finds gaps in res_ids and inserts virtual CDR residues there.
# So we must prepare a framework PDB = 3EAK A 1-127 with residues 26-35, 55-60, 102-117 REMOVED.
# Then gaps appear at exactly the task CDR spans, and virtual CDRs with sampled lengths are inserted.
print("framework input must have CDR-span residues removed; virtual CDRs are inserted at the gaps")
