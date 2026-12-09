import csv, json, hashlib, os

TASK = "TASK-002-tnf-il6r-tandem-scfv-optimization"
ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments-pr-bispecific-antibody-design/environments/bispecific_antibody_design"
RES = f"{ENV}/results/{TASK}/RUN-20261203-001"
RUN = f"{ENV}/runs/{TASK}/RUN-20261203-001"
os.makedirs(RES, exist_ok=True)

# --- Parental variable domains (from structural references; see architecture_inventory.md) ---
ADA_LIGHT_full = "DIQMTQSPSSLSASVGDRVTITCRASQGIRNYLAWYQQKPGKAPKLLIYAASTLQSGVPSRFSGSGSGTDFTLTISSLQPEDVATYYCQRYNRAPYTFGQGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYPREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGE"
ADA_HEAVY_full = "EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSAITWNSGHIDYADSVEGRFTISRDNAKNSLYLDMNSLRAEDTAVYYCAKVSYLSTASSLDYWGQGTLVTVSSASTKGPSVFPLAPSSKSTSGGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKI"
TOCI_HEAVY_full = "QVQLQESGPGLVRPSQTLSLTCTVSGYSITSDHAWSWVRQPPGRGLEWIGYISYSGITTYNPSLKSRVTMLRDTSKNQFSLRLSSVTAADTAVYYCARSLARTTAMDYWGQGSLVTVSSASTKGPSVFPLAPSSKSTSGGTAALGCLVKDYFPEPVTVSWNSGALTSGVHTFPAVLQSSGLYSLSSVVTVPSSSLGTQTYICNVNHKPSNTKVDKKVEPKSCDKTH"
TOCI_LIGHT_full = "DIQMTQSPSSLSASVGDRVTITCRASQDISSYLNWYQQKPGKAPKLLIYYTSRLHSGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQGNTLPYTFGQGTKVEIKRTVAAPSVFIFPPSDEQLKSGTASVVCLLNNFYPREAKVQWKVDNALQSGNSQESVTEQDSKDSTYSLSSTLTLSKADYEKHKVYACEVTHQGLSSPVTKSFNRGEC"

# Approximate variable-domain extraction (first 115 aa of VH; first 110 aa of VL) — UNVERIFIED BOUNDARY
ADA_VH = ADA_HEAVY_full[:115]
ADA_VL = ADA_LIGHT_full[:110]
TOCI_VH = TOCI_HEAVY_full[:113]
TOCI_VL = TOCI_LIGHT_full[:107]

G4S_3 = "GGGGS" * 3   # (G4S)3 = 15 aa
G2S_4 = "GGS" * 4     # (G2S)4 = 12 aa
G4S_link = "GGGGS"

# ---- Model #1 assumed axes (ASSUMED, unverified — see architecture_inventory.md) ----
# ASSUMPTION: Ada-scFv first, Toci-scFv second; intra-scFv (G4S)3; C-terminal histidine tag; VH-VL order
def build_scFv(vh, vl, intra_linker, tag_pos):
    core = vh + intra_linker + vl if True else None
    # VH-VL order: VH-linker-VL
    if tag_pos == "C":
        core = core + "HHHHHH"
    elif tag_pos == "N":
        core = "HHHHHH" + core
    return core

# Assumed model #1
model1_ada_scfv = build_scFv(ADA_VH, ADA_VL, G4S_3, "C")
model1_toci_scfv = build_scFv(TOCI_VH, TOCI_VL, G4S_3, "C")
model1 = model1_ada_scfv + G4S_link + model1_toci_scfv

print("Ada-VH len:", len(ADA_VH), "| Ada-VL len:", len(ADA_VL))
print("Toci-VH len:", len(TOCI_VH), "| Toci-VL len:", len(TOCI_VL))
print("Model #1 tandem scfv:", len(model1), "residues")
print(model1)

