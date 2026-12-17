Task 002: post-hoc reference comparison

Reference identified: La Sala et al., mAbs (2026), DOI 10.1080/19420862.2026.2658902, PMCID PMC13128029.[2]
The native 9T46 mmCIF primary citation points to this article, which studies the same 40G5c panel.[2]

Published results
Unlike Task 001, this study seeks preferential binding at acidic pH.[2]
Its Table 1 SPR KD values (pH 6.0 / pH 7.4, nM) are: parent 29.8 / 31.9; T89D 177 / not determined; Q90E 101 / 743; I93H 53.5 / 114; double mutant 304 / not determined.[2]
The published conformational cluster counts (physiological / acidic) are: parent 167 / 126; T89D 278 / 143; Q90E 316 / 87; I93H 108 / 142; double mutant 267 / 204.[2]
The molecular simulations used pH 5.0/7.4, whereas the cited SPR assay used 6.0/7.4; these conditions are not interchangeable.[2]

Our frozen static results
The correct parent and four variants are represented in ten verified fixed-state Fab systems.
Mutation-site pKas: T89D Asp 10.37; Q90E Glu 6.74; I93H His 6.04; double-mutant Glu 6.75 and His 6.03.
Our calculated pH 5.0 / 7.4 protonated fractions are:
  T89D L89: 0.999996 / 0.998930.
  Q90E L90: 0.982128 / 0.179505.
  I93H L93: 0.916421 / 0.041826.
  Q90E_I93H L90: 0.982528 / 0.182921.
  Q90E_I93H L93: 0.914641 / 0.040913.
No correct-target production cluster counts, antibody-antigen KD, binding selectivity, contact frequencies or unbiased orientation distributions were generated.

Interpretation
Q90E and I93H have plausible static protonation changes, but protonation alone cannot establish binding selectivity: I93H is a useful weak-selectivity comparator in the experimental table.[2]
T89D remains nearly fully protonated in our static model at both conditions. Crucially, the paper explicitly treats mutation charge changes as deliberate mechanistic probes, not established physical titration transitions.[2]
Thus our T89D pKa disagrees with an imposed charge switch, not with a measured mutation-site titration curve. It does not invalidate either completed preparation or the published SPR observations.
Our matching imposed-state convention is setup agreement only, not reproduction of dynamics or affinity.
Do not interpret a missing SPR KD as zero affinity or an infinite selectivity ratio.
Our custom static orientation descriptors and alternative Kabat loop selections are not the publication's sampled, Chothia-based orientation/clustering observables; no degree-valued comparison or cluster-count error is justified.[2]

Provenance and scope
Both source articles were retrieved only for this separately recorded post-hoc comparison after checking frozen bundle hashes.
The generated CSV inputs were byte-matched to the frozen ZIP; historical wrong-target Task 002 simulations were excluded.
No MD, fitting, parameter/sequence change, task-definition edit or GitHub operation was performed. Existing reports, manifests, status and failed-attempt evidence were left unchanged.
Full source XML and retrieval provenance are stored beside the shared reference catalog.

Sources:
[2] https://pmc.ncbi.nlm.nih.gov/articles/PMC13128029 — La Sala et al. 2026: 40G5c anti-CD3, DOI 10.1080/19420862.2026.2658902
