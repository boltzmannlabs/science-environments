import matplotlib
matplotlib.use("Agg")
import matplotlib.figure as mfig, matplotlib.text as mtext, matplotlib.pyplot as plt

report=[]
orig=mfig.Figure.savefig
def checked(self, fname, *a, **k):
    orig(self, fname, *a, **k)
    self.canvas.draw()
    r=self.canvas.get_renderer(); W,H=self.canvas.get_width_height()
    bad=[]
    for t in self.findobj(mtext.Text):
        s=t.get_text()
        if not s.strip() or not t.get_visible(): continue
        # skip artists of hidden axes (axis('off') children can stay 'visible' individually)
        ax=getattr(t,"axes",None)
        if ax is not None and not (ax.get_visible() and ax.axison): continue
        try: bb=t.get_window_extent(renderer=r)
        except Exception: continue
        if bb.x0<-0.5 or bb.y0<-0.5 or bb.x1>W+0.5 or bb.y1>H+0.5:
            bad.append((s[:45], round(bb.x0),round(bb.y0),round(bb.x1),round(bb.y1)))
    report.append((fname.split('/')[-1], W, H, bad))
mfig.Figure.savefig=checked
src=open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/make_figures.py").read()
exec(compile(src,"make_figures.py","exec"),{"__name__":"__main__"})
mfig.Figure.savefig=orig
ok=True
for name,w,h,bad in report:
    print(f"{name}: {w}x{h} — {'NO VISIBLE CLIPPED TEXT' if not bad else 'VISIBLE CLIPPING:'}")
    for s in bad: ok=False; print("   ", s)

# independent pixel evidence: 12px border bands on the real saved PNGs
from PIL import Image
import numpy as np, os
FIG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures"
for f in sorted(os.listdir(FIG)):
    a=np.array(Image.open(os.path.join(FIG,f)).convert("L"))
    band=12
    dark=(a[:band,:]<200).sum()+(a[-band:,:]<200).sum()+(a[:,:band]<200).sum()+(a[:,-band:]<200).sum()
    print(f"{f}: 12px-border dark pixels = {dark}")
print("VERDICT:", "PASS" if ok else "FAIL")
