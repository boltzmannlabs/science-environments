from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb713faf01920dce5d4f/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T193103Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=0a8b9c550e3bdfff63ed158fd55d49994a4b31728f83753543523a66fea1063f3fc7f039adc5a40caaf8343956ffcff1b090ccfdd27fd952b865f0eb11d63aa36faf23f2fcf9addd9607322ba2c275696578298b0addbb3cac3b905f7d1fb25e14a0acfcbb79698a3ce93102ee22b8d840d38d4f0d1095abdf0fb8ebc1293c31181d8cbc63716ab9c88f088098902bcb684a667e8e254bff08f90fe99051e3a1ecf27491a79133067d740431997b607e05994d2c09ff2307d44e26d2e3144dbf587535096ae1a6fb7aec73494a393051e8f9d8f35fa750a106207be896bfabe29eabf7563c0a98a152cce09e542bbab84a284e8ae6accce3f2995b15d7beb25f"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/h23.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/h23.zip -d hcdr123_rank23; '
 'echo "rank1: $(find hcdr123_rank23 -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; rm -f /tmp/h23.zip', timeout=300)
print(out["output"])
