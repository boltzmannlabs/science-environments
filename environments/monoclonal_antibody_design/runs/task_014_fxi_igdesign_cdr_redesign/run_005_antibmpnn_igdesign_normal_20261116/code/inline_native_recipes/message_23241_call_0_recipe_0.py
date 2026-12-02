# structural PNG validation + render inspection of BOTH figures
from PIL import Image
import os
FIG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures"
for f in sorted(os.listdir(FIG)):
    im=Image.open(os.path.join(FIG,f)); im.load()
    px=im.convert("L"); w,hh=im.size
    import numpy as np
    a=np.array(px)
    nonwhite=(a<245).sum()/a.size
    # edge-ink check: any dark pixels in outermost 3px rows/cols = clipping risk
    edges=(a[:3,:]<200).sum()+(a[-3:,:]<200).sum()+(a[:,:3]<200).sum()+(a[:,-3:]<200).sum()
    print(f"{f}: {w}x{hh} mode={im.mode} ink={nonwhite:.3f} edge_ink_px={edges}")
