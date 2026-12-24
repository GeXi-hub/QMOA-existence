# 25 December 2026 — deduplication and review register

The seven proposed five/six/seven-party statements and four recovered general statements were matched against the live research and survey registers. The frozen v1.1.0 archive is unchanged. The following rows are dispositions, not eleven separate new theorems.

| Proposed result | Existing record / disposition |
|---|---|
| 1: five parties, two auxiliary factors, reduced threshold | QMOA-032, specialized to k=2, s1=s and s2=t; QMOA-010 also overlaps. No new ID. |
| 2: (m,2,2,2,2,2), strength 2, 2 ≤ m ≤ 6 | QMOA-023 at n=5. No new ID. |
| 3: (m,q,q,q,q,q), strength 2, q≥3, 2 ≤ m ≤ q³ | QMOA-022 at n=5; its exact statement includes q ≡ 2 (mod 4). No new ID. |
| 4: (m,4q,4q,4q,8q,8q,8q), strength 3, q≥4 and v₃(q)≠1 | QMOA-034 live 23 December statement already covers the complete range 8 ≤ m ≤ 8q². No new ID. |
| 5–6: proposed improved ternary-factor ranges | QMOA-040 contains earlier, weaker sufficient conditions. Proposed refinements remain pending complete proof and coverage review; no update to proved ranges. |
| 7: proposed q=6 even first dimensions | QMOA-041 already contains 26 sufficient first dimensions; proposed extension pending complete proof and coverage review. No change to proved range. |
| General Theorems 8, 9 and Corollaries 3, 4 | New live register IDs QMOA-042–045; recovered earlier results, with conditional hypotheses and internal derivations explicitly retained. See [proof note](qmoa-dec25-recursions.md). |

## Readable specializations of existing results

In QMOA-032 take k=2, s₁=s, s₂=t, M=st, s dividing t. Its trace-phase constant C(2,M) is the product over primes dividing M of p^(ceil(log_p 4)−1), hence gcd(M,6). Also (M/s)²=t² and the least-prime exclusion defines C* as in QMOA-032. Thus with t² dividing Q, every maximal prime-power factor of Q ≥4, p^v_p(Q)≥4p for each p dividing M, and Q≥max{sM,t²C*,t√((2M−1)gcd(M,6))}, the same exact interval st≤m≤sQ²/t holds for (m,Q,Q,sQ,tQ). This is not a new theorem relative to the online register.

For QMOA-034, the seven requested q values 4,5,7,8,9,10,11 give respectively 121,193,385,505,641,793,961 admissible m values. They are already within its general statement, not 3,599 newly solved parameters.

## Pending proof review (not part of the existence register)

The proposed refinements for the v₃(q)=1 branch, including the special q=6 even-rank extension, require a complete analytic proof controlling all physical cuts and the final literature comparison. Review targets (unverified proposed ranges, NOT existence claims):

- Result 5: q=3t, t≥4, 3∤t, 8≤m≤8q² and 8q²−m not in {1,2,4,5,7}.
- Result 6: q=6u, u≥4, 3∤u, u not congruent to 2 modulo 4; 8≤m≤8q²−3 or m=8q².
- Result 7: q=6, even 8≤m≤288 excluding {278,280,284,286}; arithmetic gives 137 proposed values, of which 111 are not in the earlier 26-value set.

The existing QMOA-040/041 proof and entries remain the authoritative published scope. Pending parameters are neither marked existent nor non-existent by the new review note. No complete research manuscript or new DOI is published.

[Finite arithmetic and permutation check](qmoa-dec25-verification.txt) · [General recursions and proofs](qmoa-dec25-recursions.md).
