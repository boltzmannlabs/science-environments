# patch the reader: candidates key + interface preserved
import re
src = open("task009_r1_v2_metrics.py").read()
src = src.replace('om["samples"][c]', 'om["candidates"][c]')
src = src.replace('samples = {}', 'samples = {}  # keyed like original: candidates')
src = src.replace('"samples": samples,', '"candidates": samples,')
open("task009_r1_v2_metrics.py", "w").write(src)
print("patched")
