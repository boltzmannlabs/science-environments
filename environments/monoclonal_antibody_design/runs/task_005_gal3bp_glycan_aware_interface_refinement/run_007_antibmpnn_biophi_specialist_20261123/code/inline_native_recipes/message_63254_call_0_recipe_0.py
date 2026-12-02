from sci_tools import search_files
hdr="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime"
r=search_files(pattern="required_outputs|task meta|canonical_correction|amend.*task",path=hdr,file_glob="*.md",output_mode="content",context=2)
print(str(r)[:6000])