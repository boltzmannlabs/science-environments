#!/usr/bin/env bash
# Reusable GROMACS MD system-preparation pipeline for a repaired complex PDB.
# Steps: pdb2gmx -> editconf -> solvate -> grompp+mdrun (EM) -> genion.
#
# Usage: prep_md_system.sh <fixed_complex.pdb> <outdir> [forcefield] [water]
# Requires: gmx on PATH (or set GMX), pdb2gmx-compatible force field.
set -euo pipefail

PDB="${1:?usage: prep_md_system.sh <fixed_complex.pdb> <outdir> [forcefield] [water]}"
OUT="${2:?usage: prep_md_system.sh <fixed_complex.pdb> <outdir> [forcefield] [water]}"
FF="${3:-amber99sb-ildn}"
WATER="${4:-tip3p}"
GMX="${GMX:-gmx}"
BOX_DIST=1.0      # nm minimum distance to box edge
ION_CONC=0.15     # mol/L NaCl
EMSTEPS=50000
EMTOL=250.0

mkdir -p "$OUT"
cd "$OUT"

echo "== pdb2gmx ($FF / $WATER) =="
"$GMX" pdb2gmx -f "$PDB" -o conf.gro -p top.top -ff "$FF" -water "$WATER" -ignh \
    > pdb2gmx.log 2>&1

echo "== editconf (dodecahedron, $BOX_DIST nm) =="
"$GMX" editconf -f conf.gro -o box.gro -bt dodecahedron -d "$BOX_DIST" \
    > editconf.log 2>&1

echo "== solvate =="
"$GMX" solvate -cp box.gro -cs spc216.gro -o solv.gro -p top.top \
    > solvate.log 2>&1

echo "== energy minimization (EMTOL $EMTOL) =="
cat > minim.mdp <<EOF
integrator          = steep
emtol               = $EMTOL
emstep              = 0.01
nsteps              = $EMSTEPS
cutoff-scheme       = Verlet
coulombtype         = PME
rcoulomb            = 1.0
rvdw                = 1.0
constraints         = none
pbc                 = xyz
EOF
"$GMX" grompp -f minim.mdp -c solv.gro -p top.top -o em.tpr -maxwarn 3 \
    > grompp_em.log 2>&1
"$GMX" mdrun -deffnm em -ntmpi 1 > em.log 2>&1

echo "== genion ($ION_CONC M NaCl, neutral) =="
cp top.top top_ions.top
echo SOL | "$GMX" genion -s em.tpr -o ions.gro -p top_ions.top \
    -pname NA -nname CL -neutral -conc "$ION_CONC" > genion.log 2>&1

echo "== done: $OUT =="
grep -E "converged|Maximum force" em.log | tail -2 || true