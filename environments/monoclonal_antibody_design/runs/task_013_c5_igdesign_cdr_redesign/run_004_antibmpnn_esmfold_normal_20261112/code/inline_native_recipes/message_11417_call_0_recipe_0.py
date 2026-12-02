from sci_tools import terminal
import json

# Build the RCSB query properly
query = {
    "query": {
        "type": "terminal",
        "service": "fulltext",
        "parameters": {"value": "eculizumab"}
    },
    "return_type": "structure",
    "request_options": {"paginate": {"start": 0, "rows": 40}}
}
url = "https://search.rcsb.org/rcsbsearch/v2/query?json=" + json.dumps(query).replace(" ", "%20")
r = terminal(f'curl -sL "{url}"')
print(r["output"][:2000])
