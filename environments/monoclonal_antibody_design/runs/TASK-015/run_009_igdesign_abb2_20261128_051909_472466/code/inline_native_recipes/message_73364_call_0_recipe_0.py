import json
p='$PHASE/.execution/history/archive_note_$ts.json'
json.dump({'at':'$ts','reason':'v3 metric-correction rebuild; prior ledger archived intact; no direct SQL edits','original_stages':13},open(p,'w'),indent=2)
print(p)
