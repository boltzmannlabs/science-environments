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

## Task 66 — ADC linker stability assessment and clinical-translation audit

[Task and inputs](task-066-adc-linker-stability-audit/README.md) · [Scoring](task-066-adc-linker-stability-audit/scoring.md). ADC linker stability task grounded on PMID 42025760 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 67 — ADC current landscape: antibody-linker-payload design-space audit

[Task and inputs](task-067-adc-payload-landscape/README.md) · [Scoring](task-067-adc-payload-landscape/scoring.md). ADC antibody-linker-payload design space task grounded on PMID 41184856 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 68 — Single-atom cocatalysts in photocatalysis: efficiency-factor audit

[Task and inputs](task-068-sa-cocatalyst-photocatalysis/README.md) · [Scoring](task-068-sa-cocatalyst-photocatalysis/scoring.md). Single-atom photocatalysis task grounded on PMID 39969405 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 69 — Metalloporphyrins in bio-inspired photocatalytic conversions: structure-funct...

[Task and inputs](task-069-metalloporphyrin-photocatalysis/README.md) · [Scoring](task-069-metalloporphyrin-photocatalysis/scoring.md). Metalloporphyrin photocatalysis task grounded on PMID 40009006 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 70 — Chiral COF membrane for enantioselective amino acid separation: pore-chiralit...

[Task and inputs](task-070-chiral-cof-membrane/README.md) · [Scoring](task-070-chiral-cof-membrane/scoring.md). Chiral COF membranes task grounded on PMID 39575974 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 71 — COF membranes: synthesis-strategy to separation-application mapping audit

[Task and inputs](task-071-cof-membrane-separation/README.md) · [Scoring](task-071-cof-membrane-separation/scoring.md). COF membranes task grounded on PMID 40305289 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 72 — Carbon-negative ammonia production from air: process-integration audit

[Task and inputs](task-072-carbon-negative-ammonia/README.md) · [Scoring](task-072-carbon-negative-ammonia/scoring.md). Carbon-negative ammonia task grounded on PMID 40741731 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 73 — Dual-action-only (AND-gated) PROTACs: logic-gated activation audit

[Task and inputs](task-073-dao-protac-logic/README.md) · [Scoring](task-073-dao-protac-logic/scoring.md). Logic-gated PROTACs task grounded on PMID 40063962 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 74 — PROTAC lessons from discovery to clinic: physicochemical-liability audit

[Task and inputs](task-074-protac-clinical-lessons/README.md) · [Scoring](task-074-protac-clinical-lessons/scoring.md). PROTAC physicochemical liabilities task grounded on PMID 41388140 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 75 — Photolithographic Micro-QLED fabrication for color-conversion microdisplays: ...

[Task and inputs](task-075-micro-qled-photolithography/README.md) · [Scoring](task-075-micro-qled-photolithography/scoring.md). Micro-QLED fabrication task grounded on PMID 41111095 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 76 — [18F]F-PSMA probe: radiofluorination chemistry and clinical-translation audit

[Task and inputs](task-076-f18-psma-probe-chemistry/README.md) · [Scoring](task-076-f18-psma-probe-chemistry/scoring.md). PSMA radiofluorination task grounded on PMID 39835550 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 77 — Chloride-gated 19F NMR chiral differentiation of amines: derivatizing-reagent...

[Task and inputs](task-077-19f-nmr-chiral-derivatizing/README.md) · [Scoring](task-077-19f-nmr-chiral-derivatizing/scoring.md). 19F NMR chiral differentiation task grounded on PMID 43123650 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 78 — Photo-accelerated solid-phase synthesis of oligo(triazole amide)s: CuAAC cycl...

[Task and inputs](task-078-oligotriazole-amide-photo/README.md) · [Scoring](task-078-oligotriazole-amide-photo/scoring.md). Oligo(triazole amide) synthesis task grounded on PMID 39535450 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 79 — Ionic-liquid gating of enol-keto tautomerism: single-molecule control audit

