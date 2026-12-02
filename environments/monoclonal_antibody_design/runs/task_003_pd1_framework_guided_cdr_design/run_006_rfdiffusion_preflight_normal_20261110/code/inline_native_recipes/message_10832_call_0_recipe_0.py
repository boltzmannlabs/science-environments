import importlib.util
for m in ['fitz','pdfplumber','pymupdf','pikepdf']:
 print(m,importlib.util.find_spec(m))