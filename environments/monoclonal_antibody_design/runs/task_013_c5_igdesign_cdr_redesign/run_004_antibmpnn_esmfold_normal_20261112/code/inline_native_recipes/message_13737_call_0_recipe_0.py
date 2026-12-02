import json
reg = {
  "reference_native_Fv": {"doc_id": "6af6bdf987cb4c31f636374d", "exp": "Boltz-2 - 20261113-073624Z - 9d9ab2"},
  "h3only_s087": {"doc_id": "6af6be963faf01920dce5de0", "exp": "Boltz-2 - 20261113-073901Z - 1734eb"},
  "h3only_s063": {"doc_id": "6af6bea78899a3fb40e07906", "exp": "Boltz-2 - 20261113-073917Z - dc81ab"},
  "h3only_s005": {"doc_id": "6af6beb5d9fa23e54d2e4292", "exp": "Boltz-2 - 20261113-073932Z - 979458"},
  "h123_s085": {"doc_id": "6af6bec5d9fa23e54d2e429e", "exp": "Boltz-2 - 20261113-073947Z - 71f386"},
  "h123_s007": {"doc_id": "6af6bed88899a3fb40e07921", "exp": "Boltz-2 - 20261113-074007Z - 54d7cf"},
  "h123_s015": {"doc_id": "6af6bee98899a3fb40e07933", "exp": "Boltz-2 - 20261113-074024Z - 78df45"},
  "_discarded": {"doc_id": "6af6be599a6c9ab9e9fe49d0", "reason": "submitted with corrupted placeholder sequence by mistake; ignore result"}
}
json.dump(reg, open('/home/boltzmann10/.sci/workspace/outputs/boltz2_job_registry.json','w'), indent=1)
print("registry saved,", len(reg)-1, "valid jobs")