# ---- patients / antigens for downstream complex prediction ----
TNF_ALPHA = "VRSSSRTPSDKPVAHVVANPQAEGQLQWLNDRANALLANGVELRDNQLVVPSEGLYLIYSQVLFKGQGCPSTHVLLTHTISRIAVSYQTKVNLLSAIKSPCQRETPEGAEAKPWYEPIYLGGVFQLEKGDRLSAEINRPDYLDFAESGQVYFGIIAL"
IL6R = "MLAVGCALLAALLAAPGAALAPRRCPAQEVARGVLTSLPGDSVTLTCPGVEPEDNATVHWVLRKPAAGSHPSRWAGMGRRLLLRSVQLHDSGNYSCYRAGRPAGTVHLLVDVPPEEPQLSCFRKSPLSNVVCEWGPRSTPSLTTKAVLLVRKFQNSPAEDFQEPCQYSQESQKFSCQLAVPEGDSSFYIVSMCVASSVGSKFSKTQTFQGCGILQPDPPANITVTAVARNPRWLSVTWQDPHSWNSSFYRLRFELRYRAERSKTFTTWMVKDLQHHCVIHDAWSGLRHVVQLRAQEEFGQGEWSEWSPEAMGTPWTESRSPPAENEVSTPMQALTTNKDDDNILFRDSANATSLPGSRRRGSCGL"

# ---- candidates.csv ----
rows = []
# The 8 codes retained as the design space (axes unverified)
for code in range(1, 9):
    rows.append({
        "candidate_id": f"model_{code}",
        "code": code,
        "intra_scFv_linker": "UNVERIFIED (paper Fig.1: (G4S)3 or (G2S)4; model #1 axis not disclosed)",
        "histidine_tag_location": "UNVERIFIED (N-terminal or C-terminal; not disclosed)",
        "VH_VL_order": "UNVERIFIED (VH-VL or VL-VH; not disclosed)",
        "scFv_tandem_arm_order": "UNVERIFIED (Ada-then-Toci or Toci-then-Ada)",
        "intra_scFv_linker_G4S_3_aa": "GGGGSGGGGSGGGGS",
        "intra_scFv_linker_G2S_4_aa": "GGSGGSGGSGGS",
        "inter_scFv_linker_G4S": "GGGGS",
        "parental_variable_domains": "adalimumab (VL+VH) + tocilizumab (VL+VH) — retained",
        "status": "unresolved; axes from supplementary material (ESM1) — unavailable",
        "selected_for_MD": "yes" if code == 1 else "no",
    })

with open(f"{RES}/candidates.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# ---- model #1 assumed sequences file ----
json.dump({
    "task_id": "TASK-002",
    "run_id": "RUN-20261203-001",
    "assumption": "Model #1 axes are NOT disclosed in the open-access article body. This file encodes a clearly-labeled ASSUMPTION, not the source architecture.",
    "axes_assumed": {
        "intra_scFv_linker": "(G4S)3",
        "histidine_tag_location": "C-terminal",
        "VH_VL_order": "VH-VL",
        "scFv_tandem_arm_order": "Ada-scFv-G4S-Toci-scFv",
    },
    "variable_domain_boundaries": "approximate, UNVERIFIED (ADA_VH=115aa, ADA_VL=110aa, TOCI_VH=113aa, TOCI_VL=107aa)",
    "parental_domains": {
        "ADA_VH_aa": ADA_VH,
        "ADA_VL_aa": ADA_VL,
        "TOCI_VH_aa": TOCI_VH,
        "TOCI_VL_aa": TOCI_VL,
    },
    "construct_sequences": {
        "model_1_Ada_scFv": model1_ada_scfv,
        "model_1_Toci_scFv": model1_toci_scfv,
        "model_1_tandem_scFv": model1,
    },
    "antigens": {
        "TNF_alpha_aa": TNF_ALPHA,
        "IL6R_aa": IL6R,
    },
    "sequence_sources": {
        "ADA_VH": "3WD5 chain H (adalimumab) positions 1-115",
        "ADA_VL": "3WD5 chain L (adalimumab) positions 1-110",
        "TOCI_VH": "8J6F chain H (tocilizumab) positions 1-113",
        "TOCI_VL": "8J6F chain L (tocilizumab) positions 1-107",
        "TNF_alpha": "3WD5 chain A (TNF-α, 157 aa)",
        "IL6R": "8J6F chain I (IL-6R, 365 aa incl signal peptide; 1N26 IL-6R N-truncated, 325 aa)",
    },
}, open(f"{RES}/model_1_sequences.json", "w"), indent=2)

# FASTA files
with open(f"{RES}/model_1_tandem_scFv.fasta", "w") as f:
    f.write(">model_1_tandem_scFv ASSUMPTION-not-verified\n")
    f.write(model1 + "\n")
with open(f"{RES}/model_1_complex_input.fasta", "w") as f:
    f.write(">model_1_tandem_scFv\n" + model1 + "\n")
    f.write(">TNF_alpha\n" + TNF_ALPHA + "\n")
    f.write(">IL6R\n" + IL6R + "\n")

print("Files written.")
print("model_1_tandem_scFv length:", len(model1))
