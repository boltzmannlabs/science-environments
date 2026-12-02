# remove the accidental broken line in build_bundle_parts.py
p='code/build_bundle_parts.py'
s=open(p).read()
s=s.replace("""        vh = NATIVE_VH
        for r,(a,b) in aar_masks().items() if False else {}:
            pass
        masks = {'hcdr1':(24,31),'hcdr2':(49,56),'hcdr3':(95,102)}""","""        vh = NATIVE_VH
        masks = {'hcdr1':(24,31),'hcdr2':(49,56),'hcdr3':(95,102)}""")
open(p,'w').write(s)
print('cleaned')
