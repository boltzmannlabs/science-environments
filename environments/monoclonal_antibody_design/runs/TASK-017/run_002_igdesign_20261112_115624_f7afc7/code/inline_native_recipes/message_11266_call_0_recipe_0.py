from sci_tools import terminal

# Check if Utomilumab CSV exists in working tree, and restore from git if deleted
out = terminal("""cd /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify 2>/dev/null; cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
ls -la data/Utomilumab-TNFRSF9.csv 2>/dev/null || echo 'MISSING in worktree'
git show HEAD:data/Utomilumab-TNFRSF9.csv | sha256sum
git checkout HEAD -- data/Utomilumab-TNFRSF9.csv && echo RESTORED && sha256sum data/Utomilumab-TNFRSF9.csv""")
print(out["output"])
