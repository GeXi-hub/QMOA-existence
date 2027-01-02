# Quantum Mixed Orthogonal Arrays: Existence Results

**[Fixed research references and incremental update citations](RESEARCH_UPDATES.md)**


**gexi · Living register · 29 December 2026** (frozen research archive V1.1.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25553970.svg)](https://doi.org/10.5281/zenodo.25553970) · [All versions (concept DOI)](https://doi.org/10.5281/zenodo.25553969) · [ORCID](https://orcid.org/0009-0009-3316-5622)

**[Explore the interactive QMOA Existence Atlas](https://gexi-hub.github.io/QMOA-existence/)** · Search by subsystem count, strength and attribution; browse the seven-party parameter map.

**[Download the complete versioned archive](https://github.com/GeXi-hub/QMOA-existence/releases/tag/v1.1.0)** · 126 files · SHA-256: `a8847a4bfaca0fccce1dac79649667c426de975071df4bf453ee3a3fc25af2cc`

An existence-results archive for heterogeneous quantum mixed orthogonal arrays (QMOAs), using the double-sum definition of Pang, Zhang and Zhang. It records theorem statements, mathematical proofs, computational certificates and scoped comparisons with the literature. The AME existence archive, comprehensive quantum-combinatorial archive and separate literature survey are not duplicated here.


**[Theorem-by-theorem literature coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html)** · [Living literature survey](https://gexi-hub.github.io/QMOA-existence-survey/) · compare exact points and broader source methods; no global priority certification.

## 2 January 2027 — latest English supplements and proof alignment

[Archive alignment and theorem concordance](QMOA_ARCHIVE_ALIGNMENT_2027-01-02.md) · five-, six- and seven-party R49: [preprint](https://gexi-hub.github.io/preprints/xg-2026-004/), [concept DOI](https://doi.org/10.5281/zenodo.25861293), [fixed English supplement v1.1.0](https://doi.org/10.5281/zenodo.25869367) · general heterogeneous uniform states V65: [preprint](https://gexi-hub.github.io/preprints/xg-2026-005/), [concept DOI](https://doi.org/10.5281/zenodo.25861346), [fixed English supplement v1.1.0](https://doi.org/10.5281/zenodo.25870209). The latest ordinary-existence scope and two exact six-party ranges are linked to existing IDs. No new independent theorem IDs, no changed historical DOI.

## Latest research increment — 29 December 2026

**[QMOA-046: recovered second CRT sufficient branch](https://github.com/GeXi-hub/QMOA-existence/blob/84680e5dfafaf76314a66d26a0c786bbe225a0a8/qmoa-dec29-partial-crt.md)** · For a=pʳc, aB≤q and the specified polynomial conditions, the range extends to m≤pʳB q^(n−2k+2). Example: strength 3 on (m,12,27^[6]) for 2≤m≤4374. This adds the omitted branch to the existing record, not a new theorem ID. [Verifier](https://github.com/GeXi-hub/QMOA-existence/blob/84680e5dfafaf76314a66d26a0c786bbe225a0a8/verify_partial_crt_dec29.py) · [Exact replay](https://github.com/GeXi-hub/QMOA-existence/blob/84680e5dfafaf76314a66d26a0c786bbe225a0a8/qmoa-dec29-partial-crt-verification.txt). Frozen DOI unchanged.

## Prior research increment — 28 December 2026

**[QMOA-040 and QMOA-041: strengthened ternary-factor existence](qmoa-dec28-strength3.md)** · For q≥4 with v₃(q)=1, only ten deficits remain outside the sufficient range. At q=6, 271 proved first dimensions, formerly 26; 245 additional indexed values. [Exact replay](qmoa-dec28-verification.txt) · [Verifier](verify_qmoa_dec28_strength3.py) · [271-point CSV](qmoa-dec28-q6.csv). Two existing family records strengthened, no additional theorem IDs or new DOI.

## Prior research increment — 25 December 2026 (third update)

[Full proof notes: QMOA-058–060](qmoa-dec25c-expanded.md) · 60 ordinary living records, five separate strengthened records. The five-party doubled-level family has two unresolved small cases; the parent encoding and partial-column Fourier construction are separate sufficient criteria. Priority remains pending; earlier proofs and the frozen DOI are unchanged.

## Prior research increment — 25 December 2026 (second update)

**[High-strength theorem proof notes](qmoa-dec25-high-strength.md)** · [Deduplication and representative ranges](qmoa-dec25b-review.md) · [Exact replay log](qmoa-dec25b-verification.txt)

12 recovered family records QMOA-046–057, including the CRT phase construction, subfield and finite-plane constructions, binary anti-diagonal and q=25 ten-party classifications. Five corollaries are included with their parent results; two strengthened cases are integrated. Four older proposals remain pending full proof review. 57 ordinary living records and five separate strengthened records. Priority remains pending.

## Prior research increment — 25 December 2026

**[General recursions and full proofs](qmoa-dec25-recursions.md)** · [Deduplication / pending review](qmoa-dec25-review.md)

- Four recovered result records QMOA-042–045: two conditional recursions and two internal corollaries.
- Four proposed five/six/seven-party statements already follow from QMOA-032, 023, 022 and 034. Three ternary-factor refinements are pending proof review, outside the existence count.
- 45 ordinary living records at that date, five separate strengthened records. The V1.1.0 DOI remains frozen.

## Prior research increment — 23 December 2026

**[Seven-party strength-three classification and certificates](qmoa-dec23-strength3.md)** · [Live register](results-live.json)

- QMOA-034 now covers every admissible integer m for q ≥ 4, v₃(q) ≠ 1, with 8 ≤ m ≤ 8q². At q=4: 121/121, replacing the earlier 93/121 subset.
- QMOA-040 and QMOA-041 formerly supplied sufficient ternary-factor constructions including 26 values at q=6; superseded by the 28 December strengthening above.
- 41 ordinary records at that date and 5 separate strengthened records; these are not independent new theorems. The 39 archived records and V1.1.0 DOI remain frozen.

## Research highlights
- Exact ordinary existence criteria and explicit constructions for five-party heterogeneous local dimensions, including (3,3,4,4,4), (2,8s,9s,12s,12s) for s≥1, and (2,6s,6s,8s,9s) for s≥2.
- Strength-two constructions in six and seven parties, plus general odd-party existence criteria with multiple auxiliary dimensions (QMOA-031 and QMOA-032). The exact conditions and threshold formulas are in the proof notes.
- Seven-party strength-three constructions with local dimensions (m,q,q,q,q,q,q), notably the q=4,6,10 cases in QMOA-036 and QMOA-037.
- Five separately recorded strengthened results on full-support equimodular states, orthogonal rows and complete bases. These do not constitute five extra ordinary existence families.

## Scope and evidence
The frozen ordinary register contains 39 records: 32 partially overlapping results, five internal corollaries, one parameter summary and one priority-pending record. These are not 39 independent new theorems. Literature-derived ranges and internal overlaps are credited; a construction-specific obstruction does not prove global novelty or nonexistence. Proof status and literature coverage are kept separate in the [registry](results.json) and [audit](theorem-audit.csv). Some proof checks remain incomplete; no formal proof-assistant verification or external peer review is claimed.

The archive uses the [Pang double-sum definition](https://doi.org/10.1587/transfun.2020EAL2007); for ordinary results it does not impose row orthogonality or rowwise uniformity. See [definition and equivalence](definition.md). The preserved source theorem statements and proof notes are in Chinese with mathematical LaTeX, so the proofs are not altered by translation. No complete paper PDF or TeX manuscript is included.

## Ordinary existence register

| Record | Subject | Parties | Strength | Attribution status |
|---|---|---|---|---|
| [QMOA-001](proofs/QMOA-001.md) | Five parties with one variable local dimension | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-001) |
| [QMOA-002](proofs/QMOA-002.md) | Five local dimensions that are powers of a common integer | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-002) |
| [QMOA-003](proofs/QMOA-003.md) | Five parties with three equal local dimensions | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-003) |
| [QMOA-004](proofs/QMOA-004.md) | Five-party common-factor construction | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-004) |
| [QMOA-005](proofs/QMOA-005.md) | Five-party construction with first dimension two | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-005) |
| [QMOA-006](proofs/QMOA-006.md) | Two sufficient conditions involving common factors | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-006) |
| [QMOA-007](proofs/QMOA-007.md) | Five-party construction with a larger common factor | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-007) |
| [QMOA-008](proofs/QMOA-008.md) | Five-party local-dimension product construction | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-008) |
| [QMOA-009](proofs/QMOA-009.md) | Product constructions from orthogonal arrays | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-009) |
| [QMOA-010](proofs/QMOA-010.md) | Five-party construction with two dimension multipliers | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-010) |
| [QMOA-011](proofs/QMOA-011.md) | Five-party common-factor criterion | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-011) |
| [QMOA-012](proofs/QMOA-012.md) | Five-party corollary with common base dimension | 5 parties | 2 | Internal corollary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-012) |
| [QMOA-013](proofs/QMOA-013.md) | Five-party orthogonal-projection construction | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-013) |
| [QMOA-014](proofs/QMOA-014.md) | Five-party orthogonal projection with divisibility conditions | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-014) |
| [QMOA-015](proofs/QMOA-015.md) | Five-party parameters involving dimensions 12 or 18 | 5 parties | 2 | Parameter summary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-015) |
| [QMOA-016](proofs/QMOA-016.md) | Four special five-party dimension tuples | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-016) |
| [QMOA-017](proofs/QMOA-017.md) | Five parties with dimensions (3,3,4,4,4) | 5 parties | 2 | Priority pending  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-017) |
| [QMOA-018](proofs/QMOA-018.md) | Two tensor-product families of five-party parameters | 5 parties | 2 | Internal corollary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-018) |
| [QMOA-019](proofs/QMOA-019.md) | Five parties with dimensions (2,8s,9s,12s,12s) | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-019) |
| [QMOA-020](proofs/QMOA-020.md) | Five parties with dimensions (2,s,s,s,2s) and (2,6s,6s,8s,9s) | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-020) |
| [QMOA-021](proofs/QMOA-021.md) | Five parties with dimensions (2,q−1,q,q,q) | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-021) |
| [QMOA-022](proofs/QMOA-022.md) | General strength-two classification with one variable initial dimension | General | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-022) |
| [QMOA-023](proofs/QMOA-023.md) | Strength-two construction with an odd number of qubit subsystems | General | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-023) |
| [QMOA-024](proofs/QMOA-024.md) | Six-party results with dimensions (a,b,q,q,q,q) | 6 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-024) |
| [QMOA-025](proofs/QMOA-025.md) | Seven-party strength-two classification with dimensions (m,d,d,q,q,q,q) | 7 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-025) |
| [QMOA-026](proofs/QMOA-026.md) | General dimension construction using linear codes | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-026) |
| [QMOA-027](proofs/QMOA-027.md) | Local dimensions for maximal strength in an odd number of parties | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-027) |
| [QMOA-028](proofs/QMOA-028.md) | Local dimensions with common prime-power factors | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-028) |
| [QMOA-029](proofs/QMOA-029.md) | Sufficient conditions for long arrays | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-029) |
| [QMOA-030](proofs/QMOA-030.md) | General heterogeneous strength-two construction | General | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-030) |
| [QMOA-031](proofs/QMOA-031.md) | Exact existence criterion for odd-party arrays with multiple auxiliary dimensions | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-031) |
| [QMOA-032](proofs/QMOA-032.md) | Reduced sufficient threshold for the general construction | General | general k | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-032) |
| [QMOA-033](proofs/QMOA-033.md) | Prime-power auxiliary-dimension corollary | General | general k | Internal corollary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-033) |
| [QMOA-034](qmoa-dec23-strength3.md) | Exact seven-party strength-three classification; 121 values at q=4 | 7 parties | 3 | Scoped candidate / overlap (live; [archived subset](https://github.com/GeXi-hub/QMOA-existence/blob/v1.1.0/proofs/QMOA-034.md))  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-034) |
| [QMOA-035](proofs/QMOA-035.md) | Five-party construction with an auxiliary integer factor | 5 parties | 2 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-035) |
| [QMOA-036](proofs/QMOA-036.md) | Seven-party strength three: six four-dimensional parties | 7 parties | 3 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-036) |
| [QMOA-037](proofs/QMOA-037.md) | Seven-party strength three: six parties of dimension six or ten | 7 parties | 3 | Partial overlap / scoped candidate  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-037) |
| [QMOA-038](proofs/QMOA-038.md) | Conditional strength-three extension by a factor of six | 7 parties | 3 | Internal corollary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-038) |
| [QMOA-039](proofs/QMOA-039.md) | Strength-three extension to composite dimensions with factor four | 7 parties | 3 | Internal corollary  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-039) |
| [QMOA-040](qmoa-dec28-strength3.md) | Ternary-factor sufficient range | 7 parties | 3 | Scoped candidate / overlap (live)  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-040) |
| [QMOA-041](qmoa-dec28-strength3.md) | 271 values at q=6 | 7 parties | 3 | Scoped candidate / overlap (live)  · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-041) |

