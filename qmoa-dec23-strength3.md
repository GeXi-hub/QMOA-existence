# Seven-party strength-three QMOA: live research increment
**gexi · 23 December 2026 · Ordinary double-sum existence only**

This dated research note supersedes the scope of the old QMOA-034 subset in the living atlas. It does not overwrite the [frozen V1.1.0 proof](https://github.com/GeXi-hub/QMOA-existence/blob/v1.1.0/proofs/QMOA-034.md) or its DOI. No new release or DOI is assigned here.

## Exact statements

### QMOA-034 — Exact seven-party strength-three classification

**Dimensions:** `(m,4q,4q,4q,8q,8q,8q)`. For every integer q ≥ 4 with v₃(q) ≠ 1 and every positive row count R, existence holds iff 8 ≤ m ≤ 8q². At q = 4 all 121 admissible values m = 8,…,128 are covered, superseding the earlier 93-value subset. For every positive integer R.

### QMOA-040 — Seven-party strength-three ternary-factor extension

**Dimensions:** `(m,4q,4q,4q,8q,8q,8q)`. For q = 3t, t ≥ 4 and 3 ∤ t, existence holds for 8 ≤ m ≤ 8q²−204 or 72 ≤ m ≤ 8q² with 9 | m; the explicit finite sumset adds further upper-end values. At most 111 admissible values per q remain undecided by these constructions. For every positive integer R.

### QMOA-041 — Seven-party strength-three constructions at q = 6

**Dimensions:** `(m,24,24,24,48,48,48)`. Existence for m = 8(a+3b+9c), a,b,c nonnegative integers with 1 ≤ a+b+c ≤ 4 (26 distinct values). Sufficient conditions only. For every positive integer R.

Here v₃(q) denotes the exponent of 3 in q. At q=4 the previous 93 first-dimension values are fully included; the additional values are **9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55**. This is an increment relative to our former register, not a claim that every one is globally new. At q=6 the 26 values are 8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128, 144, 152, 160, 168, 176, 192, 216, 224, 240, 288. The unresolved admissible values in the ternary branches are not nonexistence statements.

## Proof and reproducibility

- [Complete mathematical proof note, original Chinese](qmoa-dec23-proof.txt): definitions, full phase construction, stabilizer corrections, ternary constructions, and classical IrMOA comparison. This is a standalone result note, not the submission manuscript.
- [Finite certificate verifier (Python)](qmoa-dec23-verify.py): run `python qmoa-dec23-verify.py` with Python 3, no external dependencies.
- [Exact replay log](qmoa-dec23-verification.txt).
- [Living English register](results-live.json); [frozen version DOI](https://doi.org/10.5281/zenodo.25553970) covers only V1.1.0.

The normalized coherent row sum is a 3-uniform pure state, and unit phases give the converse for arbitrary positive R. The Schmidt-rank inequalities impose 8 ≤ m ≤ 8q². For v₃(q) ≠ 1 the graph-labelled six-party states satisfy the required two-party cross-trace conditions; phase grouping realizes the interior even and odd ranks. The final four odd ranks are supplied using explicit seven-logical-bit stabilizer subspaces and corrective projections across distinct label groups. The auxiliary-only Pauli error checks and the full three-party compressed error supports are checked in GF(4) and GF(8). The construction uses a Cauchy-matrix argument for larger field factors and tensor products. These finite checks support the analytic argument rather than replace it. For q=3t the ternary c=1,3,9 building blocks and an exact fourfold finite sumset give the stated continuous range and additional tail values. For q=6 the three ternary sizes give the 26 explicit values.

## Coverage and attribution

The earlier 93-value subset already overlaps general methods. The comparison to Feng, Jin, Xing and Yuan, [Constructions of k-uniform states in heterogeneous systems (2023), Theorem 19](https://arxiv.org/html/2305.12769) is a *method-derived* comparison; q=4 instances m=8,16,32,64,128 are obtainable by the compared method. The corresponding q=6 comparison witnesses are in the verifier. These are not assertions that the papers explicitly enumerate these tuples. The necessary IrMOA inequality 4m ≤ Q gcd(m,2Q), Q=4q, excludes all 28 additions at Q=16 from that classical irredundant-array ansatz. It is neither a nonexistence theorem for QMOA nor a global novelty certificate. Other constructions and literature may overlap. See the complete proof and cited primary source. The convention follows [Pang et al.](https://doi.org/10.1587/transfun.2020EAL2007).

Original code: MIT. Original proof and data: CC BY 4.0. Third-party rights retained.

ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. ChatGPT is not an author.
