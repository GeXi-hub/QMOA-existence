# High-strength QMOA constructions — 25 December 2026, second live increment
**gexi · Ordinary double-sum existence.** This is a standalone proof record for the recovered statements, not a submission manuscript or independent worldwide novelty claim. Here $q^{[n]}$ means $n$ copies of dimension $q$. All conclusions hold for every positive row count $R$ by the [double-sum equivalence](definition.md).

## QMOA-046 — Coprime polynomial encoding with mixed auxiliary dimensions (reported Theorem 8)

Let $q=p^e$, $k\ge2$, $n\ge2k$, $\ell\ge1$, and $a_i=p^{r_i}c_i\ge2$, $r_i\ge0$, $p\nmid c_i$. Put $s_i=\lceil\log_p(c_i^2)\rceil$. Suppose $r_i+s_i\le e$ and pairwise coprime monic $P_1,\ldots,P_n,Q_1,\ldots,Q_\ell$ over $\mathbb F_p$ exist, of degrees $e$ and $r_i+s_i$ respectively, with $D_i\mid Q_i$ monic of degree $r_i$. Then on $(m,a_1,\ldots,a_\ell,q^{[n]})$ there is a $k$-uniform state iff
$$2\le m\le q^{n-2k+2}\prod_i a_i.$$
The arithmetic hypothesis is equivalently $p^{r_i}c_i^2\le q$. Necessity follows by retaining $m$ and $k-1$ core parties.

**Proof.** Set $\rho=\sum r_i$, $B=(n-k+1)e+\rho$, $H=ke+\rho$, $T=(k-1)e$, and $\mathcal P_j=\{f:\deg f<j\}$. Uniquely write $f=f_0+X^Tf_1+X^Hf_2$ in $\mathcal P_B$, with lengths $T,e+\rho,B-H$. Set $w_j=f\bmod P_j$, $u_i=f\bmod D_i$, and define $v_i$ by $f\bmod Q_i=u_i+D_iv_i$. Fix a bijection $\lambda_i:\mathcal P_{s_i}\to\{0,\ldots,p^{s_i}-1\}$. Choose any $m$ distinct labels $(f_2,y,\boldsymbol j)$ from $\mathcal P_{B-H}\times\mathbb F_p^{e+\rho}\times\prod_i\mathbb Z_{c_i}$; their capacity is the asserted upper bound. For each label, sum over the indicated polynomial spaces for $f_0,f_1$ and all $h_i\in\mathbb Z_{c_i}$, sum the computational basis ket
$$|(f_2,y,\boldsymbol j),(u_i,h_i)_{i=1}^\ell,(w_j)_{j=1}^n\rangle$$
with coefficient
$$p^{-H/2}(m\prod_i c_i)^{-1/2}\,\omega_p^{\langle y,f_1\rangle}\prod_i\omega_{c_i}^{h_i j_i}\omega_{p^{s_i}}^{(c_i h_i+j_i)\lambda_i(v_i)}.$$
Here $\omega_b=e^{2\pi i/b}$; factors with $c_i=1$ are 1.

