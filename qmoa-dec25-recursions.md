# General uniform-state recursions and QMOA existence
**gexi · 25 December 2026 · Living research increment**

These are recovered results of the earlier research, not four independent new discoveries. All QMOA implications use the [ordinary double-sum equivalence](definition.md) for each positive integer R. No rowwise uniformity or orthogonality is implied. Repetitions are written as (q^{[r]}) in tuples, in contrast to the numerical power (q^r).

## QMOA-042 — Strength-preserving recursion (Theorem 8)

Let $k\ge2$, $q\ge2$, $r\ge k-1$, $a\ge2$, $b\ge1$ be integers, with $q\ge3$ or $r$ even. If a $k$-uniform state exists on dimensions $(a,bq^r,d_3,\ldots,d_N)$, then one exists on $(aq,bq,\underbrace{q,\ldots,q}_{r},d_3,\ldots,d_N)$.

**Proof.** First construct a unitary $U_r$ on $r+1$ systems of dimension $q$, one designated input $S$ and $r$ auxiliary inputs, with the property that for every $q\times q$ matrix $E$ and proper subset $J$ of the output systems,
$$
\operatorname{Tr}_{J^c}U_r(I_{q^r}/q^r\otimes E)U_r^\dagger
=\operatorname{Tr}(E)I_J/q^{|J|}.
$$
For $r=1$, $q\ge3$, an AME(4,q) state, viewed as a normalized Choi state of a two-input, two-output unitary, gives this identity: its reduction on the reference of $S$ and either one output is maximally mixed. AME(4,q) follows from the known pair of orthogonal Latin squares for $q\ne2,6$ and the quantum solution for $q=6$ by [Rather et al. (2022)](https://doi.org/10.1103/PhysRevLett.128.080507). For $r=2$, use the permutation
$$
U_2|u,v,z\rangle=|z+u,z+u+v,z+v\rangle
$$
over $\mathbb Z_q$, with $z$ the designated input. For output $(y_1,y_2,y_3)$ the inverse is $(u,v,z)=(y_2-y_3,y_2-y_1,y_1-y_2+y_3)$. If $X|j\rangle=|j+1\rangle$, $Z|j\rangle=e^{2\pi i j/q}|j\rangle$, then $X^sZ^t$ on $z$ conjugates to $X^sZ^t\otimes X^sZ^{-t}\otimes X^sZ^t$. Each factor has zero trace for $(s,t)\ne(0,0)$; the identity case gives the stated normalization. Weyl matrices span the matrix algebra for any integer $q$. To pass from $r$ to $r+2$, replace one output of $U_r$ using $U_2$ with two further maximally mixed inputs. Tracing any unreplaced output kills the image of a traceless input by the preceding identity; tracing an output of the replacement kills every traceless component on the replaced system. The identity component there is zero because tracing the replaced system of the original image gives zero. The identity input stays maximally mixed. This proves the induction for both parities allowed by the hypotheses.

Write the original pure state as a state on $A,B_0B_1,D_3,\ldots,D_N$, where $\dim B_0=b$ and $\dim B_1=q^r$. Tensor with a normalized Bell pair on $R_0,S$. Apply $U_r$ to $B_1,S$, giving outputs $Y_1,\ldots,Y_{r+1}$; group $A,R_0$ and $B_0,Y_1$ into individual parties. Consider any at most $k$ new parties. If none of the output parties is retained, the original reduction and the Bell-pair marginal give the identity. If output parties are retained but $AR_0$ is not, the original reduction on $B$ and the retained old parties is maximally mixed (at most $k$ original parties); the ancilla $S$ is maximally mixed and the unitary preserves the identity. If $AR_0$ and output parties are both retained, at most $k-1\le r$ outputs are retained. The original reduction on $A,B$ and the retained old parties is again maximally mixed (at most $k$ original parties). In the Bell expansion on $R_0,S$, apply the identity above termwise to $|i\rangle\langle j|$ on $S$: off-diagonal terms vanish, diagonal terms all give the same maximally mixed output, hence the retained system including $R_0$ is maximally mixed. Tracing unused $B_0$ or old factors does not change this conclusion. All reductions are therefore maximally mixed, proving the result.

## QMOA-043 — Two-uniform recursion for every integer q (Theorem 9)

If $a,q,d_i\ge2$ and a two-uniform state exists on $(a,q,d_3,\ldots,d_N)$, then one exists on $(aq^2,q,q,q,d_3,\ldots,d_N)$.

**Proof.** For $q\ge3$ this is two applications of QMOA-042 with $k=2,r=1,b=1$. A direct construction works for every $q$, including $q=2$. Tensor the original state with two normalized Bell pairs on $R,R'$ and $S,S'$. Apply the permutation
$$
U|x,u,v\rangle=|x+u,x+u+v,x+v\rangle
$$
over $\mathbb Z_q$ to the old $q$-dimensional system $B$ and $R,S$, using $x$ on $B$. Group $A,R',S'$ into one party; call the three outputs $Y_1,Y_2,Y_3$. For a nonidentity output Weyl matrix $X^sZ^t$ on $Y_i$, conjugation back by $U$ has on $B$ the factor $X^{\epsilon_i s}Z^t$ with $\epsilon=(1,-1,1)$. Its trace vanishes. Consequently, for every matrix $E$ on $R,S$,
$$
\operatorname{Tr}_{Y_i^c}U(I_q/q\otimes E)U^\dagger
=\operatorname{Tr}(E)I_{Y_i}/q.
$$
This follows by testing against the Weyl basis on $Y_i$, including the identity. If a retained pair does not contain the grouped party, use the original maximally mixed reduction on $B$ and any retained old party (and independent maximally mixed $R,S$); any pair of outputs is also maximally mixed. If a retained pair contains the grouped party and an untouched old party, the original two-party reduction and the Bell marginals give the identity. If it includes one $Y_i$, use the displayed channel identity on every matrix element of the two Bell pairs, together with the original maximally mixed $AB$ reduction. These exhaust all pairs, so the constructed pure state is two-uniform.

## QMOA-044 — Three-uniform families (Corollary 3)

For every integer $q\ge2$, three-uniform states exist on
- $(q^{[N-5]},(q^2)^{[5]})$ for odd $N\ge7$;
- $(q^{[N-5]},(q^2)^{[4]},q^3)$ for even $N\ge8$.

**Proof.** A known AME(6,$q^2$) parent exists for every $q\ge2$: factor $q^2$ into maximal prime powers; each is either 4 or at least 9. The factor 4 is obtained by taking two copies of the known six-qubit AME state and grouping corresponding parties. For each factor at least 9, the length-six dimension-three extended Reed–Solomon MDS code gives the normalized uniform superposition over its codewords; either three coordinates determine the codeword. Tensor the factors partywise. Splitting one parent party into two $q$-dimensional parties preserves three-uniformity, since every set of at most three split parties comes from at most three parent parties. This produces the $N=7$ base. Apply QMOA-042 with $k=3,r=2,a=q,b=1$ to a $q$ party and a $q^2$ party; their replacement is one $q^2$ party and three $q$ parties, adding two $q$ parties. For $N=8$, apply QMOA-042 directly to two $q^2$ parties of AME(6,$q^2$) with $a=q^2,b=1,r=2,k=3$. This produces three $q$ parties, four $q^2$ parties and one $q^3$ party. The same two-party increment yields all even $N\ge8$.

## QMOA-045 — Higher-strength family (Corollary 4)

Let $q$ be a prime power, $k\ge3$, $r\ge k-1$, $q^r\ge2k-1$ and $q\ge3$ or $r$ even. A $k$-uniform state exists on dimensions
$$
(q^2,q^{r-1},q^{[r+1]},(q^r)^{[2k-2]}).
$$
**Proof.** Set $Q=q^r$. The extended Reed–Solomon $[2k,k,k+1]_Q$ code exists for $2k\le Q+1$; the uniform superposition is AME(2k,$Q$) by bijectivity of every $k$-coordinate projection, including its complement. Split one party into $(q,q^{r-1})$, preserving $k$-uniformity by the same parent-party argument. Apply QMOA-042 with $a=q,b=1$ to this $q$ party and one unsplit $Q$ party. It gives exactly the listed dimensions.

## Attribution and scope

QMOA-042 and QMOA-043 are sufficient conditional transformations; the input state must exist. QMOA-043 for $q\ge3$ is internally implied by QMOA-042. The two corollaries are applications to known parents, not separate originality claims. Previous research comparison noted related heterogeneous-state constructions in [Shi et al. (2022)](https://doi.org/10.1109/TIT.2022.3147810), [Antipin (2023)](https://arxiv.org/abs/2301.03120) and [Feng et al. (2023)](https://arxiv.org/abs/2305.12769); see the [literature survey](https://gexi-hub.github.io/QMOA-existence-survey/). Some parameter instances are already covered by known methods. No exhaustive literature priority or peer review is asserted. The proof uses ordinary existence only. The independent finite check below tests the permutation/Weyl identities, not all possible input states.

[Verification script](qmoa-dec25-verify.py) · [Replay log](qmoa-dec25-verification.txt) · [Frozen V1.1.0 DOI](https://doi.org/10.5281/zenodo.25553970) (does not include this increment). Original proof and data CC BY 4.0; code MIT. ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. ChatGPT is not an author.
