# quick fix of the two type-narrowing spots (d["body"] may be int-like) by defensive str()
import re
p = "code/stage5_prodigy.py"
s = open(p).read()
s = s.replace('d.get("body", "").find("running") < 0', 'str(d.get("body", "")).find("running") < 0')
s = s.replace('for art_name, art in od.items():', 'for art_name, art in (od.items() if isinstance(od, dict) else []):')
open(p, "w").write(s)
print("patched")
