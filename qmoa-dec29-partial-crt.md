# QMOA-046 — recovered second sufficient branch (29 December 2026)

**Xi Ge and Zihong Tian · Dated research record.** This is the previously established second assertion of the mixed-auxiliary CRT theorem (V40, Theorem 4.4), indexed as an extension of QMOA-046 rather than an independent new theorem. The earlier [full-capacity branch and proof](https://github.com/GeXi-hub/QMOA-existence/blob/fcd1e85583dce93c48d701e6b3969e9b767d0d9f/qmoa-dec25-high-strength.md#qmoa-046--coprime-polynomial-encoding-with-mixed-auxiliary-dimensions-reported-theorem-8) remain in force. Here q^[n] denotes n copies of q.

## Statement
Let \(q=p^e\) be a prime power, \(k\ge2\), \(n\ge2k\), and \(a=p^r c\ge2\), where \(r\ge0\), \(p\nmid c\). Let \(1\le B\le c\) be an integer with \(p^r cB\le q\), and put \(s=\lceil\log_p(cB)\rceil\). Suppose that pairwise coprime monic polynomials \(P_1,\ldots,P_n,Q_1\in\mathbb F_p[X]\) exist of degrees \(e,\ldots,e,r+s\), respectively, and that \(Q_1\) has a monic divisor \(A\) of degree \(r\). Then for every integer
\[
2\le m\le p^r B q^{n-2k+2}
\]
there is a \(k\)-uniform pure state on \((m,a,q^{[n]})\); equivalently, ordinary double-sum QMOA exists for any positive row count \(R\). The conclusion is sufficient, not a full classification.

## Proof
Write \(D=ne+r\) and \(h=D-(k-1)e\). For \(f\in\mathbb F_p[X]\) of degree less than \(ke\) and \(y\) of degree less than \(h\) whose coefficients below degree \(ke\) vanish, set \(F=f+y\). Write \(F\bmod Q_1=(F\bmod A)+At(F)\), where \(t(F)\) has degree less than \(s\). Identify the \(p^s\) values of \(t(F)\) with consecutive integers. For \(0\le b<B\) define
\[
u_{t,b}=c^{-1/2}\sum_{x=0}^{c-1}
\exp\!\left(2\pi i\left[\frac{(xB+b)t}{p^s}+\frac{bx}{c}\right]\right)|x\rangle .
\]
For fixed \(t\) these are orthonormal, since the \(t\)-phase is a product of row and column phases multiplying Fourier columns. For the averaged cross outer product, each exponent \(xB+b\) is distinct over the indicated pairs and satisfies \(0\le xB+b<cB\le p^s\). Consequently
\[
\frac1{p^s}\sum_t |u_{t,b}\rangle\langle u_{t,b'}|=\delta_{bb'}I_c/c.
\]
When \(s=0\) one has \(c=B=1\), with the same identity.

For \(z\in\mathbb F_p^e\), let \(f_\mathrm{top}\) be the coefficient vector at degrees \((k-1)e,\ldots,ke-1\). Define the normalized family
\[
g_{y,z,b}=p^{-ke/2}\sum_{\deg f<ke}\omega_p^{\langle z,f_\mathrm{top}\rangle}
|F\bmod A\rangle u_{t(F),b}\bigotimes_{j=1}^n|F\bmod P_j\rangle.
\]
Distinct \(f\) give distinct tuples of core residues because the core modulus degree is \(ne\ge ke\). The family vectors are normalized. Retain any \(k\) physical parties; at least \(k\) core residues are erased, forcing \(f=f'\) for a fixed label \(y\). The retained full moduli have total degree at most \(ke\), since \(r+s\le e\) follows from \(p^r cB\le p^e\). Their residues are independently uniform by the Chinese remainder theorem. Averaging the \(u\)-projectors yields the normalized identity on the auxiliary subsystem when it is retained. Therefore every vector is \(k\)-uniform.

For different labels and any \(k-1\) retained parties, equal omitted core residues, and the omitted \(A\)-residue when the auxiliary subsystem is omitted, imply the difference \(F-F'\) is divisible by a monic product of degree at least \(D-(k-1)e=h\). Hence \(F=F'\), implying \(f=f',y=y'\). If the auxiliary is omitted, orthogonality of its \(u\)-vectors requires \(b=b'\). The total retained full modulus degree is at most \((k-1)e\), so fixing \(f_\mathrm{top}\) does not change the uniform distribution of the retained residues realized by lower coefficients. The sum of top-coefficient characters vanishes unless \(z=z'\). If the auxiliary is retained, the displayed averaging identity requires \(b=b'\) and yields \(I_c/c\). All cross-partial traces on \(k-1\) parties therefore equal the normalized identity for identical labels and zero otherwise.

The number of labels is \(p^{h-ke}p^eB=p^r Bq^{n-2k+2}\). Take any \(m\) distinct labels and coherently attach an \(m\)-dimensional subsystem to their vectors with weights \(1/\sqrt m\). For any retained set containing this subsystem, the cross-partial-trace identity gives the maximally mixed state; for one not containing it, averaging individually \(k\)-uniform states gives the same conclusion. This proves the stated result. Ordinary double-sum QMOA equivalence is the one used in the research archive.

## Exact example and verification

Take p=3, e=3, q=27, r=1, c=4, B=2, n=6, k=3. Then a=12, s=2, and p^r cB=24≤27. Take Q_1=X³ and A=X, with six distinct monic irreducible cubics over F_3 as the core moduli; the explicit ascending coefficients are recorded by the verifier. The theorem proves existence of ordinary strength-three QMOA on (m,12,27^[6]) for every 2≤m≤4374 and every positive integer R.

[Exact Python verifier](verify_partial_crt_dec29.py) · [Replay log](qmoa-dec29-partial-crt-verification.txt). The finite example tests 56 retained CRT surjectivity ranks, 56 erased CRT injectivity ranks, and 28 nonzero character differences by exact cyclotomic arithmetic. The analytic proof establishes the general assertion; these tests do not enumerate an entire state.

## Scope and prior research

The previously recorded full-capacity criterion QMOA-046 requires p^r c²≤q; this example has 48>27. QMOA-060 records a different partial-column bound B q^(n−2k+2); at a=12,q=27 the largest B there is 2, giving 1458. The sufficient branch here reaches 4374, without asserting optimality or excluding other constructions. The stronger QMOA-057 already covers the earlier q=25, a=15 or 20 examples, so those are not new results. Related sources include [Feng et al.](https://arxiv.org/abs/2305.12769) and [Bajalan et al.](https://arxiv.org/abs/2603.18568). The bounded registry comparison did not find this branch explicitly in the earlier records; indirect literature coverage and global priority remain open. This is a recovered statement, not a new discovery on the release date.

Original proof/data CC BY 4.0; original code MIT. The frozen V1.1.0 archive and DOI are unchanged.