For a retained set with core indices $I$ and auxiliary indices $J$, if the first party is traced then $f_2=f_2'$, $y=y'$, $\boldsymbol j=\boldsymbol j'$. Equal traced coordinates imply $\prod_{j\notin I}P_j\prod_{i\notin J}D_i\mid f-f'$. Its degree is $(n-|I|)e+\rho-\sum_{i\in J}r_i\ge H$ because $|I|+|J|=k$, $r_i\le e$, $n\ge2k$. Thus $f=f'$. Conditional on retained residues and also the $D_i$ residues of the erased auxiliaries, the retained $v_i$ are independently uniform by the CRT: the total modulus degree is $|I|e+\rho+\sum_{i\in J}s_i\le H$. Summing their characters kills all off-diagonal $h_i\ne h_i'$, since $0<|c_i(h_i-h_i')|<p^{s_i}$. The diagonal retained residues and $h_i$ are uniform.

If the first party is retained, $|I|+|J|=k-1$ and the same traced modulus has degree at least $B$, again forcing $f=f'$. For erased auxiliary $i$, summing $h_i$ kills $j_i\ne j_i'$. For the remaining labels, fixing retained $w_j,u_i$ leaves $f_1$ and retained $v_i$ independently uniform: the retained full modulus has degree $|I|e+\sum_{i\in J}(r_i+s_i)\le T$, so the lower polynomial $f_0$ realizes all the required residues with constant multiplicity for every $f_1,f_2$. Character sums then kill $y\ne y'$ and each distinct $(h_i,j_i)$, since $c_i h_i+j_i$ is injective and lies in $[0,p^{s_i})$. The only surviving terms are diagonal, of equal weight on every retained basis label. This proves uniformity on all $k$-party reductions.

**Reported Corollary 1.** For $(m,6,9,27^{[n]})$, take $p=3,e=3$, $Q_1=X^3,D_1=X$, $Q_2=D_2=X^2+1$. Eight monic irreducible cubics and $(X-1)^3,(X-2)^3$ supply ten pairwise coprime core moduli. Thus $4\le n\le10$, $2\le k\le\lfloor n/2\rfloor$ give $m\le54\,27^{n-2k+2}$, including 39,366 and 1,062,882 at $(n,k)=(6,3),(7,3)$. This is a specialization, not another independent theorem. The finite script enumerates and checks the moduli directly.

## Shared finite-plane lemma for QMOA-047–056

Throughout these records $k\ge2$, $2k\le n\le q-1$, $L=n-2k+2$. Set $K=\mathbb F_q$. Let $A=\{(u_i,\alpha_i)\}$ and $B=\{(v_j,\beta_j)\}$ have sizes $a,b$ and assume all ordered sums are distinct. Choose distinct nonzero $x_1,\ldots,x_n\in K$ and unit phases $\eta_{ij}$. Write $C_T=\sum_{x\in T}x^{-1}$ and $S=\sum_\nu x_\nu^{-1}$. It suffices that for every $|T|=k-1$,
$$\sum_i\eta_{ij}\overline{\eta_{ij'}}\chi(-C_T[u_i(\beta_j-\beta_{j'})-\alpha_i(v_j-v_{j'})])=0\qquad(j\ne j'),\tag{A}$$
for a nontrivial additive character $\chi$ of $K$. A stronger condition is cancellation in every fiber of the indicated determinant, independently of $T$. Then $2\le m\le bq^L$ suffices for $(m,a,q^{[n]})$. If $b=a$, this is necessary by the Schmidt bound with the first and $k-1$ core parties.

**Proof.** Let $t$ range over polynomials of degree $<k$ and $g$ over polynomials supported on powers $X^k,\ldots,X^{n-k}$. Choose $m$ different labels $M=(j,g,y)$, $y\in K$. For each label, each $i$ and all $t$, use the ket with labels $M,i$ and core evaluations of $H=t+g+(u_i+v_j)/X$, weighted by $(amq^k)^{-1/2}\eta_{ij}\chi((\alpha_i+\beta_j)t_0+yt_{k-1}+S\alpha_iv_j)$. Distinct terms are orthogonal since $n\ge k$ and the first two labels fix $g,j,i$.

If both added parties are erased, equal traced evaluations force equal $t$, and interpolation gives uniform retained values. If only $i$ is retained, $M=M'$ and the difference multiplied by $X$ has degree at most $k$ with at least $k+1$ distinct roots, so $t=t'$ and $u_i=u_{i'}$. On fixing $k-1$ retained evaluations, $t_0$ is free (all evaluation points nonzero), killing unequal $\alpha_i$. If both are retained, the difference multiplied by $X$ has degree at most $n-k+1$ with at least $n-k+2$ roots, so $t=t'$, $g=g'$, $u_i+v_j=u_{i'}+v_{j'}$. With $k-2$ retained evaluations, $t_0,t_{k-1}$ are independently free by interpolation; orthogonality imposes equal second-coordinate sums and $y=y'$, hence equality of all labels by injectivity of ordered sums.

If only $M$ is retained, $i=i'$ and
$$X(H-H')=(v_j-v_{j'})\prod_{x\notin T}(1-X/x).$$
Hence all coefficient differences are independent of $i$, and $t_0-t'_0=-(v_j-v_{j'})(S-C_T)$. For each fixed retained value tuple and $t_{k-1}$, interpolation gives $t_0=B_0-C_Tu_i$ with $B_0$ independent of $i$. The remaining phase depending on $i$ is exactly (A). For fixed labels and two retained evaluation tuples, their difference is forced by the displayed polynomial, so either no term contributes or this cancellation applies to all $i$. When $j=j'$ the same polynomial is zero and remaining $y\ne y'$ is killed by summation of $t_{k-1}$. In all cases diagonal coefficients are uniform by interpolation and equal weights. This proves the lemma.

