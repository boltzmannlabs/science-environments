#!/usr/bin/env python3
"""Build schema-conformant antigen_dossier.json for task_003 (PD-1 framework-guided CDR design)."""
import json, hashlib, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = 'sources'
def sha(f):
    return hashlib.sha256(open(os.path.join(src, f), 'rb').read()).hexdigest()
def art(f):
    return {'path': f'{os.path.abspath(src)}/{f}', 'sha256': sha(f)}
D = '2026-11-19'

sources = [
 {'id':'uniprot_q15116','url':'https://rest.uniprot.org/uniprotkb/Q15116.txt','accessed_on':D,'revision':'entry v209, sequence version 3','kind':'database','locator':'full record','read_scope':'full','artifact':art('Q15116.txt')},
 {'id':'pmc12815924','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC12815924/','accessed_on':D,'revision':'Nat Commun 17:625 (2026); accepted 2025-11-28','kind':'paper','locator':'full text XML incl. Table 1, Methods, Figs 1-6, ref list','read_scope':'full','artifact':art('pmc12815924_fulltext.xml')},
 {'id':'pmc12815924_flat','url':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12815924/fullTextXML','accessed_on':D,'revision':'derived flat text of pmc12815924','kind':'scoped_notes','locator':'searchable flat text','read_scope':'full','artifact':art('pmc12815924_fulltext_flat.txt')},
 {'id':'pmc12815924_moesm1','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC12815924/','accessed_on':D,'revision':'Supplementary Information PDF MOESM1 (48 pp)','kind':'paper','locator':'Supp. Table 4 (p.41-42), Supp. Table 6 (p.7), Supp. Methods/Figs 9-13','read_scope':'full text extraction','artifact':art('41467_2025_67361_MOESM1_ESM.txt')},
 {'id':'pmc12815924_moesm2','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC12815924/','accessed_on':D,'revision':'Reporting summary + methods details','kind':'paper','locator':'antigen/reagent provenance (Sino Biological 10377-H08H)','read_scope':'full','artifact':art('41467_2025_67361_MOESM2_ESM.txt')},
 {'id':'pmc12815924_moesm3','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC12815924/','accessed_on':D,'revision':'Peer review file','kind':'paper','locator':'reviewer comments: no T-cell assay, panel scope','read_scope':'full','artifact':art('41467_2025_67361_MOESM3_ESM.txt')},
 {'id':'europepmc_search_tf','url':'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41467-025-67361-9%22','accessed_on':D,'revision':'MED 41365923','kind':'database','locator':'result record','read_scope':'metadata','artifact':art('europepmc_s41467-025-67361-9.json')},
 {'id':'pmc9667898_d12','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC9667898/','accessed_on':D,'revision':'Protein Sci 31:e4486 (2022)','kind':'paper','locator':'full article HTML (D12 selection, AMG library, KD/EC50, epitope 30-36/133-140)','read_scope':'full','artifact':art('pmc9667898_D12_pmc.html')},
 {'id':'pmc9667898_d12_flat','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC9667898/','accessed_on':D,'revision':'derived flat text','kind':'scoped_notes','locator':'searchable text','read_scope':'full','artifact':art('pmc9667898_D12_fulltext_flat.txt')},
 {'id':'europepmc_search_d12','url':'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1002/pro.4486%22','accessed_on':D,'revision':'MED 36317676','kind':'database','locator':'result record','read_scope':'metadata','artifact':art('europepmc_peissert2022.json')},
 {'id':'rcsb_4zqk','url':'https://data.rcsb.org/rest/v1/core/entry/4ZQK','accessed_on':D,'revision':'deposited 2015-05-10, 2.45 A','kind':'experimental_record','locator':'entry metadata; mmCIF coordinates','read_scope':'full','artifact':art('rcsb_4ZQK_entry.json')},
 {'id':'pdb_4zqk_cif','url':'https://files.rcsb.org/download/4ZQK.cif','accessed_on':D,'revision':'current','kind':'experimental_record','locator':'native coordinates, chain B=PD-1 33-150','read_scope':'full','artifact':art('4ZQK.cif')},
 {'id':'rcsb_5ggs','url':'https://data.rcsb.org/rest/v1/core/entry/5GGS','accessed_on':D,'revision':'deposited 2016-06-16, 2.0 A','kind':'experimental_record','locator':'entry metadata','read_scope':'full','artifact':art('rcsb_5GGS_entry.json')},
 {'id':'pdb_5ggs_cif','url':'https://files.rcsb.org/download/5GGS.cif','accessed_on':D,'revision':'current','kind':'experimental_record','locator':'native coordinates, Y/Z=PD-1 26-150; Fab chains A/B pair with Z, C/D with Y','read_scope':'full','artifact':art('5GGS.cif')},
 {'id':'pdb_3rrq_cif','url':'https://files.rcsb.org/download/3RRQ.cif','accessed_on':D,'revision':'current, 2.1 A apo','kind':'experimental_record','locator':'native coordinates, A=32-160','read_scope':'full','artifact':art('3RRQ.cif')},
 {'id':'pdb_6umt_cif','url':'https://files.rcsb.org/download/6UMT.cif','accessed_on':D,'revision':'current, 1.99 A PD-1/PD-L2','kind':'experimental_record','locator':'native coordinates, A=PD-1 33-149, B=PD-L2','read_scope':'full','artifact':art('6UMT.cif')},
 {'id':'pdb_8as0_cif','url':'https://files.rcsb.org/download/8AS0.cif','accessed_on':D,'revision':'current, 3.5 A PD-1/D12 Fab','kind':'experimental_record','locator':'native coordinates + SEQRES entities 1(L)/2(H)/3(PD-1)','read_scope':'full','artifact':art('8AS0.cif')},
 {'id':'rcsb_8as0_entry','url':'https://data.rcsb.org/rest/v1/core/entry/8AS0','accessed_on':D,'revision':'deposited 2022','kind':'experimental_record','locator':'entry metadata','read_scope':'full','artifact':art('rcsb_8AS0_entry.json')},
 {'id':'seqres_8as0','url':'https://files.rcsb.org/download/8AS0.cif','accessed_on':D,'revision':'derived','kind':'scoped_notes','locator':'entity_poly SEQRES extraction (D12 VH/VL)','read_scope':'full','artifact':art('8AS0_seqres.json')},
 {'id':'rcsb_5ius','url':'https://data.rcsb.org/rest/v1/core/entry/5IUS','accessed_on':D,'revision':'2.89 A','kind':'experimental_record','locator':'entry + entity 1: high-affinity PD-1 MUTANT (excluded as design antigen)','read_scope':'metadata+sequence','artifact':art('rcsb_5IUS_entity1.json')},
 {'id':'rcsb_5jds','url':'https://data.rcsb.org/rest/v1/core/entry/5JDS','accessed_on':D,'revision':'1.7 A','kind':'experimental_record','locator':'PD-L1/nanobody (ligand-side; excluded)','read_scope':'metadata','artifact':art('rcsb_5JDS_entry.json')},
 {'id':'rcsb_5wt9','url':'https://data.rcsb.org/rest/v1/core/entry/5WT9','accessed_on':D,'revision':'2.4 A PD-1/nivolumab','kind':'experimental_record','locator':'entry metadata; N58 glycan evidence','read_scope':'metadata','artifact':art('rcsb_5WT9_entry.json')},
 {'id':'ncbi_airr_germline','url':'https://ftp.ncbi.nih.gov/blast/executables/igblast/release/database/airr/airr_c_human.tar','accessed_on':D,'revision':'NCBI IgBLAST AIRR human germline db (IMGT reference set)','kind':'database','locator':'airr_c_human_ig.V protein db; J nt db','read_scope':'extracted alleles IGHV3-23*01, IGKV1-5*01, IGKV1D-39*01, IGHJ4*02, IGKJ1*01','artifact':art('germline_references.fasta')},
 {'id':'derived_sequences','url':'local derivation from archived primary records','accessed_on':D,'revision':'v1','kind':'scoped_notes','locator':'Table1 FR reconstruction vs germline; H965/D12 sequences; epitope residue sets','read_scope':'full','artifact':art('derived_sequences_and_analysis.json')},
 {'id':'anarci_numbering','url':'local ANARCI run','accessed_on':D,'revision':'anarci human scheme set','kind':'scoped_notes','locator':'Kabat/Chothia/IMGT/Martin numbering of H965/D12 VH/VL','read_scope':'full','artifact':art('anarci_all_schemes_H965_D12.json')},
 {'id':'interface_sets','url':'local gemmi computation on native mmCIF','accessed_on':D,'revision':'v1','kind':'scoped_notes','locator':'C-alpha<10A interface residue sets 4ZQK/5GGS/8AS0/6UMT','read_scope':'full','artifact':art('pd1_interface_residues.json')},
]

search_log = [
 {'domain':'identity','query':'UniProt Q15116 human PDCD1 full record','channel':'UniProt REST','searched_on':D,'outcome':'found'},
 {'domain':'construct','query':'signal peptide / mature / ECD / IgV domain features','channel':'UniProt FT','searched_on':D,'outcome':'found'},
 {'domain':'structures','query':'PD-1 structures apo/complex: 4ZQK 5GGS 5IUS 5JDS 3RRQ 5WT9 6UMT 8AS0','channel':'RCSB entry API + files.rcsb.org','searched_on':D,'outcome':'found'},
 {'domain':'epitopes','query':'PD-1/PD-L1 and PD-1/PD-L2 interface residues (C-alpha<10A)','channel':'local computation on native mmCIF','searched_on':D,'outcome':'found'},
 {'domain':'known_binders','query':'tFold paper framework Table 1; H965 sequences Supp Table 6','channel':'Europe PMC fullTextXML + supplementary zip','searched_on':D,'outcome':'found'},
 {'domain':'known_binders','query':'D12 antibody VH/VL sequences','channel':'Europe PMC fullTextXML (HTTP 500/503 x3) -> NCBI PMC HTML -> PDB 8AS0 SEQRES','searched_on':D,'outcome':'partial'},
 {'domain':'gaps','query':'IMGT germline IGHV3-23 / IGKV1-5 / IGHJ4 / IGKJ1 sequences','channel':'IMGT web (returned no data) -> NCBI IgBLAST AIRR mirror','searched_on':D,'outcome':'found'},
 {'domain':'gaps','query':'comparison.md consolidated saved-run comparison','channel':'not retrieved (outside approved path set per assignment)','searched_on':D,'outcome':'unavailable'},
 {'domain':'assays','query':'H965 KD and competition; D12 KD/EC50; panel AUROC/EF scope','channel':'paper texts + supplementary','searched_on':D,'outcome':'found'},
 {'domain':'reagent_quality','query':'antigen reagent provenance','channel':'MOESM2 reporting summary','searched_on':D,'outcome':'partial'},
 {'domain':'specificity','query':'human paralogue cross-reactivity','channel':'not searched (out of scope)','searched_on':D,'outcome':'no_evidence'},
]

def dom(status, basis, finding, sids, unc, imp, stages, crit, nxt):
    return {'status':status,'basis':basis,'finding':finding,'source_ids':sids,'uncertainty':unc,
            'decision_implication':imp,'affected_stages':stages,'critical_for':crit,'next_action':nxt}

domains = {
 'identity': dom('supported','database_annotation',
   'Human PD-1 (PDCD1/CD279), UniProt Q15116 entry v209 seq v3, 288-aa precursor; single MANE-select isoform; no ECD-residue variants curated (A215V/rs2227982 is cytoplasmic).',
   ['uniprot_q15116'],
   'Old cDNA sequence conflicts (S38F, P162S) exist in literature records but are absent from the canonical, PDB-consistent sequence.',
   'All stages use UniProt precursor numbering; mature residue = precursor - 24.',
   ['antigen_input_prep','structure_mapping','evaluation'],['antigen_sequence'],'none'),
 'construct': dom('supported','mixed',
   'Signal 1-24; mature chain 25-288; ECD 25-170; IgV 35-145; TM 171-191; disulfide 54-123; glycosites N49/58/74/116. Study antigen: Sino Biological 10377-H08H (His-tag ECD, HEK); structural coverage typically 33-150.',
   ['uniprot_q15116','pmc12815924_moesm2','pdb_4zqk_cif'],
   'Exact tag/termini of the purchased antigen not independently verified; paper epitope bands are sequential indices, not UniProt positions.',
   'Design tools must receive Q15116 25-150/170 with an explicit numbering map; 5IUS mutant structure excluded from antigen inputs.',
   ['antigen_input_prep','complex_evaluation'],['antigen_sequence','numbering_map'],'none'),
 'topology': dom('supported','database_annotation',
   'Type-I single-pass membrane receptor; the ECD IgV presents the ligand-binding face distal to the membrane.',
   ['uniprot_q15116'],'none',
   'Soluble ECD constructs are an adequate structural proxy for the ligand-binding face; membrane-proximal occlusion is not modeled.',
   ['structure_selection','antigen_input_prep'],['membrane_context'],'none'),
 'presentation': dom('supported','mixed',
   'Ligand site exposed on the membrane-distal IgV; therapeutic antibodies access it on cells (pembrolizumab 5GGS; nivolumab 5WT9; D12 flow cytometry on activated primary T cells).',
   ['pdb_5ggs_cif','rcsb_5wt9','pmc9667898_d12'],
   'Surface density/orientation on live T cells not quantified in these sources.',
   'Accessibility is demonstrated for this epitope class; per-candidate accessibility still requires complex-level evaluation.',
   ['complex_evaluation'],['accessibility'],'none'),
 'assembly': dom('supported','experimental',
   'Monomeric soluble ECD in all relevant complexes (UniProt SUBUNIT: monomer; 4ZQK/6UMT/8AS0).',
   ['uniprot_q15116','pdb_4zqk_cif'],'none',
   'Single-chain antigen context suffices; no omitted partner alters the ligand-binding face.',
   ['structure_selection'],['stoichiometry'],'none'),
 'conformations': dom('supported','experimental',
   'Apo (3RRQ), PD-L1-bound (4ZQK), PD-L2-bound (6UMT), antibody-bound (5GGS, 5WT9, 8AS0); D12 binding induces a 180-degree rotation of PD-1 N-terminal residues 30-33 (Trp32 burial-to-exposure).',
   ['pdb_3rrq_cif','pdb_4zqk_cif','pdb_6umt_cif','pdb_5ggs_cif','pdb_8as0_cif','pmc9667898_d12'],
   'N-terminal loop (25-36) is conformationally inducible; epitope-edge contacts there may depend on the binder.',
   'Evaluate candidates against the ligand-bound reference; treat N-terminal contacts as conformationally inducible.',
   ['complex_evaluation'],['conformational_state'],'none'),
 'modifications': dom('supported','experimental',
   'N-glycosylation at N49/N58/N74/N116; N58 glycan resolved in 5WT9; N74 lies inside the ligand/antibody epitope.',
   ['uniprot_q15116','rcsb_5wt9'],
   'Glycan occupancy heterogeneous; most structures lack modeled glycans, which overestimates accessibility near N74.',
   'Complex scoring should tolerate or annotate glycan-proximal contacts (N74 region).',
   ['complex_evaluation'],['glycan_context'],'none'),
 'structures': dom('supported','experimental_record',
   'Epitope reference 4ZQK (2.45 A, PD-1 B=33-150); apo 3RRQ (2.1 A); pembrolizumab 5GGS (2.0 A, PD-1 Y/Z=26-150); nivolumab 5WT9 (2.4 A); D12 8AS0 (3.5 A, PD-1 A=30-146); PD-L2 6UMT (1.99 A). 5IUS is a 13-substitution PD-1 affinity-maturation mutant (incl. N74G) - excluded as design antigen; 5JDS is PD-L1-side only.',
   ['rcsb_4zqk','pdb_4zqk_cif','pdb_3rrq_cif','pdb_5ggs_cif','pdb_8as0_cif','rcsb_5ius','rcsb_5jds'],
   'The study used predicted (tFold-Ag) complexes for its designs; no experimental H965-PD-1 structure exists (conflict C7).',
   'Use wild-type experimental structures for epitope/evaluation references; any predicted complex must be labeled a prediction.',
   ['structure_selection','complex_evaluation'],['wild_type_structure'],'none'),
 'epitopes': dom('supported','mixed',
   '4ZQK PD-1 ligand footprint (C-alpha<10 A criterion per paper Supp. Methods): F63 V64 L65 N66 Y68 S73 N74 Q75 T76 D77 K78 L79 A80 A81 P83 E84 G124 I126 S127 L128 A129 P130 K131 A132 Q133 I134 (two patches: F63-E84 front beta-sheet; G124-I134 F-strand base). PD-L2 footprint (6UMT) overlaps heavily. Pembrolizumab (5GGS) covers S60-Q92 plus G124-I134. D12 (8AS0) epitope = N-term R30-T36 + A132-A140 face (edge overlap only). Study target = "specific epitopes within the PD-1/PD-L1 interaction interface" - a competition-hypothesis scope, not demonstrated blockade.',
   ['interface_sets','derived_sequences','pmc12815924_flat','pmc12815924_moesm1','pdb_8as0_cif'],
   'H965 epitope itself is model-derived only (predicted tFold-Ag complexes aligned to 4ZQK); epitope overlap does not equal functional blockade.',
   'Epitope-conditioned design may use the 26-residue 4ZQK set as mask; blockade remains a hypothesis until SPR/cell competition is run.',
   ['design_stage','complex_evaluation','benchmark_comparison'],['epitope_mask'],'none'),
 'function': dom('supported','experimental',
   'Inhibitory receptor; PD-L1/PD-L2 binding triggers ITIM (Y223)/ITSM (Y248) phosphorylation and SHP-2 recruitment, dampening TCR signaling; clinical blockade antibodies restore T-cell effector function.',
   ['uniprot_q15116'],
   'The tFold designs were not tested in T-cell functional or in-vivo assays (peer-review file documents this).',
   'Functional endpoint for new candidates = ligand-competition assay; T-cell restoration cannot be claimed from binding data.',
   ['evaluation_endpoints'],['mechanism_endpoint'],'none'),
 'specificity': dom('not_applicable','none',
   'Human-only scope per task; paralogue/cross-species profiling is outside a design-input dossier. D12 cynomolgus cross-reactivity recorded as a comparator property.',
   ['pmc9667898_d12'],'none',
   'Specificity assays remain a downstream experimental question, not a dossier blocker.',
   ['later_experimental_stages'],['specificity_panel'],'none'),
 'variation': dom('supported','database_annotation',
   'A215V (rs2227982) outside ECD; no ECD-resident variants curated in UniProt.',
   ['uniprot_q15116'],
   'Population-level ECD variation not exhaustively searched beyond UniProt.',
   'Design against canonical Q15116 sequence is appropriate; variant coverage not required by the task.',
   ['antigen_input_prep'],['variant_coverage'],'none'),
 'expression': dom('supported','database_annotation',
   'Induced on activated T cells; HPA tissue-enhanced (lymphoid); surface presentation on activated primary T cells shown for D12/nivolumab.',
   ['uniprot_q15116','pmc9667898_d12'],
   'Transcript vs surface-protein distinction not quantitatively compiled.',
   'Target is experimentally addressable on activated primary T cells; not a dossier blocker.',
   ['assay_design'],['target_expression'],'none'),
 'known_binders': dom('supported','mixed',
   'H965 (published final-design comparator; never parent/input): KD 81.6 nM SPR; competes with PD-L1 (SPR RU decrease); VH/VL obtained verbatim from Supp. Table 6. D12 (sequence comparator only): IGHV3-23*03/IGKV1-39*01 AMG library; KD 5.4e-8 M scFv; blocks PD-L1 EC50 4.4 nM / PD-L2 12.5 nM; VH/VL from PDB 8AS0 SEQRES. Pembrolizumab/nivolumab structural contexts archived. Framework = IGHV3-23/IGKV1-5 germline + IGHJ4/IGKJ1 J-parts, verified exactly against NCBI AIRR germline records.',
   ['pmc12815924','pmc12815924_moesm1','pdb_8as0_cif','pmc9667898_d12','ncbi_airr_germline','seqres_8as0'],
   'No experimental H965-PD-1 structure; D12 article SI docx (VH/VL listing) not retrieved - resolved via deposited 8AS0 SEQRES (conflict C3). D12 light chain is IGKV1-39, not IGKV1-5 (conflict C9).',
   'Comparators are usable for benchmark distance and epitope-class contrast; per-candidate metrics must be newly computed/measured.',
   ['benchmark_comparison','design_stage'],['comparator_sequences','framework_sequences'],'none'),
 'assays': dom('supported','experimental',
   'tFold paper: SPR KD + SPR competition (3 top candidates incl. H965), phage-display screening; D12 paper: Biacore kinetics + competition ELISA vs nivolumab. Panel metrics: AUROC 0.76 (745 antibodies, 27 positives), EF1% 7.41 (2 of 7), design-campaign AUC 0.95 (40 designs), CDR-H3 AAR 0.317 (SAbDab-22-DesignAb aggregate). All panel-level; none assignable to H965 or a single candidate.',
   ['pmc12815924','pmc12815924_moesm1','pmc12815924_moesm3','pmc9667898_d12'],
   'Per-target sample sizes small (10 antibodies/target); assay conditions differ between papers.',
   'New candidate scores stay individual; panel metrics only if the same panel and definitions are reproduced.',
   ['benchmark_comparison'],['assay_definitions'],'none'),
 'reagent_quality': dom('uncertain','paper-reported',
   'Antigen: Sino Biological PD-1 10377-H08H (HEK-expressed His-tag ECD); designs expressed as Fc fusions in HEK293; H965 and HA11 showed relatively lower expression (Supp. Fig. 13); no lot numbers or clone IDs reported for reference antibodies.',
   ['pmc12815924_moesm2','pmc12815924_moesm1'],
   'Lot/record identity absent; aggregation/purity not detailed per clone.',
   'Reference/candidate comparisons must note reagent-system differences; not a blocker for computational inputs.',
   ['benchmark_comparison'],['reagent_provenance'],'none'),
 'biological_relevance': dom('supported','experimental',
   'PD-1/PD-L1-axis blockade is clinically validated (nivolumab/pembrolizumab); however the tFold paper ran no T-cell functional or in-vivo assays for its designs (peer-review file documents the limitation).',
   ['uniprot_q15116','pmc12815924_moesm3'],
   'Translational claims beyond competition assays are unsupported for the published designs.',
   'Endpoint for new candidates: competition/binding; functional claims require new experiments.',
   ['conclusions_stage'],['functional_endpoint'],'none'),
 'gaps': dom('supported','mixed',
   'Nine flagged conflicts/ambiguities C1-C9: (C1) J-gene alleles unstated in paper - resolved to IGHJ4*02/IGKJ1*01 via AIRR db; (C2) V-gene allele unstated - FRs match *01 exactly; (C3) D12 SI docx unretrieved - resolved via 8AS0 SEQRES; (C4) 5IUS is a PD-1 mutant - excluded; (C5) paper epitope bands are sequential indices - mapped to UniProt via 4ZQK recomputation; (C6) aggregate metrics panel-level only; (C7) H965 epitope model-derived only; (C8) glycan context (N74 inside epitope); (C9) D12 framework is IGKV1-39 not IGKV1-5. comparison.md deliberately not read (outside approved path set).',
   ['pmc12815924','pmc9667898_d12','derived_sequences','ncbi_airr_germline'],
   'IMGT website returned no sequence data (recorded); NCBI AIRR mirror used and provenance preserved.',
   'Parent receives precise resolutions and honest blockers; no fabricated values.',
   ['all_stages'],['audit_trail'],'none'),
}

dossier = {
 'schema_version':'1.0',
 'request_id':'ea7051fa97d04c84a86c4308c2341abb_task003_pd1_framework_guided_cdr_design',
 'created_on': D,
 'supplied_identity':'Human PD-1 (PDCD1) extracellular domain; tFold-example humanized IGHV3-23/IGKV1-5 framework with IGHJ4/IGKJ1; comparator anti-PD-1-H965; sequence comparator D12',
 'objective':'Source-backed design-input dossier for epitope-directed CDR design against the human PD-1 ligand-binding region: identity, framework sequences, comparators, structure origin, epitope scope, CDR definitions, conflicts and workflow implications.',
 'sources': sources,
 'search_log': search_log,
 'domains': domains,
}

json.dump(dossier, open('antigen_dossier.json','w'), indent=1)
print('wrote antigen_dossier.json')

try:
    import jsonschema
    schema = json.load(open('/home/boltzmann10/.sci/skills/antigen-research-dossier/references/antigen-dossier.schema.json'))
    jsonschema.validate(dossier, schema)
    print('SCHEMA VALIDATION: PASS')
except Exception as e:
    print('SCHEMA VALIDATION:', type(e).__name__, str(e)[:800])
