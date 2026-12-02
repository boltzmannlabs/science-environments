import zipfile, json
z = zipfile.ZipFile("outputs.zip")
for n in ("boltz_outputs/boltz_results_1/predictions/1/confidence_1_model_0.json",
          "boltz_outputs/boltz_results_2/predictions/2/confidence_2_model_0.json",
          "boltz_outputs/boltz_results_1/processed/records/1.json"):
    print("---", n)
    print(z.read(n).decode()[:700])
