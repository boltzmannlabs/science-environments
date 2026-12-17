#!/usr/bin/env bash
set -euo pipefail
export GMX_MAX_THREADS=24
ROOT="/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z"
PANEL="$ROOT/01_panel_fixed"
SUFFIX="_fixed"
PHYS="$ROOT/02_physics"
mkdir -p "$PHYS"

cat > /tmp/minim.mdp <<'EOF'
integrator  = steep
nsteps      = 50000
emstep      = 0.01
constraints = h-bonds
cutoff-scheme = Verlet
nstlist     = 10
coulombtype = PME
rcoulomb    = 1.2
rvdw        = 1.2
pbc         = xyz
gen_vel     = no
EOF
cat > /tmp/ions.mdp <<'EOF'
integrator  = steep
nsteps      = 0
cutoff-scheme = Verlet
nstlist     = 10
coulombtype = PME
rcoulomb    = 1.2
rvdw        = 1.2
pbc         = xyz
EOF
cat > /tmp/nvt.mdp <<'EOF'
integrator  = md
nsteps      = 50000
dt          = 0.002
constraints = h-bonds
cutoff-scheme = Verlet
nstlist     = 10
coulombtype = PME
rcoulomb    = 1.2
rvdw        = 1.2
pbc         = xyz
tcoupl      = v-rescale
tc-grps     = Protein Non-Protein
tau_t       = 0.1 0.1
ref_t       = 300 300
gen_vel     = no
nstxout     = 1000
nstenergy   = 1000
EOF
cat > /tmp/npt.mdp <<'EOF'
integrator  = md
nsteps      = 100000
dt          = 0.002
constraints = h-bonds
cutoff-scheme = Verlet
nstlist     = 10
coulombtype = PME
rcoulomb    = 1.2
rvdw        = 1.2
pbc         = xyz
tcoupl      = v-rescale
tc-grps     = Protein Non-Protein
tau_t       = 0.1 0.1
ref_t       = 300 300
pcoupl      = Parrinello-Rahman
pcoupltype  = isotropic
tau_p       = 2.0
ref_p       = 1.0
compressibility = 4.5e-5
gen_vel     = no
nstxout     = 1000
nstenergy   = 1000
EOF

for member in parent T89D Q90E I93H Q90E_I93H; do
  d="$PHYS/$member"; mkdir -p "$d"; cd "$d"
  log="$d/prep.log"
  echo "=== $member ===" | tee "$log"

  gmx pdb2gmx -f "$PANEL/${member}${SUFFIX}.pdb" -o protein.gro -ff amber14sb -water spc -ignh -ter >> "$log" 2>&1 || { echo "pdb2gmx FAILED for $member"; continue; }
  gmx editconf -f protein.gro -o protein_box.gro -bt cubic -d 1.5 >> "$log" 2>&1
  gmx solvate -cp protein_box.gro -p topol.top -o solv.gro >> "$log" 2>&1
  cp topol.top solv.top

  cp /tmp/ions.mdp .
  gmx grompp -maxwarn 3 -f ions.mdp -c solv.gro -p solv.top -o ions.tpr >> "$log" 2>&1
  echo "SOL" | gmx genion -s ions.tpr -p solv.top -o ions.gro -pname NA -nname CL -neutral >> "$log" 2>&1

  cp /tmp/minim.mdp .
  gmx grompp -maxwarn 3 -f minim.mdp -c ions.gro -p solv.top -o minim.tpr >> "$log" 2>&1
  gmx mdrun -deffnm minim -nb cpu -ntomp 24 >> "$log" 2>&1

  cp /tmp/nvt.mdp .
  gmx grompp -maxwarn 3 -f nvt.mdp -c minim.gro -r minim.gro -p solv.top -o nvt.tpr >> "$log" 2>&1
  gmx mdrun -deffnm nvt -nb cpu -ntomp 24 -ntmpi 1 >> "$log" 2>&1

  cp /tmp/npt.mdp .
  gmx grompp -maxwarn 3 -f npt.mdp -c nvt.gro -r nvt.gro -p solv.top -o npt.tpr >> "$log" 2>&1
  gmx mdrun -deffnm npt -nb cpu -ntomp 24 -ntmpi 1 >> "$log" 2>&1

  echo "$member: preparation complete" | tee -a "$log"
done
echo "All systems prepared in $PHYS"
