# Task index

Each numbered folder represents one complete scientific task, not one tool call. Use the same folder name in `tasks/`, `benchmarks/` and `results/`.

| Task | Overall objective | Expected outputs | Actual status |
|---|---|---|---|
| [task-001-fluorinated-quinoline-retrosynthesis](task-001-fluorinated-quinoline-retrosynthesis/README.md) | Generate and audit synthetic routes to the supplied fluorinated quinoline ether; compare with public literature | All-route structures, selected-route validation, evidence-tiered benchmark and numerical comparison | Computational audit completed; synthesis and superiority not experimentally validated |

- [task-001-fluorinated-quinoline-retrosynthesis benchmarks](../benchmarks/task-001-fluorinated-quinoline-retrosynthesis/README.md)
- [task-001-fluorinated-quinoline-retrosynthesis results](../results/task-001-fluorinated-quinoline-retrosynthesis/README.md)

## Task 02 — Impurity retrosynthesis

[Complete task](../tasks/task-002-impurity-retrosynthesis/README.md) · [Literature and achieved metrics](../benchmarks/task-002-impurity-retrosynthesis/README.md) · [Outputs and improvement gaps](../results/task-002-impurity-retrosynthesis/README.md). A/M: 19 paths and 59 reaction nodes screened. The separate parent racemic-ibuprofen run has 7 recovered paths and 25 node comparisons. No experimental literature superiority is claimed.

## Task 03 — Indole forward prediction

[Task and reactants](task-003-indole-forward-prediction/README.md) · [Literature references](../benchmarks/task-003-indole-forward-prediction/README.md) · [Results and all transcribed candidates](../results/task-003-indole-forward-prediction/README.md).

## Task 04 — Pd-NHC Suzuki–Miyaura blind optimization

[Task and inputs](task-004-pdnhc-suzuki-miyaura-optimization/README.md) · [Literature benchmark](../benchmarks/task-004-pdnhc-suzuki-miyaura-optimization/README.md) · [Results and comparisons](../results/task-004-pdnhc-suzuki-miyaura-optimization/README.md). Product prediction, Pd-NHC design candidates and a loading-aware frozen-yield study; no experimental validation.

## Task 05 — microwave catalytic amidation

[Task and inputs](task-005-microwave-catalytic-amidation/README.md) · [Literature benchmark](../benchmarks/task-005-microwave-catalytic-amidation/README.md) · [Results and comparisons](../results/task-005-microwave-catalytic-amidation/README.md). Blind condition audit, verified contextual amidation literature and a catalytic local design campaign with QC-flagged prior yields; benchmark NOT_EVALUABLE without the designated 2025 HTE paper.

## Task 06 — Green-solvent Suzuki–Miyaura optimization

[Task](task-006-green-solvent-suzuki-optimization/README.md) · [Literature benchmark](../benchmarks/task-006-green-solvent-suzuki-optimization/README.md) · [Results and comparisons](../results/task-006-green-solvent-suzuki-optimization/README.md). Blind solvent comparison against a verified 2025 ChemistryOpen paper; condition-aware design with a solvent-blind yield model; no experimental validation.

## Task 07 — Pd/NHC Suzuki–Miyaura solvent screen

[Task and inputs](task-007-pdnhc-suzuki-solvent-screen/README.md) · [Scoring](task-007-pdnhc-suzuki-solvent-screen/scoring.md). 10-condition-blind solvent screen benchmark (Suzuki–Miyaura, 4-chlorotoluene + phenylboronic acid → 4-phenyltoluene); yields withheld; model outputs reported as predictions, not measurements.

## Task 08 — Bayesian optimization of continuous-flow Suzuki–Miyaura

[Task and inputs](task-008-bayesian-optimization-flow-suzuki/README.md) · [Scoring](task-008-bayesian-optimization-flow-suzuki/scoring.md). Product/route-level validation of BO-optimized flow-Suzuki chemistry (sartan intermediate, 2-cyano-4′-methylbiphenyl); process-BO unenacted; no process-cost/PMI claims.

