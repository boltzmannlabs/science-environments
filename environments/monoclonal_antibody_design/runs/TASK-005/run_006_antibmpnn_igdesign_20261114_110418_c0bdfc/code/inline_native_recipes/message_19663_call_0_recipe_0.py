from igdesign.tokenization import IUPAC_CODES
print("keys sample:", list(IUPAC_CODES.items())[:8])
print("Ala:", IUPAC_CODES.get("Ala"), "| ALA:", IUPAC_CODES.get("ALA"))
