import fitz
for i in [1,2,3]:
    try:
        doc = fitz.open(f'springer_moesm{i}.pdf')
        txt = '\n'.join(p.get_text() for p in doc)
        open(f'moesm{i}.txt','w').write(txt)
        print(f'moesm{i}: {doc.page_count} pages, {len(txt)} chars')
    except Exception as e:
        print(i, 'ERR', e)
