from Bio.Data import IUPACData
ol = IUPACData.protein_letters_3to1_extended
print(type(ol), list(ol.items())[:5])
