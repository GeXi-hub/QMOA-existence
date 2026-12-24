# Deduplication and scope — 25 December 2026 (second increment)

The supplied summary contains **21 numbered theorems and five numbered corollaries**, including previously recorded statements and unresolved proof reviews. The live baseline is 45 ordinary records. This update registers 12 additional family records (QMOA-046–057). The five corollaries are integrated into their parent proof notes, not counted independently. Results 17/18 are integrated into the stronger 19/20 records.

| Reported theorem | Disposition |
|---|---|
| 1 | Broad five-party assertion pending complete proof, especially even branches. Existing QMOA-016 includes (2,3,3,3,6); QMOA-020 covers the a=2 family. Do not infer all a,b from these. |
| 2 | QMOA-032, k=2 specialization; also linked from QMOA-010. Already recorded. |
| 3 | QMOA-022/023, n=5: exact six-party result. Already recorded. |
| 4 | QMOA-034. Already recorded. |
| 5–7 | Same proposed ternary refinements as the earlier [pending review](qmoa-dec25-review.md); no new full proof supplied. Retain proved scopes of QMOA-040/041. |
| 8 + Cor.1 | QMOA-046; conditional polynomial criterion, (6,9,27) specialization, partial overlap with existing layered-polynomial methods. |
| 9 | QMOA-047; sufficient four-column bound, not an iff. |
| 10 + Cor.2 | QMOA-048; sufficient five-column bound; larger-row extension included. |
| 11 + Cor.3 | QMOA-049; sufficient 2s bound, exact only for d=2. |
| 12 | QMOA-050; alternating form, exact under hypotheses. |
| 13 | QMOA-051; ternary characteristic, exact; even-exponent overlap with QMOA-050. |
| 14 | QMOA-052; additive direct sums, exact. |
| 15 | QMOA-053; exact two-projection conditions. |
| 16 | QMOA-054; odd characteristic residual branch; binary branch also implied by QMOA-055. |
| 17, 19 + Cor.4, Cor.5 | QMOA-055; general binary trace-subspace condition and its specializations, including d=3. |
| 18, 20 | QMOA-056; anti-diagonal condition, d=4 special case. |
| 21 | QMOA-057; exact q=25 ten-party family, including the important d=3,4 cases. |

## Representative range lookup

All entries below are specializations of the registered families; do not count every value of m as a new independent theorem. Lower endpoint is m=2. All stronger inequalities retain their hypotheses.

| N | k | Dimensions (repeated core notation) | Exact upper m | Source |
|---:|---:|---|---:|---|
| 6 | 2 | (m,12,16^[4]) | 3072 | QMOA-053 |
| 6 | 2 | (m,15,25^[4]) | 9375 | QMOA-053 |
| 8 | 3 | (m,6,9^[6]) | 486 | QMOA-049 |
| 8 | 3 | (m,12,16^[6]) | 3072 | QMOA-053 |
| 8 | 3 | (m,15,25^[6]) | 9375 | QMOA-053 |
| 8 | 3 | (m,21,49^[6]) | 50421 | QMOA-053 |
| 8 | 3 | (m,24,64^[6]) | 98304 | QMOA-053 |
| 9 | 3 | (m,6,9,27^[6]) | 39366 | QMOA-046 |
| 10 | 3 | (m,6,9,27^[7]) | 1062882 | QMOA-046 |
| 10 | 4 | (m,15,25^[8]) | 9375 | QMOA-057 |
| 10 | 4 | (m,20,25^[8]) | 12500 | QMOA-057 |
| 10 | 4 | (m,21,49^[8]) | 50421 | QMOA-053 |
| 12 | 5 | (m,27,81^[10]) | 177147 | QMOA-051 |
| 34 | 16 | (m,24,64^[32]) | 98304 | QMOA-055 |
| 36 | 17 | (m,32,64^[34]) | 131072 | QMOA-056 |
| 64 | 31 | (m,32,64^[62]) | 131072 | QMOA-056 |

In QMOA-057 the exact ranges for d=2 and 5 are 6250 and 15625 as upper endpoints respectively; these and other power/prime-layer cases may overlap known constructions. QMOA-057 removes the earlier restricted-evaluation condition for the stated n=8, q=25 case, not for every odd s. For QMOA-046 the explicit q=27 witnesses are verified; another unspecified candidate is not included. No assertions about unproved five- or seven-party branches are upgraded.

## Literature and internal boundaries

The prior registry already contains a coprime-polynomial criterion (QMOA-026), a one-variable odd-party family (027), and double-dimension lower ranges (024). The new family proofs use non-prime-power auxiliaries, subfield projection/phase matrices or larger label sets; these overlap older results in special cases. The 2,937 literature point entries are screened separately; absence of a match is not an originality finding. The prime-layer methods and divisibility conditions in Feng et al. 2023, Shi et al. 2022 and Pang et al. 2021 are relevant comparisons; Chen et al. 2026 requires fuller review. No exhaustive indirect coverage check is claimed. The new record status is priority pending (not confirmed first).

[Standalone proofs](qmoa-dec25-high-strength.md) · [Exact replay log](qmoa-dec25b-verification.txt). The V1.1.0 frozen archive and DOI remain unchanged.
