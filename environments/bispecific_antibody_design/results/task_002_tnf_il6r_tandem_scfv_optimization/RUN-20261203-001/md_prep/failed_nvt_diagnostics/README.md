# NVT failure diagnostics — task_002 / RUN-20261203-001

NVT fails at steps 0-2: "One or more water molecules can not be settled" + LINCS bond
rotations > 90 deg on protein C-H bonds (THR342, LYS418, GLU127; constrained length
0.109 nm, current 0.114-0.135 nm).

Ruled out (with evidence): box atom overlaps (<0.06 nm: none; mindist.log);
ion-protein clashes (min 0.625 nm); topology/coordinate mismatch (counts consistent
after clean rebuild); position restraints (fails without); timestep (fails at 1 fs).
Untried hypotheses: tighter EM (emtol 50) before NVT; staged restrained minimization;
alternate water model. Logs: grompp_*.log, em.log, nvt_run.log, nvt.log, nvt.err.
