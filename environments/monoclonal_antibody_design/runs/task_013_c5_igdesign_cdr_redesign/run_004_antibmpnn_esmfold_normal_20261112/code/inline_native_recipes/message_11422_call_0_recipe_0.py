from sci_tools import terminal
import urllib.request, json

# Try the RCSB search API with a proper URL
url = "https://search.rcsb.org/rcsbsearch/v2/query?json=%7B%22query%22%3A%20%7B%22type%22%3A%20%22terminal%22%2C%20%22service%22%3A%20%22fulltext%22%2C%20%22parameters%22%3A%20%7B%22value%22%3A%20%22eculizumab%22%7D%7D%2C%20%22return_type%22%3A%20%22structure%22%2C%20%22request_options%22%3A%20%7B%22paginate%22%3A%20%7B%22start%22%3A%200%2C%20%22rows%22%3A%2040%7D%7D%7D"
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read())
    print("Total:", data.get("total_count"))
    for r in data.get("result_set", []):
        ident = r["identifier"]
        info = r.get("services", {}).get("identity", {}).get("value", {})
        title = info.get("rcsb_primary_accession_2", "")
        print(ident, "|", title)
except Exception as e:
    print("Error:", e)