## QMOA-047 — Binary four-column construction (reported Theorem 9)

For $q=2^e$, $e\ge4$, $10\le a\le q$, existence is guaranteed for $2\le m\le4q^L$ (not an exact classification).

**Proof.** Choose $1,\lambda,\theta$ linearly independent over $\mathbb F_2$, let $H=\langle1,\lambda\rangle$, and enumerate $P_{4r+s}=(h_r,h_s)$ with $h=(0,1,\lambda,1+\lambda)$. Use $B=\theta\{(0,0),(0,1),(1,0),(1,1)\}$, with rows $A_{10}=P_6,\ldots,P_{15}$; $A_{11}=P_1,\ldots,P_8,P_{11},P_{13},P_{15}$; and $A_{13}=P_1,\ldots,P_{13}$. The explicit sixth-root exponent matrices are in [the exact verifier](qmoa-dec25b-verify.py). It groups each column difference by determinant in $H$, checking zero sum modulo $\Phi_6(X)=X^2-X+1$. For four-point cosets of $\mathbb F_2^2$, use phase $(-1)^{xr+ys+xs}$ for row $(x,y)$ and column $(\theta r,\theta s)$; each determinant fiber pairs rows differing by the nonzero column-direction $(r-r',s-s')$, with opposite signs because $r^2+s^2+rs=1$ for every nonzero binary pair. Thus these four-row blocks also cancel exactly. Take an $\mathbb F_2$ hyperplane $W$ containing $H$ but not $\theta$. Translate blocks in disjoint cosets of $\mathbb F_2^2$ inside $W^2$, adding four rows at a time; disjoint row translates preserve cancellations and $W\cap\theta\mathbb F_2=\{0\}$ guarantees injectivity. There are $q^2/16$ such cosets, at most four used by $H^2$; sufficient for every $10\le a\le q$ by the residue representatives $0,13,10,11$ modulo four (in the residue-zero case use only four-row blocks). Apply the shared lemma.

## QMOA-048 — Five-column construction (reported Theorem 10 and Corollary 2)

For $q=4^e$, $e\ge2$, $a=14+8u+12v\le q$, $u,v\ge0$ integers, existence is guaranteed for $2\le m\le5q^L$.

**Proof.** In $F=\mathbb F_4$ enumerate $P_i$ as above, with $\lambda^2=\lambda+1$. Take $A=P_1,\ldots,P_{14}$ and $B=\theta\{P_0,P_1,P_2,P_4,P_5\}$ for $\theta\notin F$. Injectivity follows from $F\cap\theta F=\{0\}$. The exact $14\times5$ sixth-root matrix in the verifier cancels every determinant fiber. To add 8 or 12 rows use the subfield construction QMOA-049 with $s=4,d=2$ or 3, choosing $c_0=0,c_1=1$ (and another element for 3) and restricting its eight columns to precisely these five. Translations into disjoint cosets of $F^2$ in a hyperplane $W$ over $F$ containing $F$ but excluding $\theta$ preserve cancellation and injectivity. There are $q^2/256$ cosets; at $q=16$ only the initial 14 rows are needed and for $q\ge64$ this is enough for $a\le q$. Apply the shared lemma.

## QMOA-049 — Subfield construction (reported Theorem 11 and Corollary 3)

For prime-power $s$, $q=s^e$, $e\ge2$, $2\le d\le s$, take $a=ds$. Existence holds for $2\le m\le 2sq^L$, and the interval is exact for $d=2$.

