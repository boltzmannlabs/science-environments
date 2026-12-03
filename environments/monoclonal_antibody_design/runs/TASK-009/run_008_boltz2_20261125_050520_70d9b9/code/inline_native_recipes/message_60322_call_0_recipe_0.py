from sci_tools import search_files, read_file
r=search_files(pattern="*handoff*schema*", target="files", path="/home/boltzmann10/.sci", limit=50)
print(r)
r2=search_files(pattern="research-handoff.schema.json", target="files", path="/home/boltzmann10", limit=50)
print(r2)
