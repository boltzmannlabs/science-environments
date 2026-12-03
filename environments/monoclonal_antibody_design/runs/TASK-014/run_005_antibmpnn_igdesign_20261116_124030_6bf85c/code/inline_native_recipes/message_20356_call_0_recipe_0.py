# Verify Osocimab CDR positions in the VH domain (from 6hhc_remap + CSV native CDRs)
vh="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSSASTKGPSVFPLAPGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEPK"
# note: 6hhc VH chain starts at res 1 = E (EVQL...) but PDB numbering range 1..221 with unique 214 => some gaps; IgDesign zero-based positions on the truncated variable domain
vhvd=vh[:120]
for name,cdr in [("hcdr1","GFTFSQYG"),("hcdr2","IGPSGGST"),("hcdr3","TRGGPYYYYGMDV")]:
    i=vhvd.find(cdr)
    print(name, cdr, "found at 0-based", i, "-", i+len(cdr)-1)
print("len VH variable (120):", len(vhvd))
