import ImmuneBuilder, os, glob
p=os.path.dirname(ImmuneBuilder.__file__)
print('IB',p)
import ImmuneBuilder.ABodyBuilder2 as ab
print('AB2 file',ab.__file__)
d=os.path.dirname(ab.__file__)
print('weights',glob.glob(d+'/**/*',recursive=True)[:25])
