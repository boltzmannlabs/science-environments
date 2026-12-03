from sci_tools import read_file
for p in ["/home/boltzmann10/MONOCLONAL_SUBAGENT/discoveryrsi_resume_20261125T050234Z/migrate_one.py",
          "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/export_return.py"]:
    print("="*90); print(p)
    print(read_file(p, offset=1, limit=160)["content"][:12000])