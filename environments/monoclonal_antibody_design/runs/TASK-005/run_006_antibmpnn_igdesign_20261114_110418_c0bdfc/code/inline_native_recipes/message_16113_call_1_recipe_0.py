from sci_tools import web_extract
r = web_extract(["https://repositorio.usp.br/directbitstream/383020dc-ab48-4ab6-9bf9-81898eee73c7/3292201.pdf"], char_limit=3000)
print(r)