## Task 09 — Single-atom Pd1@C3N4 Buchwald–Hartwig amination

[Task and inputs](task-009-sac-buchwald-hartwig-amination/README.md) · [Scoring](task-009-sac-buchwald-hartwig-amination/scoring.md). Product/route/impurity validation of Buchwald–Hartwig amination on iodobenzene + morpholine; heterogeneous-catalyst operation unenacted; yield unavailable.

## Task 10 — Adagrasib second-generation process audit

[Task and inputs](task-010-adagrasib-second-gen-process/README.md) · [Scoring](task-010-adagrasib-second-gen-process/scoring.md). Route audit of the second-generation adagrasib (MRTX849) manufacturing process (Org. Lett. 2023, 25(6):944–949, PMID 36723667, PMC9942190); paper-reported step yields (94/81/79/70/78/90/85%) held evaluator-only; model outputs reported as predictions.

## Task 11 — Ceritinib DoE scale-up with source-gap disclosure

[Task and inputs](task-011-ceritinib-doe-scaleup/README.md) · [Scoring](task-011-ceritinib-doe-scaleup/scoring.md). SNAr route-development task on ceritinib (PubChem CID 57379345) with explicit source-status disclosure: no verifiable ceritinib DoE paper exists; grounded on verified structure + verified DoE methodology paper; penalizes inventing ceritinib DoE numbers.

## Task 12 — Pregabalin continuous-flow synthesis

[Task and inputs](task-012-pregabalin-continuous-flow/README.md) · [Scoring](task-012-pregabalin-continuous-flow/scoring.md). Flow-process planning for the key asymmetric conjugate-addition step of pregabalin (ACS Omega 2026, 11(35):52312–52331, PMID 42730214, PMC13563991); flow-reactor simulation and sustainability metrics unenacted; review-reported numbers held evaluator-only.

## Task 13 — Dilute extraction/workup DoE

[Task and inputs](task-013-dilute-workup-doe/README.md) · [Scoring](task-013-dilute-workup-doe/scoring.md). Extraction/recovery optimization by DoE/RSM on a verified environmental SPE dataset (Heliyon 2024, 10(23):e40583, PMID 39654765, PMC11625260); source-status disclosure: no pharmaceutical-workup DoE paper found; penalizes fabricating workup numbers.

## Task 14 — Shared synthetic routes for multiple APIs

[Task and inputs](task-014-shared-api-routes/README.md) · [Scoring](task-014-shared-api-routes/scoring.md). Multi-API route-tree and shared-intermediate detection across clonidine + the Seeberger modular platform APIs (Comm. Chem. 2026, 9:331, PMC13683395 + ACS Omega 2026, 11(35), PMID 42730214); source-status disclosure: no single multi-API shared-route paper; portfolio economics must be model-predicted with stated assumptions.

## Task 15 — DoE practical guide application (oxaborane optimization)

[Task and inputs](task-015-doe-practical-guide/README.md) · [Scoring](task-015-doe-practical-guide/scoring.md). DoE sequence (categorical → 2-level full factorial → RSM) applied to the verified Case Study II oxaborane optimization (ACS Catal. 2025, 15:8885–8893, doi 10.1021/acscatal.5c01626, PMID 40502975, PMC12150262); 15-run RSM table held evaluator-only; predicted yields >100% interpreted as the quantitative-yield plateau.

## Task 16 — Ni-catalyzed cyanation of aryl electrophiles with K4[Fe(CN)6]: blind route-to...

[Task and inputs](task-016-nic-cyanation-blind-eval/README.md) · [Scoring](task-016-nic-cyanation-blind-eval/scoring.md). Base-metal cross-coupling task grounded on PMID 40270882 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 17 — Continuous-flow nitrofurantoin/nifuroxazide synthesis with in-line acetyl nit...

