import sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_20261122T130920Z/tools/IgGM')
from IgGM.protein.parser.pdb_parser import PdbParser
ant='/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/inputs/8tbq_vista_antigen_only.pdb'
seq='FKVATPYSLYVCPEGQNVTLTCRLLGPVDKGHDVTFYKTWYRSSRGEVQTCSERRPIRQLTFQDLHLHHGGHQAAQTSHDLAQRHGLESASDHHGNFSITMRNLTLLDSGLYCCLVVEIRHHHSEHRVHGAMELQVQTGKDAPSNCVVYPSS'
aa,cord,cmsk,_,_=PdbParser.load(ant,chain_id='A',aa_seq=seq)
print('len aa_seq returned',len(aa))
print('aa string:',aa)
print('expected author start 33; index of 86 ->',86-33+1 if aa[0]=='F' else '?')