**Proof.** Let $F=\mathbb F_s$, $\theta\in K\setminus F$, and distinct $c_0,\ldots,c_{d-1}\in F$. Use rows $(c_i,h)$, columns $(\theta j,\theta l)$ for $h,l\in F,j=0,1$. Unique sums follow from $F\cap\theta F=0$. Set $\eta_{(i,h),(j,l)}=\omega_d^{ij}\psi((2j-1)hl-c_i l^2)$ for any nontrivial additive character $\psi$ of $F$. For equal $j$ and unequal $l,l'$, a nonempty determinant fiber fixes $i$ and summation over $h$ is zero. For $j=1,j'=0$, the fiber fixes $h=c_i(l-l')-w$ independently for each $i$; the phase ratio is $\omega_d^i\psi(-w(l+l'))$. Summation over $i$ vanishes. Reversing the pair conjugates the sum. This proves (A) for every evaluation set, with $b=2s$.

## QMOA-050 — Alternating subfield form (reported Theorem 12)

If $s=t^{2u}$, $t\ge3$ prime power, $u\ge1$, $q=s^e$, $e\ge2$, $2\le d\le t$, existence on $(m,ds,q^{[n]})$ holds iff $2\le m\le dsq^L$.

**Proof.** Use $A=(c_i,h)$ and $B=(\theta c_j,\theta l)$, $c_i$ distinct in $E=\mathbb F_t$, $h,l\in F=\mathbb F_s$. Equip $F$ with the nondegenerate alternating $E$-bilinear form $\mathcal B(h,l)=\sum_{v=1}^{u}(h_{2v-1}l_{2v}-h_{2v}l_{2v-1})$. Use $\omega_d^{ij}\psi(\mathcal B(h,l))$. A fiber corresponding to equal $j$ and nonzero $x=l-l'$ fixes $i$; nondegeneracy makes the $h$-sum zero. For unequal $j,j'$, put $\delta=c_j-c_{j'}$; then $h=(c_ix-w)/\delta$ and $\mathcal B(h,x)=-\mathcal B(w,x)/\delta$ by alternation. Thus the entire fiber sum is a constant times $\sum_i\omega_d^{i(j-j')}=0$. The shared lemma and Schmidt bound give the result. For square $s$ take $t=\sqrt s$ whenever $t\ge3$; $s=4,d=2$ is covered by QMOA-049.

## QMOA-051 — Ternary characteristic (reported Theorem 13)

For $s=3^r$, $r\ge1$, $q=s^e$, $e\ge2$, the exact range on $(m,3s,q^{[n]})$ is $2\le m\le3sq^L$.

**Proof.** For even $r$, apply QMOA-050. For odd $r$, use the same geometry with $c_i=i\in\mathbb F_3$, $i=0,1,2$, and replace the form by a nondegenerate form consisting of alternating pairs followed by the product of the last coordinates. Then $\mathcal B(x,x)=x_r^2$. With $\eta=\omega_3^{ij+\mathcal B(h,l)}$, the equal-$j$ argument is unchanged. For unequal $j,j'$ the fiber sum has exponent $i(\delta^2+x_r^2)/\delta-\mathcal B(w,x)/\delta$. The coefficient of $i$ is nonzero since $\delta^2=1$ and $x_r^2=0$ or 1. Thus the sum vanishes.

## QMOA-052 — Additive direct sums (reported Theorem 14)

For prime-power $s\ge3$, $q=s^e$, if $e\ge3,s\ge9$ or $e\ge4$, the exact range on $(m,3s,q^{[n]})$ is $2\le m\le3sq^L$.

**Proof.** Split the additive group $K=U\oplus V\oplus W$ with $|U|=|V|=s$, $|W|=s^{e-2}\ge9$. Choose three-element sets $C,D$ in $W$ with nine distinct sums. For characteristic $p\ge11$ use $C=\{0,w,2w\}$, $D=\{0,3w,6w\}$. For $p=3,5,7$ choose two independent vectors and put each 3-set on a different line. For $p=2$ use four independent vectors (the dimension is at least four), two for each set along with zero. Then $A=(U+C)\times\{0\}$ and $B=(V+D)\times\{0\}$ have size $3s$, with unique sums; determinants vanish identically, so the ordinary Fourier matrix supplies all cancellations in (A).

## QMOA-053 — Two evaluation projection values (reported Theorem 15)

For prime-power $s$, $q=s^e$, $e\ge2$, $2\le d\le s$, the exact range on $(m,ds,q^{[n]})$ is $2\le m\le dsq^L$ if $s$ even and $n\le2q/s$, or $s$ odd and $n\le q/s+1$, or $k=2$ and $n\le2q/s$.

