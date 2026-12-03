
native_vh = "VQLVESGGGVVQPGRSLRLSCAASGFTFSSYGMHWVRQAPGKGLEWVAVIWYDGSNKFYEDSVKGRFTISRDNSKNTLYLQMDSLRAEDTAVYYCAREGAAVRSFYYSYYGMDVWGQGTTVTVSSA"
prefix, suffix = native_vh[:95], native_vh[114:]
native_vl = "SYELTQPPSVSVSPGQTASITCSGDKLGNKFTSWYQRKPGQSPVLVIYQDTKRPSGIPERFSGSTSGNTATLTISGTQAMDEADYYCQAWDSSTAWVFGGGTKLEVLGQPKAAPSVTLFPPSSEELQANKATLVCLISDFYPGAVTVAWKADSSPVKAGVETTTPSKQSNNKYAASSYLSLTPEQWKSHKSYSCQVTHEGSTVEKTVAPTEC"

new_cands = [
 ('cdr_gen_9','CDR_Generator/EvoDiff','AREGGHSWESCRGYRRRRY'),
 ('cdr_gen_21','CDR_Generator/EvoDiff','ARHIHIQRTDGYLQAKQTV'),
 ('cdr_gen_4','CDR_Generator/EvoDiff','ARRTTAQSEPAKEVKKASV'),
 ('agcdr_19','AgCDR-Diff+AntiBMPNN','GHVGSGVTFDDTSGKSYDK'),
 ('agcdr_16','AgCDR-Diff+AntiBMPNN','FSGNVQTRPDNSLKTSSSD'),
 ('agcdr_9','AgCDR-Diff+AntiBMPNN','AGTQTSSTGNKLAKSYTQE'),
]
# prior work full VH (from existing fasta)
prior = {
 'task004_sample1':'VQLVESGGGVVQPGRSLRLSCAASGFTFSSYGMHWVRQAPGKGLEWVAVIWYDGSNKFYEDSVKGRFTISRDNSKNTLYLQMDSLRAEDTAVYYCAVEGEPVSGFYYTYHGLWLWGQGTTVTVSSASTKGPSVFPLAPSSGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSHSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEP',
 'task004_sample6':'VQLVESGGGVVQPGRSLRLSCAASGFTFSSYGMHWVRQAPGKGLEWVAVIWYDGSNKFYEDSVKGRFTISRDNSKNTLYLQMDSLRAEDTAVYYCAVEGEPVSGFYYQYHGLSLWGQGTTVTVSSASTKGPSVFPLAPSSGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSHSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEP',
 'task004_sample9':'VQLVESGGGVVQPGRSLRLSCAASGFTFSSYGMHWVRQAPGKGLEWVAVIWYDGSNKFYEDSVKGRFTISRDNSKNTLYLQMDSLRAEDTAVYYCAAEGEPVSGFYYRYHGLFLWGQGTTVTVSSASTKGPSVFPLAPSSGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSHSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEP',
}

lines = []
# reference native
lines.append(">native_5BV7|chain=heavy|reference")
lines.append(native_vh)
lines.append(">native_5BV7|chain=light|reference")
lines.append(native_vl)
# prior work
for k,v in prior.items():
    lines.append(f">{k}|chain=heavy|ProteinMPNN+Boltz2")
    lines.append(v)
    lines.append(f">{k}|chain=light|ProteinMPNN+Boltz2")
    lines.append(native_vl)
# new candidates (full VH with CDR-H3 spliced; native VL)
for cid, wf, cdr in new_cands:
    vh = prefix + cdr + suffix
    lines.append(f">{cid}|chain=heavy|{wf}")
    lines.append(vh)
    lines.append(f">{cid}|chain=light|{wf}")
    lines.append(native_vl)

out = "\n".join(lines) + "\n"
path = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/sequences.fasta"
with open(path,'w') as f: f.write(out)
print(f"Wrote {len(lines)//2} antibody pairs to {path}")
# sanity check splice
vh = prefix + new_cands[0][2] + suffix
print("cdr_gen_9 VH CDR-H3 check:", vh[95:114])
