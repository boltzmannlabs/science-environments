from transformers import AutoTokenizer, AutoModel
m=AutoModel.from_pretrained('Rostlab/prot_t5_xl_uniref50')
t=AutoTokenizer.from_pretrained('Rostlab/prot_t5_xl_uniref50')
print('prefetched ProtT5', sum(p.numel() for p in m.parameters()))