**Proof.** Use $A=(c_i,h)$ and $B=(\theta c_j,\theta l)$ as in QMOA-050 but $c_i$ in $F=\mathbb F_s$. By trace pairing choose a surjective $F$-linear $\pi:K\to F$ so $\chi(\theta zx)=\psi(\pi(z)x)$. Choose inverses of evaluation points in two distinct nonzero fibers of $\pi$ (size $q/s$): in characteristic two any such inverses give at most two projected sums of $k-1$ terms; for odd $s$, use at most one point in the second fiber; for $k=2$ the sum has one term, so both full fibers work. At $s=2$ all nonzero inverses already give projected sums in a two-element field. Call the two possible projections $\gamma_0,\gamma_1$ (they may coincide). Set
$$\eta_{(i,h),(j,l)}=\omega_d^{ij}\psi(hl+\gamma_0 c_i l-\gamma_1 hc_j).$$
For $z=\pi(C_T)$, (A) is the column Gram test of $H_z=\omega_d^{ij}\psi(hl+(\gamma_0-z)c_i l+(z-\gamma_1)hc_j)$. If $z=\gamma_0$, this is the tensor product Fourier matrix after the column permutation $l\mapsto l+(\gamma_0-\gamma_1)c_j$; if $z=\gamma_1$, the row permutation $h\mapsto h+(\gamma_0-\gamma_1)c_i$ works. Both are Hadamard. The shared lemma concludes.

## QMOA-054 — Restricted odd-characteristic projection (reported Theorem 16)

For $s=p^r\ge3$, $q=s^e$, $e\ge2$, $d=3$, the exact interval is $2\le m\le3sq^L$ if $p\ge5$, $r$ odd, $n\le q/p$; or if $p=2$, $r\equiv2\pmod4$, $n\le q/4$. The latter branch is included in QMOA-055.

**Proof.** Use the two subfields $E=\mathbb F_p$ or $\mathbb F_4$ respectively, so $F$ has odd dimension over $E$. Take the mixed bilinear form of QMOA-051 over $E$, alternating on the first coordinates and ordinary product on the last. Define the phase as in QMOA-050 with $d=3,c_i\in E$. For a fixed $z\in K$ let $f_z(x)=\operatorname{Tr}_{K/E}(\theta zx)$ and let $W=\{z:f_z(v)=0\}$ for the last basis vector $v$ of $F$; $|W|=q/|E|$. In the twisted Gram sum with $+z\det$ (sign is immaterial on $W$), the $h$-sum is zero unless $\mathcal B(h,x)=\delta f_z(h)$ for all $h\in F$, by nondegenerate trace/character pairing. Substitution of $v$ gives $x_{\rm last}=0$, hence $\mathcal B(x,x)=0$ and for $\delta\ne0$ also $f_z(x)=0$. The remaining $i$-sum is the Fourier zero. Equal $j$ forces $x=0$, so a distinct column cannot survive. Choose inverse evaluation points in a coset $b+W$ not containing zero and absorb the fixed $(k-1)b$ in the initial phases: for (A) use $\eta'_{ij}=\eta_{ij}\chi((k-1)b\det(A_i,B_j))$. Every projected coefficient is then in $W$, so the lemma applies.

## QMOA-055 — Binary trace-subspace theorem (reported Theorems 17, 19 and Corollaries 4, 5)

Let $s=2^r$, $q=s^e$, $e\ge2$. Let $V\le\mathbb F_s$ be binary linear of dimension $b$ and contain 1. With $\rho(c)=c^{2^{r-1}}$, put $U=(\rho+I)V$ and $w=\dim_{\mathbb F_2}\langle xy:x,y\in U\rangle$. For $2\le d\le2^b$, $n\le\min(q-1,q/2^w)$, the exact range on $(m,ds,q^{[n]})$ is $2\le m\le dsq^L$.

