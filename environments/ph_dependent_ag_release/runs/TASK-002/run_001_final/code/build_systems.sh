#!/usr/bin/env bash
# Build 10 pH-specific systems: pdb2gmx -> editconf(15A) -> solvate -> ions -> minimize.
set +u
ROOT="/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z"
SYS="$ROOT/07_systems"
mkdir -p "$SYS"
source /home/<original-execution-host>/anaconda3/etc/profile.d/conda.sh
conda activate gmxph_plumed

cat > /tmp/ions2.mdp <<'EOF'
integrator=steep
nsteps=0
cutoff-scheme=Verlet
nstlist=10
coulombtype=PME
rcoulomb=1.0
rvdw=1.0
pbc=xyz
EOF
cat > /tmp/min2.mdp <<'EOF'
integrator=steep
nsteps=5000
emtol=100
constraints=h-bonds
cutoff-scheme=Verlet
nstlist=10
coulombtype=PME
rcoulomb=1.0
rvdw=1.0
pbc=xyz
EOF

for member in parent T89D Q90E I93H Q90E_I93H; do
  for cond in ph74 ph50; do
    key="${member}_${cond}"
    d="$SYS/$key"
    mkdir -p "$d"; cd "$d"
    echo "=== $key ==="
    printf '1\n1\n1\n1\n' | gmx pdb2gmx -f "$ROOT/05_ph_pdbs/${key}.pdb" -o protein.gro -p topol.top -ff amber14sb -water spc -ignh -ter >/dev/null 2>&1 || { echo "pdb2gmx FAIL $key"; continue; }
    gmx editconf -f protein.gro -o box.gro -bt cubic -d 1.5 >/dev/null 2>&1
    gmx solvate -cp box.gro -p topol.top -o solv.gro >/dev/null 2>&1
    cp topol.top ions.top
    gmx grompp -maxwarn 5 -f /tmp/ions2.mdp -c solv.gro -p ions.top -o ions.tpr >/dev/null 2>&1
    echo "SOL" | gmx genion -s ions.tpr -p ions.top -o ions.gro -pname NA -nname CL -neutral >/dev/null 2>&1
    gmx grompp -maxwarn 5 -f /tmp/min2.mdp -c ions.gro -p ions.top -o min.tpr >/dev/null 2>&1
    gmx mdrun -deffnm min -nb cpu -ntomp 16 -ntmpi 1 >/dev/null 2>&1
    cp min.gro ions.gro  # use minimized coordinates for OpenMM
    echo "$key prepared: $(ls ions.gro ions.top 2>/dev/null | wc -l) files"
  done
done
echo DONE