[Task and inputs](task-079-ionic-liquid-tautomer-gating/README.md) · [Scoring](task-079-ionic-liquid-tautomer-gating/scoring.md). Ionic-liquid tautomer gating task grounded on PMID 41746337 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 80 — Pyridinium-carboxylate-chloroacetic acid salt co-crystal: crystal-engineering...

[Task and inputs](task-080-pyridinium-cocrystal-structure/README.md) · [Scoring](task-080-pyridinium-cocrystal-structure/scoring.md). Pyridinium co-crystal engineering task grounded on PMID 39927309 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 81 — In situ cryo-EM structures of hantavirus glycoprotein tetramers: assembly-mec...

[Task and inputs](task-081-hantavirus-glycoprotein-cryoem/README.md) · [Scoring](task-081-hantavirus-glycoprotein-cryoem/scoring.md). Hantavirus glycoprotein assembly task grounded on PMID 41763200 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 82 — Electrochemical Cu2-xS transformation for selective CO2-to-formate conversion...

[Task and inputs](task-082-cus-co2-formate-selectivity/README.md) · [Scoring](task-082-cus-co2-formate-selectivity/scoring.md). CO2-to-formate electrocatalysis task grounded on PMID 40833244 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 83 — Bifunctional electrocatalysts for HER/OER: materials-design and stability audit

[Task and inputs](task-083-bifunctional-electrocatalyst-review/README.md) · [Scoring](task-083-bifunctional-electrocatalyst-review/scoring.md). Bifunctional HER/OER electrocatalysts task grounded on PMID 40842088 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 84 — Metalloporphyrin/phthalocyanine catalysts for electrocatalytic nitrogen fixat...

[Task and inputs](task-084-metalloporphyrin-nrr/README.md) · [Scoring](task-084-metalloporphyrin-nrr/scoring.md). Electrocatalytic nitrogen fixation task grounded on PMID 40936100 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 85 — Scalable mechanochemical synthesis of biotin[6]uril: grinding-parameter and s...

[Task and inputs](task-085-mechanochemical-biotin-uril/README.md) · [Scoring](task-085-mechanochemical-biotin-uril/scoring.md). Mechanochemical biotin[6]uril synthesis task grounded on PMID 39745771 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 86 — Oral macrocyclic peptide PCSK9 inhibitor (MK-0616): oral-bioavailability desi...

[Task and inputs](task-086-oral-pcsk9-macrocyclic-peptide/README.md) · [Scoring](task-086-oral-pcsk9-macrocyclic-peptide/scoring.md). Oral macrocyclic peptide PCSK9 inhibitors task grounded on PMID 38285643 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 87 — Oriented titanium-MOF membrane for hydrogen purification: membrane-orientatio...

[Task and inputs](task-087-timof-membrane-h2-purification/README.md) · [Scoring](task-087-timof-membrane-h2-purification/scoring.md). Ti-MOF hydrogen purification membranes task grounded on PMID 39318227 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 88 — IgE N-glycosylation in allergy and parasitic defense: glycoform-function audit

[Task and inputs](task-088-adge-igg-glycan-audit/README.md) · [Scoring](task-088-adge-igg-glycan-audit/scoring.md). IgE N-glycosylation task grounded on PMID 40322856 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 89 — Viologen-cucurbit[n]uril supramolecular interactions: binding-affinity and ap...

[Task and inputs](task-089-viologen-cb-nuclear/README.md) · [Scoring](task-089-viologen-cb-nuclear/scoring.md). Viologen-cucurbituril supramolecular chemistry task grounded on PMID 40719160 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 90 — Small nucleic acid therapeutics: delivery and chemical-modification landscape...

[Task and inputs](task-090-small-nucleic-acid-therapeutics/README.md) · [Scoring](task-090-small-nucleic-acid-therapeutics/scoring.md). Small nucleic acid therapeutics task grounded on PMID 40059188 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 91 — Sustainable synthesis of medicinally important heterocycles: green-metrics audit

