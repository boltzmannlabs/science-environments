from sci_tools import patch
p = "/home/boltzmann10/.sci/cache/scratch/boltz2_task002/analyze.py"
patch(p, "best=1e9; bp=None\n        for a1,r1 in dlist1:\n            p1=a1.coord\n            for a2,r2 in dlist2:\n                d=(p1-a2.coord).norm()",
         "best=1e9; bp=None\n        for a1,r1 in dlist1:\n            p1=np.asarray(a1.coord)\n            for a2,r2 in dlist2:\n                d=float(np.linalg.norm(p1-np.asarray(a2.coord)))")
patch(p, "for a,r in scfv_atoms:\n        for a2,r2 in pd_atoms:\n            if (a.coord-a2.coord).norm()<6.0:",
         "for a,r in scfv_atoms:\n        p1=np.asarray(a.coord)\n        for a2,r2 in pd_atoms:\n            if float(np.linalg.norm(p1-np.asarray(a2.coord)))<6.0:")
patch(p, "for a,r in scfv_atoms:\n        for a2,r2 in hot_atoms:\n            if (a.coord-a2.coord).norm()<4.5:",
         "for a,r in scfv_atoms:\n        p1=np.asarray(a.coord)\n        for a2,r2 in hot_atoms:\n            if float(np.linalg.norm(p1-np.asarray(a2.coord)))<4.5:")
patch(p, "for a,r in scfv_atoms:\n        p1=a.coord\n        for a2,r2 in pd_atoms:\n            if (p1-a2.coord).norm()<2.4: clashes+=1",
         "for a,r in scfv_atoms:\n        p1=np.asarray(a.coord)\n        for a2,r2 in pd_atoms:\n            if float(np.linalg.norm(p1-np.asarray(a2.coord)))<2.4: clashes+=1")
print("patched")
