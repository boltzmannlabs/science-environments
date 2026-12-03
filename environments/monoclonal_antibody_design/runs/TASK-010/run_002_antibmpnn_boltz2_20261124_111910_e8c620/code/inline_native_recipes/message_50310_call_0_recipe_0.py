p='code/P4_converter_build.py'
s=open(p).read()
# no_contact defined in the assert block AFTER report dict? Reorder: compute before report.
import re
# extract the relaxed/no_contact lines
block='''relaxed_pass = all(
    v.get("aar") == 1.0 and abs(v.get("rmsd", 9)) < 1e-5 and abs(v.get("epitope_f1", 0) - 1.0) < 1e-9
    and not ("error" in v) for v in results.values())
no_contact = [k for k, v in results.items() if v.get("caar") == 0.0 and v.get("fnat") == 0.0 and "error" not in v]
assert relaxed_pass, "strict positive control failures beyond zero-native-contact complexes"
print("zero-native-H3-contact complexes (caar/fnat undefined at source):", no_contact)'''
s=s.replace(block+'\n','')  # remove from after-report position
# insert before report dict
anchor='report = {'
s=s.replace(anchor, block+'\n\n'+anchor, 1)
open(p,'w').write(s)
print('reordered')