[Task and inputs](task-091-sustainable-heterocycle-synthesis/README.md) · [Scoring](task-091-sustainable-heterocycle-synthesis/scoring.md). Sustainable heterocycle synthesis task grounded on PMID 39819548 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 92 — Computer-aided drug discovery for undruggable targets: method-capability audit

[Task and inputs](task-092-undruggable-target-cadd/README.md) · [Scoring](task-092-undruggable-target-cadd/scoring.md). CADD for undruggable targets task grounded on PMID 40423592 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 93 — Scalable total synthesis of saxitoxin: route-efficiency and scalability audit

[Task and inputs](task-093-saxitoxin-total-synthesis/README.md) · [Scoring](task-093-saxitoxin-total-synthesis/scoring.md). Saxitoxin total synthesis task grounded on PMID 40858250 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 94 — Azobenzene-oxindole photochromic dyads: multi-geometry photophysical audit

[Task and inputs](task-094-azobenzene-oxindole-photoswitch/README.md) · [Scoring](task-094-azobenzene-oxindole-photoswitch/scoring.md). Photochromic dyads task grounded on PMID 40126028 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 95 — Generative deep learning for de novo antibiotic design: fragment-based genera...

[Task and inputs](task-095-generative-antibiotic-design/README.md) · [Scoring](task-095-generative-antibiotic-design/scoring.md). Generative antibiotic design task grounded on PMID 40816267 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 96 — Edge-surface-inter carbon nanoarchitecture on silicon anodes: volume-change m...

[Task and inputs](task-096-si-carbon-nanoarchitecture-anode/README.md) · [Scoring](task-096-si-carbon-nanoarchitecture-anode/scoring.md). Silicon anode nanoarchitecture task grounded on PMID 40259736 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 97 — Biomimetic piezoelectric hydrogel for spinal cord injury: energy-metabolism r...

[Task and inputs](task-097-piezoelectric-hydrogel-sci/README.md) · [Scoring](task-097-piezoelectric-hydrogel-sci/scoring.md). Piezoelectric hydrogel task grounded on PMID 40303325 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 98 — Chemically stable photocaged noradrenaline: cage-photophysical and release audit

[Task and inputs](task-098-photocaged-noradrenaline/README.md) · [Scoring](task-098-photocaged-noradrenaline/scoring.md). Photocaged noradrenaline task grounded on PMID 40626729 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 99 — Glycolysis-compatible urethanases for polyurethane recycling: GNN-guided enzy...

[Task and inputs](task-099-urethanase-pu-recycling/README.md) · [Scoring](task-099-urethanase-pu-recycling/scoring.md). Polyurethane-degrading urethanases task grounded on PMID 41166494 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 100 — Superacid-resistant macrocyclic BODIPYs: boron-chelation stability audit

[Task and inputs](task-100-superacid-bodipy-calixpyrrole/README.md) · [Scoring](task-100-superacid-bodipy-calixpyrrole/scoring.md). Superacid-resistant BODIPYs task grounded on PMID 41856999 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 101 — Durable all-inorganic perovskite tandem photovoltaics: cation-substitution st...

[Task and inputs](task-101-inorganic-perovskite-tandem/README.md) · [Scoring](task-101-inorganic-perovskite-tandem/scoring.md). All-inorganic perovskite tandem PV task grounded on PMID 39608398 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 102 — Pixelated quantum-dot superlattice LEDs: spatially-coherent film fabrication ...

[Task and inputs](task-102-pixelated-qd-superlattice-led/README.md) · [Scoring](task-102-pixelated-qd-superlattice-led/scoring.md). Quantum-dot superlattice LEDs task grounded on PMID 41986716 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 103 — Biocatalytic cascade manufacture of macrocyclic peptide enlicitide: cascade-d...

