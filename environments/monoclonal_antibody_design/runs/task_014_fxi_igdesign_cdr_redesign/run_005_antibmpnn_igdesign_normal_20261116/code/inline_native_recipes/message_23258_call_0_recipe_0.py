import matplotlib
matplotlib.use("Agg")
import matplotlib.figure as mfig
import matplotlib.pyplot as plt

report=[]
orig=mfig.Figure.savefig
def checked(self, fname, *a, **k):
    orig(self, fname, *a, **k)   # real write
    self.canvas.draw()
    r=self.canvas.get_renderer(); W,H=self.get_size_inches()*self.dpi
    bad=[]
    for t in self.findobj(matplotlib.text.Text):
        s=t.get_text()
        if not s.strip(): continue
        try: bb=t.get_window_extent(renderer=r)
        except Exception: continue
        if bb.x0<-1 or bb.y0<-1 or bb.x1>W+1 or bb.y1>H+1:
            bad.append((s[:40], round(bb.x0),round(bb.y0),round(bb.x1),round(bb.y1)))
    report.append((fname.split('/')[-1], int(W), int(H), bad))
mfig.Figure.savefig=checked
src=open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/make_figures.py").read()
exec(compile(src, "make_figures.py", "exec"), {"__name__":"__main__"})
mfig.Figure.savefig=orig
for name,w,h,bad in report:
    print(f"{name}: canvas {w}x{h} — {'NO CLIPPED TEXT' if not bad else 'CLIPPED:'}")
    for s in bad: print("   CLIPPED:", s)
# also verify the right-panel title string is two lines (wrapped) in the saved code
import re
m=re.search(r'ax2\.set_title\("([^"]+)"', src)
print("right-panel title literal:", repr(m.group(1)))
