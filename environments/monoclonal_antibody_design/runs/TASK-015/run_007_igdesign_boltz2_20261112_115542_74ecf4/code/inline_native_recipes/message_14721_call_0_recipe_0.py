# fix: native_cdrs spans are 0-INDEXED -> 1-based +1 for every CDR; also fix the slice used for cdr_seqs reporting
src = open("compute_rmsd2.py").read()
src = src.replace('CDRS = {"hcdr1": range(25, 33), "hcdr2": range(50, 58), "hcdr3": range(96, 108)}  # native 1-based spans',
                  'CDRS = {"hcdr1": range(26, 34), "hcdr2": range(51, 59), "hcdr3": range(97, 109)}  # native 1-based = 0-based+1')
open("compute_rmsd2.py","w").write(src)
print("patched")
