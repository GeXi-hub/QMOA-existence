# QMOA archive alignment — 2 January 2027

This is an incremental bibliographic and proof-index update. It connects the living QMOA register to the two released English verification archives and the corresponding publicly available full manuscripts. It does not replace the frozen QMOA Existence v1.1.0 archive, change its DOI, or announce a new independent theorem. The ordinary living register has 60 existing IDs; the five strengthened-property records are distinct.

## 1. Authoritative references

| Research manuscript | Full English manuscript | Supplement series (concept DOI) | Fixed supplement used by the manuscript |
|---|---|---|---|
| Xi Ge, Yajuan Zang and Zihong Tian, *Existence of Five-, Six-, and Seven-Party Quantum Mixed Orthogonal Arrays* (R49; personal preprint v2) | [Landing page](https://gexi-hub.github.io/preprints/xg-2026-004/) · [PDF](https://gexi-hub.github.io/preprints/xg-2026-004/paper-v2.pdf) · [TeX](https://gexi-hub.github.io/preprints/xg-2026-004/paper-v2.tex) | [10.5281/zenodo.25861293](https://doi.org/10.5281/zenodo.25861293) | [10.5281/zenodo.25869367](https://doi.org/10.5281/zenodo.25869367), v1.1.0 |
| Xi Ge, Yajuan Zang and Zihong Tian, *Existence of uniform states in heterogeneous multipartite quantum systems* (V65; personal preprint v3) | [Landing page](https://gexi-hub.github.io/preprints/xg-2026-005/) · [PDF](https://gexi-hub.github.io/preprints/xg-2026-005/paper-v3.pdf) · [TeX](https://gexi-hub.github.io/preprints/xg-2026-005/paper-v3.tex) | [10.5281/zenodo.25861346](https://doi.org/10.5281/zenodo.25861346) | [10.5281/zenodo.25870209](https://doi.org/10.5281/zenodo.25870209), v1.1.0 |

The concept DOIs identify the supplemental series; the fixed DOIs identify the cited versions. They are not new manuscript DOIs. Previous releases remain available. The first supplement provides detailed constructions and exact verification (R49 reference 44); the second supplies English supplementary sections A–D, construction data, verification programs and logs. Sections A–B give detailed two-uniform constructions, C contains the projection constructions for V65 Theorem 5 and D compares prior existence results. Finite verification is evidence for its stated finite scope, not a substitute for the mathematical argument.

The exact public source commits are [R49 source](https://github.com/GeXi-hub/gexi-hub.github.io/blob/0855a083e0a4cf0df067211e3bf3d6ce95903582/preprints/xg-2026-004/paper-v2.tex) and [V65 source](https://github.com/GeXi-hub/gexi-hub.github.io/blob/36ca84f3df02ae62923e19e949a3e585cab747ef/preprints/xg-2026-005/paper-v3.tex).

## 2. Five-, six- and seven-party manuscript R49: concordance

The source is the released manuscript R49. Numbering below is that manuscript's numbering, not the numbering of the original frozen register. The row-count parameter R is an arbitrary positive integer in the ordinary double-sum definition. No row-orthogonality or individual-row uniformity is inferred.

| R49 result | Related living IDs | Scope of index entry |
|---|---|---|
| Theorem 1 | QMOA-002 | Five common-base powers: exact exponent inequality. |
| Theorem 2 | QMOA-016, 017, 019, 020 | Four explicit tuples, (3,3,4,4,4), and two tensor-growth families. |
| Theorem 3(1)–(6) | QMOA-003–007, 021 | Three-equal-level conditions and their necessary/sufficient refinements, common-factor and first-dimension-two criteria; additionally the sufficient adjacent-dimension branch q=2r for odd composite r not in {9,15,25}. |
| Theorem 4(1) | QMOA-008 | Product-level classification: for Q≥3, 1≤x≤y≤z and m≥2, the tuple (m,Qx,Qy,Qz,Qxyz) exists iff z²≤m≤Q²; if Q=2, additionally m∈{2,4}. |
| Theorem 4(2) | QMOA-035 | With Q≥3, a≥2, h≥1, 2≤t,u≤ah, s=a²h and S=tsu, the exact interval is a³h²≤m≤aQ² under a dividing m. If a=r², r≥2 and r divides u, this divisibility condition is unnecessary. |
| Theorem 5(1) | QMOA-010; overlaps QMOA-032 | For 2≤s≤t, necessary range st≤m≤sQ²/t. Sufficiency in the parity/divisibility branch and square-ratio branch is given by the theorem. For t=sh² with h dividing Q, the compatible interval is complete by reduction to Theorem 4(1). |
| Theorem 5(2) | QMOA-013, 014 | Orthogonal-projection construction, endpoint U=sQ²/t when t divides Q; the projection claim applies to the conditions of (2)(b). Preserve the parity-specific hypotheses of the original register and the construction in the fixed supplement. |
| Theorem 6 and Corollary 1 | QMOA-011, 012 | GCD criterion with factor extraction; exact condition st≤Q for tuple (Q,Q,Q,Qs,Qt), 1≤s≤t. |
| Theorem 7(i)–(iii) | QMOA-024 | Six-party strength-two inequalities, including the square-factor and odd-q branches. |
| Theorem 7(iv) | QMOA-024 (additional explicit ranges) | Exact classifications: (m,12,16,16,16,16) for 2≤m≤3072 and (m,15,25,25,25,25) for 2≤m≤9375. |
| Theorem 8 | QMOA-025 | Exact range 2≤m≤d²q² for q≥3, q not congruent to 2 modulo 4 and 2≤d<q; the additional sufficient range md²≤q² holds for q≥3, d,m≥2. |
| Theorem 9 | QMOA-034, 040, 041 | The exact v₃(q)≠1 branch and sufficient v₃(q)=1 branch, with ten deficits not covered. At q=6, 271 of the 281 necessary-range values are proved; the other ten are not declared nonexistent. |

### Evidence for the two finite-field ranges under QMOA-024

R49 Theorem 7(iv) constructs a family of 3s·q² two-uniform vectors for s=4,5, q=s², in a quadratic finite-field extension. Its explicit trace-paired basis, two phase matrices H and H-tilde, and cross partial-trace argument are in the cited [full proof](https://gexi-hub.github.io/preprints/xg-2026-004/paper-v2.pdf). The upper bound m≤3s·q² is a Schmidt-rank bound, and the constructed vectors realize each m in the stated interval. These two published parameter families are now explicitly mapped to QMOA-024; they are not separate discoveries for each parameter value, and their novelty is not newly certified here.

### Scope clarifications

The expanded K(g)→g² and K(Q)→Q² bounds in R49 are supported by its Lemma 2.5 (four-party two-uniform vector families), whose detailed 2p-dimensional constructions and cross-partial-trace calculations are in Section G.1 of the fixed supplement. Under the older register, K was a restricted construction bound; the current manuscript's proof is the appropriate evidence for the expanded **existence** ranges. This crosswalk does not silently strengthen an older separately recorded equimodular or rowwise property.

The parity-specific choice of (b,L) in the original QMOA-013 and QMOA-014, used in the projection construction, is retained rather than expanding it based only on the compact notation of R49 Theorem 5(2)(a). A separate review of the overlapping alternatives in that notation is recommended. No new assertion is made on that branch.

## 3. General heterogeneous uniform-state manuscript V65: concordance

| V65 result | Related living IDs | Scope |
|---|---|---|
| Theorem 1 | QMOA-026 | Coprime-polynomial encoding on each prime-power layer; a common maximizing subset gives the exact first-dimension bound. |
| Theorem 2 | QMOA-027 | Exact range 2≤m≤q² for (m,q^[2k]), under the stated prime-power conditions. |
| Theorem 3 | QMOA-028 | Hamming-label and disjoint-translate construction; in the single-layer case with positive excess ν, the β separation hypothesis may be restricted to pairs with equal α. The other hypotheses and sufficient range gM≤m≤gB are retained. |
| Corollary 1 | QMOA-029 | Single active-set long-array sufficient criterion, included with Theorem 3. |
| Theorem 4 and Corollary 2 | QMOA-046 | Full CRT mixed-auxiliary criterion and partial-column B branch; the latter is already recorded in the 29 December update. The (m,6,9,27^[n]) corollary is included. |
| Theorem 5 and Corollary 3 | QMOA-031–033 | Two complete-capacity branches with their explicit assumptions, plus prime-power corollary. |
| Theorem 6 | QMOA-022, 023 | Equal repeated dimensions, including the odd binary n bounds and n=5 complete classification. |
| Theorem 7 | QMOA-030 | Two-uniform construction with arbitrary auxiliary dimensions and q≥max aᵢ². |
| Theorem 8 and Corollary 4 | QMOA-042, 043 | Conditional recursive constructions preserving uniformity; the second includes the binary case. |

All 22 numbered main statements across these two manuscripts (R49 nine theorems and one corollary; V65 eight theorems and four corollaries) have related existing IDs. This alignment records changed proof scope and explicit previously unlisted ranges under the associated IDs. It is not a count of independent new mathematical results. The original 39-record frozen release remains unchanged. Known constructions, internal corollaries and overlapping literature results retain their original classification. In particular, no claim of global priority is made by this index update.

## 4. Historical proof links for refreshed living summaries

- [QMOA-003 historical proof](proofs/QMOA-003.md)
- [QMOA-004 historical proof](proofs/QMOA-004.md)
- [QMOA-005 historical proof](proofs/QMOA-005.md)
- [QMOA-006 historical proof](proofs/QMOA-006.md)
- [QMOA-007 historical proof](proofs/QMOA-007.md)
- [QMOA-008 historical proof](proofs/QMOA-008.md)
- [QMOA-010 historical proof](proofs/QMOA-010.md)
- [QMOA-024 historical proof](proofs/QMOA-024.md)
- [QMOA-025 historical proof](proofs/QMOA-025.md)
- [QMOA-028 historical proof](proofs/QMOA-028.md)
- [QMOA-035 historical proof](proofs/QMOA-035.md)
- [QMOA-021 historical proof](proofs/QMOA-021.md)

## 5. Living register and overlap screen

Twelve existing summaries were updated. Explicit predicates in the finite point overlap screen were synchronized to the revised ordinary-existence scope; the witness-dependent QMOA-028 remains a manual review item. Historical proofs are retained through the links above. The deterministic regression tests, including the new range checks, pass. The resulting point screen addresses only indexed literature points and cannot establish global novelty.
