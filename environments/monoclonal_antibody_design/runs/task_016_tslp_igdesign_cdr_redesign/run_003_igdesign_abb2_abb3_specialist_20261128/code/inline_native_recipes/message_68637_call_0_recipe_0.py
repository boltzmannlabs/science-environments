from transformers import T5Tokenizer, AutoModel
t=T5Tokenizer.from_pretrained('Rostlab/prot_t5_xl_uniref50', do_lower_case=False)
m=AutoModel.from_pretrained('Rostlab/prot_t5_xl_uniref50')
print('OK tokens',len(t),'params',sum(p.numel() for p in m.parameters()))
