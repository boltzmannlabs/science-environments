import os
import shutil

RUN_DIR = os.getcwd()
os.makedirs("mdp", exist_ok=True)

mdp_files = {
    "minimization.mdp": """
; Minimization
integrator  = steep
nsteps      = 5000
emtol       = 1000
emstep      = 0.01
constraints = h-bonds
cutoff-scheme = Verlet
ns-type       = grid
cutoffs-pme   = 1.2
pbc           = xyz
coulombtype   = PME
rcoulomb      = 1.2
rvdw          = 1.2
nttc          = -1
ld_steps      = 0
dispersion_correction = F
nstenergy     = 1000
nstlog        = 1000
nstxout       = 5000
nstvout       = 0
nstcalclr     = -1
include       = protein.top
""",
    "nvt.mdp": """
; NVT equilibration
integrator  = sd
nsteps      = 50000
dt          = 0.002
constraints = h-bonds
constraint_algorithm = lincs
cutoff-scheme = Verlet
ns-type       = grid
cutoffs-pme   = 1.2
pbc           = xyz
coulombtype   = PME
rcoulomb      = 1.2
rvdw          = 1.2
couple-mols   = protein
couple_type   = v-rescale
tau_t         = 0.1
ref_t         = 300
pcoupl        = no
nstcomm       = 1000
nstenergy     = 1000
nstlog        = 1000
nstxout       = 5000
nstvout       = 0
nstcalclr     = -1
include       = protein.top
""",
    "npt.mdp": """
; NPT equilibration
integrator  = md
nsteps      = 50000
dt          = 0.002
constraints = h-bonds
constraint_algorithm = lincs
cutoff-scheme = Verlet
ns-type       = grid
cutoffs-pme   = 1.2
pbc           = xyz
coulombtype   = PME
rcoulomb      = 1.2
rvdw          = 1.2
couple-mols   = protein
couple_type   = v-rescale
tau_t         = 0.1
ref_t         = 300
pcoupl        = c-rescale
tau_p         = 0.5
ref_p         = 1.0
compressibility = 4.5e-5
nstcomm       = 1000
nstenergy     = 1000
nstlog        = 1000
nstxout       = 5000
nstvout       = 0
nstcalclr     = -1
include       = protein.top
""",
    "md.mdp": """
; Production MD
integrator  = md
nsteps      = 100000000
dt          = 0.002
constraints = h-bonds
constraint_algorithm = lincs
cutoff-scheme = Verlet
ns-type       = grid
cutoffs-pme   = 1.2
pbc           = xyz
coulombtype   = PME
rcoulomb      = 1.2
rvdw          = 1.2
couple-mols   = protein
couple_type   = v-rescale
tau_t         = 0.1
ref_t         = 300
pcoupl        = c-rescale
tau_p         = 0.5
ref_p         = 1.0
compressibility = 4.5e-5
nstcomm       = 1000
nstenergy     = 1000
nstlog        = 1000
nstxout       = 10000
nstvout       = 0
nstcalclr     = -1
include       = protein.top
""",
}

for name, content in mdp_files.items():
    with open(os.path.join(RUN_DIR, "mdp", name), "w") as f:
        f.write(content)
print("MDP files created")
