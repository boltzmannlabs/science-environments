
# Native CDR-H3 VH positions 96-114 (1-indexed). Contact residues VH 102-108 (PDB 103-109).
native = "AREGAAVRSFYYSYYGMDV"  # VH[95:114] 0-indexed
# contact positions in CDR-H3 local coords (0-indexed): VH 102-108 = local 6-12
contact_local = list(range(6,13))  # 0-indexed local positions
native_contacts = [native[i] for i in contact_local]
print("Native contacts (local 6-12):", native_contacts)

cands = {
 'cdr_gen_9':'AREGGHSWESCRGYRRRRY',
 'cdr_gen_21':'ARHIHIQRTDGYLQAKQTV',
 'cdr_gen_4':'ARRTTAQSEPAKEVKKASV',
 'agcdr_19':'GHVGSGVTFDDTSGKSYDK',
 'agcdr_16':'FSGNVQTRPDNSLKTSSSD',
 'agcdr_9':'AGTQTSSTGNKLAKSYTQE',
}
for k,s in cands.items():
    assert len(s)==19, (k,len(s))
    matches = sum(1 for i in contact_local if s[i]==native_contacts[i])
    print(f"{k}: {s} CAAR={matches}/7={matches/7:.4f}")