[Task and inputs](task-017-flow-nitrofuran-nitrating-hazard/README.md) · [Scoring](task-017-flow-nitrofuran-nitrating-hazard/scoring.md). Continuous flow / hazardous reagents task grounded on PMID 40192450 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 18 — Engineered imine reductase for hydrazone reduction: substrate-fit and stereoe...

[Task and inputs](task-018-ired-hydrazone-reduction-fit/README.md) · [Scoring](task-018-ired-hydrazone-reduction-fit/scoring.md). Biocatalysis / enzyme engineering task grounded on PMID 40244857 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 19 — Losartan synthesis with green Pd nanoparticles: sustainability-versus-yield t...

[Task and inputs](task-019-losartan-green-pdnp-audit/README.md) · [Scoring](task-019-losartan-green-pdnp-audit/scoring.md). Green process chemistry task grounded on PMID 40509202 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 20 — Photoinduced Ru-catalyzed meta-C–H glycosylation: regiochemical-scope reasoning

[Task and inputs](task-020-ru-meta-ch-glycosylation-scope/README.md) · [Scoring](task-020-ru-meta-ch-glycosylation-scope/scoring.md). C–H functionalization task grounded on PMID 40568216 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 21 — Atomically dispersed Pd on porous carbon for Suzuki–Miyaura: dispersion-versu...

[Task and inputs](task-021-atomic-dispersion-pd-suzuki/README.md) · [Scoring](task-021-atomic-dispersion-pd-suzuki/scoring.md). Heterogeneous catalysis task grounded on PMID 40926748 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 22 — Flow-enabled alpha,alpha-difluoromethylene amines: additive and residence-tim...

[Task and inputs](task-022-flow-difluoromethylene-amines/README.md) · [Scoring](task-022-flow-difluoromethylene-amines/scoring.md). Flow chemistry / fluorination task grounded on PMID 41169087 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 23 — Regioselective electrosynthesis of pyrazolo[3,4-b]quinolin-5-ones: current/ti...

