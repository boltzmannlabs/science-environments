from sci_tools import terminal
# Check accelerate + extract hyper_parameters from the checkpoint without materializing tensors
script = r'''
import zipfile, pickle, io, sys
import torch
print("accelerate:", end=" ")
try:
    import accelerate; print(accelerate.__version__)
except Exception as e:
    print("MISSING", e)
# Lightning ckpt is a zip; state in archive/, metadata pickle at top
z = zipfile.ZipFile("/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt")
names = z.namelist()
print("zip entries:", names[:10], "... total", len(names))
# find the pickle that holds hyper_parameters (lightning stores in 'archive/data.pkl' or top data.pkl)
cands = [n for n in names if n.endswith('.pkl')]
print("pkl entries:", cands)
# Custom unpickler that only rebuilds plain dicts/strs, drops tensor storages
class Lite(pickle.Unpickler):
    def find_class(self, mod, name):
        return lambda *a, **k: ("DROPPED", mod, name)
    def persistent_load(self, pid):
        return "DROPPED_STORAGE"
data = z.read(cands[0]) if cands else None
if data is not None:
    try:
        obj = Lite(io.BytesIO(data)).load()
        hp = obj.get("hyper_parameters", {})
        print("pretrained_language_model_name_or_path:", hp.get("pretrained_language_model_name_or_path"))
        print("region_order:", hp.get("region_order"))
        print("n_recycles:", hp.get("n_recycles"), "only_pmpnn:", hp.get("only_pmpnn"))
        print("freeze_language_model:", hp.get("freeze_language_model"))
    except Exception as e:
        print("lite-unpickle failed:", repr(e))
'''
open("/home/boltzmann10/.sci/cache/scratch/tnfrsf9/inspect_ckpt.py","w").write(script)
out = terminal("/home/boltzmann10/anaconda3/envs/igdesign/bin/python /home/boltzmann10/.sci/cache/scratch/tnfrsf9/inspect_ckpt.py 2>&1")
print(out["output"][:2000])
