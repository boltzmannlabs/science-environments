from sci_tools import terminal
import glob, os
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6baba151859e2f5a9eec9/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T074949Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=76291379551499e2be3cee05b1f14035a708f46c1bf55c20d17f0b09d6d101a148b203bc6471afe7f69a1d477d46b5fcbe2ae846ff7fad94f7d713641b3d436c2bdd72db36a215c761ebab83cd58878d9d98da9c20e169990378458286173f4a6f0038c884a17bb1036f7b348e318fa50733d495aad2e91b721851b09f05232a5bf607e831d269a6689b4ae8e90a732a486d348223b14970b56589b374c4a8c9ba099997cd41a5da42ec0145993c8fd56c5bc99a0f6365628b8830639a8d6cbe57fc1791cec6bdac484280b384aba7853f3e89d595fe5ebf86ba851794a2dfdc3681cd3372627d1c0ec1976aec16287aaa091c4999fb0b97eb26da08ec28847"
os.makedirs("/home/boltzmann10/.sci/workspace/outputs/hcdr3_only_rank1", exist_ok=True)
out = terminal(f'curl -s -m 240 -o /home/boltzmann10/.sci/workspace/outputs/hcdr3_only_rank1.zip "{url}" && '
               'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q hcdr3_only_rank1.zip -d hcdr3_only_rank1 && '
               'find hcdr3_only_rank1 -name "*_unrelaxed_rank_001_*.pdb" | wc -l && file hcdr3_only_rank1.zip | head -1', timeout=300)
print(out["output"])