[Task and inputs](task-023-pyrazoloquinolinone-electro-synthesis/README.md) · [Scoring](task-023-pyrazoloquinolinone-electro-synthesis/scoring.md). Electroorganic synthesis task grounded on PMID 42432752 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 24 — Continuous manufacturing of albuterol sulfate (advanced manufacturing technol...

[Task and inputs](task-024-continuous-drug-substance-albuterol/README.md) · [Scoring](task-024-continuous-drug-substance-albuterol/scoring.md). Pharmaceutical manufacturing task grounded on PMID 41624704 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 25 — Photoelectrochemistry-promoted Ni-catalyzed C–O cross-coupling: condition-spa...

[Task and inputs](task-025-photoelectro-ni-c-o-coupling/README.md) · [Scoring](task-025-photoelectro-ni-c-o-coupling/scoring.md). Photoelectrochemistry task grounded on PMID 40746585 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 26 — Catalytic enantioselective 1,4-diboration of 1,2-dihydropyridines: stereochem...

[Task and inputs](task-026-enantioselective-diboration-scope/README.md) · [Scoring](task-026-enantioselective-diboration-scope/scoring.md). Asymmetric catalysis task grounded on PMID 40739855 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 27 — Deconstructive radical–radical coupling for programmable remote acylation: ba...

[Task and inputs](task-027-radical-radical-remote-acylation/README.md) · [Scoring](task-027-radical-radical-remote-acylation/scoring.md). Radical chemistry / photoredox task grounded on PMID 40425491 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 28 — Asymmetric hydrogen atom transfer with engineered cysteine: catalyst-design r...

[Task and inputs](task-028-asymmetric-hat-cysteine/README.md) · [Scoring](task-028-asymmetric-hat-cysteine/scoring.md). Enzymatic/asymmetric radical task grounded on PMID 41561428 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 29 — Comparative analysis of complanadine A total syntheses: route-efficiency and ...

[Task and inputs](task-029-complanadine-a-route-comparison/README.md) · [Scoring](task-029-complanadine-a-route-comparison/scoring.md). Total synthesis task grounded on PMID 41189907 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 30 — Copper-catalyzed sulfonylation of alkenes with CH3SSO3Na: deuterium-labeling ...

[Task and inputs](task-030-cu-sulfonylation-alkenes/README.md) · [Scoring](task-030-cu-sulfonylation-alkenes/scoring.md). Radical/photoredox sulfonylation task grounded on PMID 39987151 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 31 — Potassium-base-promoted intramolecular enolate–olefin metathesis: base-depend...

[Task and inputs](task-031-enolate-olefin-metathesis-base/README.md) · [Scoring](task-031-enolate-olefin-metathesis-base/scoring.md). Carbocycle construction task grounded on PMID 40767041 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 32 — Cannabidiol microencapsulation technique comparison: delivery-mechanism fit a...

[Task and inputs](task-032-cbd-microencapsulation-comparison/README.md) · [Scoring](task-032-cbd-microencapsulation-comparison/scoring.md). Formulation / microencapsulation task grounded on PMID 39529600 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 33 — Aerosolizable CBD nanosuspension: bottom-up design-parameter reasoning

[Task and inputs](task-033-cbd-aerosolizable-nanosuspension/README.md) · [Scoring](task-033-cbd-aerosolizable-nanosuspension/scoring.md). Formulation / nanosuspension task grounded on PMID 39659113 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 34 — Microemulsion vs nanoemulsion for (trans)dermal delivery: flux-enhancement me...

[Task and inputs](task-034-dermal-microemulsion-flux-reasoning/README.md) · [Scoring](task-034-dermal-microemulsion-flux-reasoning/scoring.md). Formulation / dermal delivery task grounded on PMID 39794642 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 35 — Nanocrystal formulations for physiological barriers: dissolution-versus-perme...

[Task and inputs](task-035-nanocrystal-physiological-barriers/README.md) · [Scoring](task-035-nanocrystal-physiological-barriers/scoring.md). Formulation / nanocrystals task grounded on PMID 39816376 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 36 — Electrosynthesis of atomically precise Au nanoclusters: size-focusing mechani...

[Task and inputs](task-036-au-nanocluster-electrosynthesis/README.md) · [Scoring](task-036-au-nanocluster-electrosynthesis/scoring.md). Electrosynthesis / nanomaterials task grounded on PMID 40079235 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 37 — Orodispersible films by hot-melt extrusion vs solvent casting: property-trade...

[Task and inputs](task-037-odf-hme-vs-casting/README.md) · [Scoring](task-037-odf-hme-vs-casting/scoring.md). Formulation / orodispersible films task grounded on PMID 40164416 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 38 — PCET-mediated deconstructive cross-coupling of aliphatic alcohols: bond-selec...

[Task and inputs](task-038-pcet-deconstructive-coupling/README.md) · [Scoring](task-038-pcet-deconstructive-coupling/scoring.md). Radical / photoredox task grounded on PMID 40181817 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 39 — Peroxygenase-catalysed C–H oxyfunctionalisation: site-selectivity and green-c...

[Task and inputs](task-039-perxygenase-ch-hydroxylation/README.md) · [Scoring](task-039-perxygenase-ch-hydroxylation/scoring.md). Biocatalysis / oxyfunctionalisation task grounded on PMID 40288850 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 40 — Ligand-exchange chromatography for valsartan chiral analysis on a non-chiral ...

[Task and inputs](task-040-valsartan-lec-chiral-analysis/README.md) · [Scoring](task-040-valsartan-lec-chiral-analysis/scoring.md). Analytical / chiral chromatography task grounded on PMID 40320241 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 41 — Monoclonal antibody purity control: impurity-classification and method-fit audit

[Task and inputs](task-041-mab-purity-control/README.md) · [Scoring](task-041-mab-purity-control/scoring.md). Bioanalysis / mAb purity task grounded on PMID 40345637 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 42 — Nanoclays in pharmaceutical formulations: intercalation-versus-exfoliation fi...

[Task and inputs](task-042-nanoclay-pharma-interaction/README.md) · [Scoring](task-042-nanoclay-pharma-interaction/scoring.md). Formulation / nanoclays task grounded on PMID 40495098 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 43 — End-functionalized biobased aliphatic polyesters: emission/thermal property-r...

[Task and inputs](task-043-biobased-polyester-endgroup/README.md) · [Scoring](task-043-biobased-polyester-endgroup/scoring.md). Polymer materials / sustainability task grounded on PMID 40519944 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 44 — Enantioselective (-)-gracilamine synthesis via tyrosine-derived oxazolidine: ...

[Task and inputs](task-044-gracilamine-oxazolidine-auxiliary/README.md) · [Scoring](task-044-gracilamine-oxazolidine-auxiliary/scoring.md). Asymmetric total synthesis task grounded on PMID 40590237 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 45 — Ir(III)-photocatalyzed stereoselective 2-azadiene synthesis: energy-transfer ...

[Task and inputs](task-045-ir-photocatalyzed-azadienes/README.md) · [Scoring](task-045-ir-photocatalyzed-azadienes/scoring.md). Photoredox catalysis task grounded on PMID 40638786 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 46 — Photocatalytic direct C3-amidation of 2H-indazole: site-selectivity and metal...

[Task and inputs](task-046-indazole-c3-amidation/README.md) · [Scoring](task-046-indazole-c3-amidation/scoring.md). Photocatalytic C–H functionalization task grounded on PMID 40705940 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 47 — Electrolyte-controlled regiodivergent continuous-flow electroselenocyclisatio...

[Task and inputs](task-047-flow-electroselenocyclization/README.md) · [Scoring](task-047-flow-electroselenocyclization/scoring.md). Flow electrochemistry task grounded on PMID 40755168 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 48 — Ruthenium-mediated N-arylation for DNA-encoded libraries: compatibility and s...

[Task and inputs](task-048-ru-n-arylation-del/README.md) · [Scoring](task-048-ru-n-arylation-del/scoring.md). DNA-encoded libraries task grounded on PMID 40934888 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 49 — Visible-light three-component Minisci-type reaction of 4-cyanopyridines: C2-s...

[Task and inputs](task-049-minisci-cyanopyridine-3component/README.md) · [Scoring](task-049-minisci-cyanopyridine-3component/scoring.md). Photoredox / Minisci chemistry task grounded on PMID 40944919 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 50 — Organocatalytic microfluidic double-layer capacitors: device-architecture rea...

[Task and inputs](task-050-microfluidic-dl-capacitors/README.md) · [Scoring](task-050-microfluidic-dl-capacitors/scoring.md). Materials / energy storage devices task grounded on PMID 40977072 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 51 — Electrochemical C–H functionalization and defunctionalization of polystyrene:...

[Task and inputs](task-051-polystyrene-ch-functionalization/README.md) · [Scoring](task-051-polystyrene-ch-functionalization/scoring.md). Polymer upcycling / electrochemistry task grounded on PMID 40998324 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 52 — Oral tablets with lactoferrin (cohesive biomacromolecule): compressibility-tr...

[Task and inputs](task-052-lactoferrin-tablet-cohesiveness/README.md) · [Scoring](task-052-lactoferrin-tablet-cohesiveness/scoring.md). Formulation / tabletability task grounded on PMID 41012489 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 53 — Continuous twin-screw wet granulation without granulation liquid: liquid-free...

[Task and inputs](task-053-twin-screw-dry-granulation/README.md) · [Scoring](task-053-twin-screw-dry-granulation/scoring.md). Continuous pharmaceutical manufacturing task grounded on PMID 41022316 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 54 — Enantioselective nucleophilic aromatic tele-substitution on tropone: leaving-...

[Task and inputs](task-054-tele-substitution-tropone/README.md) · [Scoring](task-054-tele-substitution-tropone/scoring.md). Asymmetric aromatic substitution task grounded on PMID 41032247 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 55 — CASP-guided retrosynthesis + automated flow synthesis of polysubstituted gent...

[Task and inputs](task-055-gentisaldehyde-casp-flow/README.md) · [Scoring](task-055-gentisaldehyde-casp-flow/scoring.md). Computer-aided synthesis planning / flow task grounded on PMID 41108614 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 56 — Active-learning ML interatomic potential for IR spectra of catalytically rele...

[Task and inputs](task-056-palirs-ir-mlip/README.md) · [Scoring](task-056-palirs-ir-mlip/scoring.md). Computational spectroscopy / ML task grounded on PMID 41181392 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 57 — Solvent evaporation and frozen liquid-crystalline order in amorphous itracona...

[Task and inputs](task-057-itraconazole-lc-evaporation/README.md) · [Scoring](task-057-itraconazole-lc-evaporation/scoring.md). Amorphous solid dispersion / liquid crystals task grounded on PMID 41249286 (PMC full text); model outputs reported as predictions, no experimental claims.

## Task 58 — Denaturation-dependent separation of circular vs linear RNA: method-mechanism...

[Task and inputs](task-058-circRNA-denaturation-separation/README.md) · [Scoring](task-058-circRNA-denaturation-separation/scoring.md). RNA analytics / separation task grounded on PMID 41261866 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 59 — Amino-thiourea organocatalytic asymmetric B(sp2)-to-B(sp3) transformation: st...

[Task and inputs](task-059-aminourea-boron-sp3/README.md) · [Scoring](task-059-aminourea-boron-sp3/scoring.md). Organocatalysis / main-group asymmetric synthesis task grounded on PMID 41290572 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 60 — Cation-ordered Li halospinel solid electrolytes via UMLIP+DFT screening: cost...

[Task and inputs](task-060-halospinel-mlip-screening/README.md) · [Scoring](task-060-halospinel-mlip-screening/scoring.md). Solid electrolytes / computational screening task grounded on PMID 41453055 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 61 — Strain-driven ring-opening metathesis polymerization: monomer-strain selectio...

[Task and inputs](task-061-romp-ring-strain-monomers/README.md) · [Scoring](task-061-romp-ring-strain-monomers/scoring.md). Polymer chemistry / ROMP task grounded on PMID 41885231 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 62 — Mechanically interlocked MOP elastomers as solid-state electrolytes: integrat...

[Task and inputs](task-062-mop-elastomer-electrolyte/README.md) · [Scoring](task-062-mop-elastomer-electrolyte/scoring.md). Metal-organic polyhedra / electrolytes task grounded on PMID 42134818 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 63 — Fe-catalyzed asymmetric NH2-amination of sulfenamides: stereogenic-at-sulfur ...

[Task and inputs](task-063-fe-nh2-amination-sulfenamides/README.md) · [Scoring](task-063-fe-nh2-amination-sulfenamides/scoring.md). Base-metal asymmetric catalysis task grounded on PMID 42323799 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 64 — Ru-catalyzed transfer/asymmetric transfer hydrogenation with DKR: scope-and-c...

[Task and inputs](task-064-ru-ath-dkr-scope/README.md) · [Scoring](task-064-ru-ath-dkr-scope/scoring.md). Asymmetric transfer hydrogenation task grounded on PMID 42519070 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 65 — Electrochemical MOF electrosynthesis mechanisms and electrical control: param...

[Task and inputs](task-065-mof-electrosynthesis-control/README.md) · [Scoring](task-065-mof-electrosynthesis-control/scoring.md). Electrochemical MOF synthesis task grounded on PMID 42622470 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.
