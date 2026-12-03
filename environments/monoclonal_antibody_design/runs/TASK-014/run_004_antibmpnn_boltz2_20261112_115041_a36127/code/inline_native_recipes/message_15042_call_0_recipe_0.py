# The parse split(":") must handle the double-colon format; test exact line
line = "[++] Predicted binding affinity (kcal.mol-1):    -11.3"
v = float(line.split(":", 1)[1].split("kcal")[0].strip())
print("parsed:", v)
# so split(":")[1] had index 1 = first colon group. Fix: use split(":",1)
# In the script: l.split(":")[1] -> for '##...## Predicted binding affinity (kcal.mol-1):    -11.3'
# split(":") gives ['[++] Predicted binding affinity (kcal.mol-1', '    -11.3']? test
print(line.split(":"))