| [QMOA-042](qmoa-dec25-recursions.md) | Strength-preserving uniform-state recursion | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-042) |
| [QMOA-043](qmoa-dec25-recursions.md) | Two-uniform recursion for all integer local dimensions | General | 2 | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-043) |
| [QMOA-044](qmoa-dec25-recursions.md) | Three-uniform families for every integer q | General | 3 | Internal corollary · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-044) |
| [QMOA-045](qmoa-dec25-recursions.md) | Higher-strength family by recursion | General | k | Internal corollary · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-045) |

| [QMOA-046](https://github.com/GeXi-hub/QMOA-existence/blob/84680e5dfafaf76314a66d26a0c786bbe225a0a8/qmoa-dec29-partial-crt.md) | Coprime polynomial encoding with mixed auxiliary dimensions (including recovered sufficient branch) | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-046) |
| [QMOA-047](qmoa-dec25-high-strength.md) | Binary four-column phase construction | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-047) |
| [QMOA-048](qmoa-dec25-high-strength.md) | Five-column phase construction and row concatenation | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-048) |
| [QMOA-049](qmoa-dec25-high-strength.md) | Subfield two-block construction | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-049) |
| [QMOA-050](qmoa-dec25-high-strength.md) | Alternating form over a subfield | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-050) |
| [QMOA-051](qmoa-dec25-high-strength.md) | Ternary characteristic complete three-block range | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-051) |
| [QMOA-052](qmoa-dec25-high-strength.md) | Additive direct-sum three-block construction | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-052) |
| [QMOA-053](qmoa-dec25-high-strength.md) | Two evaluation projection values | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-053) |
| [QMOA-054](qmoa-dec25-high-strength.md) | Restricted projection for odd extension degree | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-054) |
| [QMOA-055](qmoa-dec25-high-strength.md) | Binary trace-subspace full-range theorem | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-055) |
| [QMOA-056](qmoa-dec25-high-strength.md) | Binary anti-diagonal full-range theorem | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-056) |
| [QMOA-057](qmoa-dec25-high-strength.md) | Ten-party strength-four q=25 classification | 10 | 4 | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-057) |
| [QMOA-058](qmoa-dec25c-expanded.md) | Five-party classification with a doubled level | 5 | 2 | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-058) |
| [QMOA-059](qmoa-dec25c-expanded.md) | Strength increase by AME parent encoding | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-059) |
| [QMOA-060](qmoa-dec25c-expanded.md) | Partial-column Fourier construction | General | k | Priority pending · [Coverage](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#QMOA-060) |

## Strengthened results

See [five strengthened records](seven-strengthened.md), [machine-readable register](strengthened-results.json) and [supporting mathematics](proofs/seven8-positive-support.md). These properties require their own hypotheses and are not inferred from ordinary existence. [All five coverage notes](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html#S7-01).

## Reproducibility

- [Core candidates and coverage boundaries](core-candidates-v110.md)
- [Latest audit](audit-v110.md), [foundation checks](verification-v110.txt) and [references](references.md).
- [Integrity-check script](verify_registry.py). The exact finite checks accompany their original proof notes; registry checks do not verify general proofs.
- [Original V1.1.0 atlas preview](https://github.com/GeXi-hub/QMOA-existence/blob/v1.1.0/index.html) (archived source, Chinese mathematical records).

Original code: [MIT](LICENSE-CODE); original proof notes and data: [CC BY 4.0](LICENSE-RESULTS.md). Third-party rights are retained. See [citation metadata](CITATION.cff).



## Automated literature screening

The [coverage register](https://gexi-hub.github.io/QMOA-existence-survey/coverage.html) distinguishes known parameters, method-derived subfamilies, internal corollaries and remaining priority questions. The [read-only overlap workflow](https://github.com/GeXi-hub/QMOA-existence/actions) runs [point matching](scan_overlap.py) against the public survey when the research register changes. It reports exact membership and review leads, not automatic priority conclusions. The survey also runs the scanner on updates and daily. The frozen research archive, proof files and DOI are unchanged.
