import json
from pathlib import Path
root=Path(__file__).parent/'output'
s=root/'summary.json'
data=json.loads(s.read_text())
data['data_used']['files'].remove('GSE96583_genes.txt.gz')
data['data_used']['inspected_not_used']=['GSE96583_genes.txt.gz (Ensembl IDs only; batch2 gene table provides source symbols)']
s.write_text(json.dumps(data,indent=2))
r=root/'Analysis report.txt';text=r.read_text()
find='Interpretation: significant positive/negative contrasts'
addition='Cell-type findings (FDR <0.05 and abs(log2FC)>1): IFIT1/IFIT3/RSAD2 are induced across tested lymphoid and myeloid types. CD14+ monocytes induce CCL8/CXCL10/CXCL11 and repress CLEC5A/VCAN/MMP9; FCGR3A+ monocytes also induce CCL8 and repress CLEC5A/VCAN. B cells induce IFIT1 and TNFSF10 while repressing SPI1. CD4 and CD8 T cells and NK cells induce IFIT1/IFIT3; CD8 T cells repress FGFBP2. Dendritic cells induce CXCL10 and repress IL1R2, but use only 6 qualifying pairs. CD14+ monocytes have more passing genes than other types in this analysis, whereas CD8 T cells have fewer; different power and depth may contribute. Very large LFC for sparse chemokines can be unstable, and apparent chemokine transcription in lymphocytes could reflect ambient RNA or misclassified cells.\n'
text=text.replace(find,addition+find)
find='Limitations: each condition is one pooled well/library'
addition='Model diagnostic: PyDESeq2 parametric dispersion-trend fitting warned of nonconvergence for CD8 T cells and FCGR3A+ monocytes and automatically used a mean-based dispersion trend; interpret their FDRs with additional caution. Megakaryocytes were not tested because only 4 paired donors had >=10 QC cells in both conditions. No explicit donor-by-condition interaction was tested.\n'
text=text.replace(find,addition+find)
r.write_text(text)
print('finalized',s,r)
