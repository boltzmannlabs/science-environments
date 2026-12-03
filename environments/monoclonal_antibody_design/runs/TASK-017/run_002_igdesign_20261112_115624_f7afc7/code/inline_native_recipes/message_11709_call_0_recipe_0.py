from sci_tools import terminal
# Create directory structure
out = terminal("""BASE=/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design
TASK=task_017_tnfrsf9_igdesign_cdr_redesign
RUN=20261112_tnfrsf9_igdesign_reconstruction
mkdir -p $BASE/src/$TASK/{code,runs/$RUN/{inputs,configs,logs}}
mkdir -p $BASE/results/$TASK/$RUN/{structures,evidence/{raw,reference,mappings}}
echo 'Structure created:'
find $BASE/src/$TASK $BASE/results/$TASK -type d | sort
# Copy reference structure and CSV into the run inputs
cp /home/boltzmann10/.sci/cache/scratch/tnfrsf9/6MI2.pdb $BASE/src/$TASK/runs/$RUN/inputs/reference_structure_6MI2.pdb
cp /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/data/Utomilumab-TNFRSF9.csv $BASE/src/$TASK/runs/$RUN/inputs/Utomilumab-TNFRSF9.csv
echo 'Inputs copied.'""")
print(out["output"][:3000])