[Task and inputs](task-103-enlicitide-biocatalytic-cascade/README.md) · [Scoring](task-103-enlicitide-biocatalytic-cascade/scoring.md). Biocatalytic macrocyclic peptide manufacture task grounded on PMID 42096573 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 104 — High-voltage anode-free sodium-sulfur batteries: voltage and sodium-economy a...

[Task and inputs](task-104-anode-free-na-s-battery/README.md) · [Scoring](task-104-anode-free-na-s-battery/scoring.md). Anode-free sodium-sulfur batteries task grounded on PMID 41501193 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 105 — Water as a gas separation membrane: capillary-stabilized liquid membrane audit

[Task and inputs](task-105-water-gas-separation-membrane/README.md) · [Scoring](task-105-water-gas-separation-membrane/scoring.md). Water gas-separation membranes task grounded on PMID 41872186 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 106 — Hydrophilic pyrene-based COFs (COF-JLU71/72): hydrogen-bond-network and water...

[Task and inputs](task-106-hydrophilic-pyrene-cof-h2/README.md) · [Scoring](task-106-hydrophilic-pyrene-cof-h2/scoring.md). Pyrene-based COFs task grounded on PMID 40820241 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 107 — Hard-carbon sodium-ion anodes: dual storage-mechanism and capacity audit

[Task and inputs](task-107-hard-carbon-na-anode/README.md) · [Scoring](task-107-hard-carbon-na-anode/scoring.md). Hard-carbon sodium-ion anodes task grounded on PMID 40428987 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 108 — Microwave-assisted catalyst-free depolymerization of RAFT-terminated PMMA: gr...

[Task and inputs](task-108-mw-depolymerization-pmma/README.md) · [Scoring](task-108-mw-depolymerization-pmma/scoring.md). Microwave RAFT depolymerization task grounded on PMID 40540726 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 109 — Porphyrin-azoheteroarene photoswitches: visible-light switching and photophys...

[Task and inputs](task-109-porphyrin-azoheteroarene-switch/README.md) · [Scoring](task-109-porphyrin-azoheteroarene-switch/scoring.md). Porphyrin photoswitches task grounded on PMID 40861300 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 110 — AI-driven computational antibody design: generative-model capability and vali...

[Task and inputs](task-110-ai-antibody-design/README.md) · [Scoring](task-110-ai-antibody-design/scoring.md). Computational antibody design task grounded on PMID 40677216 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 111 — In operando PEC measurement of individual Al:SrTiO3/Rh2-yCryO3 particles: ene...

[Task and inputs](task-111-pec-particle-water-splitting/README.md) · [Scoring](task-111-pec-particle-water-splitting/scoring.md). In operando PEC particles task grounded on PMID 40855642 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 112 — Potential-switchable viscoelasticity of BSA protein nanolayers at water|fluor...

[Task and inputs](task-112-potential-switchable-protein-nanolayer/README.md) · [Scoring](task-112-potential-switchable-protein-nanolayer/scoring.md). Protein nanolayer viscoelasticity task grounded on PMID 40590953 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 113 — Dielectrocapillarity: electric-field-gradient control of polar fluids at micr...

[Task and inputs](task-113-dielectrocapillarity-fluid-control/README.md) · [Scoring](task-113-dielectrocapillarity-fluid-control/scoring.md). Dielectrocapillarity fluid control task grounded on PMID 41680166 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 114 — Ultra-efficient microwave solid-phase peptide synthesis: waste-reduction and ...

[Task and inputs](task-114-microwave-spps-efficiency/README.md) · [Scoring](task-114-microwave-spps-efficiency/scoring.md). Microwave SPPS task grounded on PMID 40531468 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.

## Task 115 — Acyclic nucleotide analogs as CD73 inhibitors: linker-length SAR and structur...

[Task and inputs](task-115-acyclic-nucleotide-antagonist-cd73/README.md) · [Scoring](task-115-acyclic-nucleotide-antagonist-cd73/scoring.md). Acyclic nucleotide CD73 inhibitors task grounded on PMID 40378575 (PubMed abstract + metadata); model outputs reported as predictions, no experimental claims.