**Proof.** Choose distinct $c_i\in V$; use rows $(c_i,h+\rho(c_i)+c_i)$, columns $(\theta c_j,\theta(l+\rho(c_j)))$, with $h,l\in F$. Their sums are unique. Use $\eta_{(i,h),(j,l)}=\omega_d^{ij}(-1)^{\operatorname{Tr}(hl)}$. Under the determinant twist by $z\in F$ (the trace projection of an element of $K$), the exponent can be rewritten as
$$\operatorname{Tr}((h+zc_i)(l+zc_j))+
\operatorname{Tr}(z(\rho(c_i)+c_i)(\rho(c_j)+c_j)).$$
This follows from $\operatorname{Tr}(z^2c_ic_j)=\operatorname{Tr}(z\rho(c_i)\rho(c_j))$. The second term vanishes on the orthogonal space $Z=\langle UU\rangle^\perp$, of size $s/2^w$; index permutations then give the Fourier tensor product. Select inverse evaluations in a nonzero coset of $\pi^{-1}(Z)$ and absorb the fixed coefficient as above; if the space is all of $K$ choose nonzero inverses directly. The lemma gives the interval.

**Specializations.** Since the kernel of $\rho+I$ is $\mathbb F_2$ and 1 belongs to $V$, $\dim U=b-1$ and $w\le b(b-1)/2$. Take $b=\lceil\log_2d\rceil$ (Corollary 4). For $d=3$, $s\ge4$, $b=2$, this gives $n\le q/2$ (Theorem 17). If $u\mid r$, $u<r$, let $E=\mathbb F_{2^u}$, choose $a\ne0$ in the kernel of relative trace $F/E$, and take $V=(\rho+I)^{-1}(aE)$. Its image is legitimate because $\operatorname{Im}(\rho+I)=\ker\operatorname{Tr}_{F/\mathbb F_2}$. Then $|V|=2^{u+1}$ and $\langle UU\rangle=a^2E$, so $w=u$. This proves Corollary 5.

## QMOA-056 — Binary anti-diagonal theorem (reported Theorems 18, 20)

For $s=2^r$, $q=s^e$, $e\ge2$, $2\le b\le r$, $n\le\min(q-1,q/2^{b-2})$, the exact range on $(m,2^bs,q^{[n]})$ is $2\le m\le2^bsq^L$. In particular $b=2$ removes the additional bound for $d=4$ (Theorem 18).

**Proof.** Let $\xi$ generate $F^*$ and choose $a\ne0$ with $\operatorname{Tr}(a\xi^j)=0$ for $0\le j\le b-2$, possible by dimension. The vectors $a\xi^j$ are linearly independent. Lift them to $c_j$ under $\rho+I$ and append $c_{b-1}=1$. Label by $i\in\mathbb F_2^b$ and $c(i)=\sum i_jc_j$. Use QMOA-055 geometry but phase $(-1)^{i^\mathsf TJ_bj+\operatorname{Tr}(hl)}$ with $J_b$ the reverse identity. After row/column permutations, the binary factor has matrix $J_b+T_z$ where $(T_z)_{uv}=\operatorname{Tr}(za^2\xi^{u+v})$ for $u,v\le b-2$, zero otherwise. Restrict to $Z=\{z:\operatorname{Tr}(za^2\xi^j)=0,\ b-1\le j\le2b-4\}$. It has size at least $s/2^{b-2}$ and $J_b+T_z$ is invertible because its reverse-column form is triangular with unit diagonal. The binary factor and trace Fourier factor are Hadamard. A nonzero coset of $\pi^{-1}(Z)$ (or the whole field minus zero when appropriate), with the same compensation, supports the required number of evaluation points. The lemma yields the exact interval.

## QMOA-057 — Ten parties, strength four, q=25 (reported Theorem 21)

For integers $2\le d\le5$, existence on $(m,5d,25^{[8]})$ holds iff $2\le m\le3125d$. This extension is particularly relevant for $d=3,4$; $d=2$ was already covered by QMOA-049, and $d=5$ is homogeneous except for $m$.

**Proof.** Take $K=\mathbb F_5(\tau)$, $\tau^2=2$, $g=1+\tau$. Let $\Lambda=\mathbb F_5^*\cup\tau\mathbb F_5^*$, an order-eight subgroup; $g^3=2$. The eight distinct evaluation points $x=(1-y)^{-1}$ for $y\in g\Lambda$ are nonzero and different from 1. With $P_T=\prod_{x\in T}(1-x^{-1})$ for $|T|=3$, $D=T^c$, we have $P_T\in\Lambda$ and $gP_D=2/P_T$ because the product of all members of $\Lambda$ is $-1$. Thus $a_T=\operatorname{Tr}_{K/\mathbb F_5}(gP_D)$ and $b_T=\operatorname{Tr}_{K/\mathbb F_5}(\tau P_T)$ satisfy $a_Tb_T=0$ (one corresponding element lies in $\tau\mathbb F_5$).

