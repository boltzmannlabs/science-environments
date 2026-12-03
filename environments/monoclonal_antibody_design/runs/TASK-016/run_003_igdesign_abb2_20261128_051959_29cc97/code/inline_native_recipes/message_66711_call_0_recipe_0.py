from Bio.PDB import MMCIFParser, PDBIO
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
st=MMCIFParser(QUIET=True).get_structure('5J13', f'{RUN}/inputs/5J13.cif')
io=PDBIO()
io.set_structure(st)
class Keep:
    def accept_model(self, m): return m.id==0
    def accept_chain(self, c): return c.id in ('A','B','C')
    def accept_residue(self, r): return not r.is_hetatm() and r.id[0]==' '
    def accept_atom(self, a): return not a.is_disordered() or a.altloc in ('A',' ')
io.save(f'{RUN}/inputs/5J13.pdb', select=Keep())