For rows $I=(i,h)$, columns $J=(j,l)$, $0\le i,j<d$, $h,l\in\mathbb F_5$, use $(u_I,\alpha_I)=(i,h)$, $(v_J,\beta_J)=(gj,\tau l)$. Sums are unique. Choose $m$ labels $M=(J,c,y)$, $c,y\in K$, capacity $5d\,25^2$. For all $I$ and $t(X)=\sum_{i=0}^3t_iX^i$, use the normalized ket with first labels $M,I$, core evaluations of $t+cX^4+(u_I+v_J)/X$, and phase
$$\omega_d^{ij}\omega_5^{hl}\chi((\alpha_I+\beta_J)t(1)+yt_3+\alpha_I(v_J+c)+\beta_Ju_I),\qquad\chi(z)=\omega_5^{\operatorname{Tr}(z)}.$$
The normalization is $(5dm25^4)^{-1/2}$. If both added parties are erased, four erased core evaluations determine $t$ and the other four are uniform. If only $I$ retained, five erased evaluations force $t=t'$ and $u_I=u_{I'}$, and three retained evaluations leave $t(1)$ free, killing unequal $\alpha_I$. If both retained, six erased evaluations force equal $t,c,u+v$ by polynomial root counting, while fixing two retained evaluations leaves $(t(1),t_3)$ free; their characters impose equal $\alpha+\beta$ and $y$. Unique sums force all labels equal. All surviving diagonals have equal weight.

If only $M$ retained, $I=I'$ and the difference polynomial is $X(t-t')+(c-c')X^5+\Delta v=\Delta v\prod_{x\in D}(1-X/x)$. In particular $t(1)-t'(1)=\Delta v(P_D-1)-(c-c')$; the $\alpha_I c$ correction in the phase is essential. Fix retained evaluation tuple and $t_3$; interpolation yields $t(1)=B+u_I(P_T-1)$, $B$ independent of $I$. The $I$-dependent phase difference therefore equals $\alpha_I\Delta v P_D+\Delta\beta u_I P_T$. For distinct $J,J'$ its sum is a column Gram entry of
$$H_{a_T,b_T}((i,h),(j,l))=\omega_d^{ij}\omega_5^{hl+a_T hj+b_T il}.$$
If $b_T=0$, a column permutation $l\mapsto l+a_T j$ gives the tensor Fourier matrix; if $a_T=0$, a row permutation $h\mapsto h+b_T i$ does so. Hence the column sum vanishes in both cases. If $J=J'$, the difference polynomial is zero, forcing $t=t',c=c'$; the free $t_3$ sum kills $y\ne y'$. Diagonal weights again follow by interpolation. This proves all four-party marginals maximally mixed; the Schmidt bound gives necessity. The finite script checks all 56 product conditions and the corresponding phase-matrix column inner products for the four sizes. It does not enumerate the enormous full quantum state.

## Verification, coverage and attribution
[Exact verifier](qmoa-dec25b-verify.py) · [replay log](qmoa-dec25b-verification.txt) · [deduplication and scope](qmoa-dec25b-review.md). Finite checks complement the analytic proofs and do **not** certify exhaustive literature coverage, optimality outside stated ranges, Lean formalization or peer review. In particular, overlaps with QMOA-024/026/027/028 and the published constructions of [Shi et al.](https://arxiv.org/abs/2006.04086), [Pang et al.](https://arxiv.org/abs/2104.14745), and [Feng et al.](https://arxiv.org/html/2305.12769v1) remain to be resolved casewise. The mixed-alphabet code work [Chen et al.](https://doi.org/10.3934/math.20261390) is related; its complete current text was not available in this check. The existence statements here are not assertions of global priority. No older archive or DOI is changed. Original code MIT; original proofs/data CC BY 4.0. ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. ChatGPT is not an author.
