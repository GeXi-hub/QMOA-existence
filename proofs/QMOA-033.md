# QMOA-033 · 素数幂辅助维数推论

来源：III24:cor:lowpowers。

归属：内部推论／汇总（不独立计数）。

文献覆盖：内部推论：第32号的素数幂特化，不独立计数。

证明状态：原稿证明已提取，完整独立数学复核未结束

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,k$ 为正整数，$k\ge3$，$p$ 为素数，$a_i$ 为正整数（$1\le i\le k$）。令 $s_i=p^{a_i}$，$D=\sum_i a_i$、$a=\min_i a_i$、$d=\lceil\log_p(2k)\rceil$。若下列两个条件之一成立：
\begin{enumerate}[label=(\roman*)]
 \item $p=2$，$Q=2^t$，且
 \[
 t\ge\max\{2(D-a),\lceil(3D-2a+d)/2\rceil\};
 \]
 \item $p$ 为奇素数，$Q=up^t$，其中 $u\ge1$ 为整数，$\gcd(u,p)=1$，$u$ 的每个极大素数幂因子均不小于 $2k$（$u=1$ 时该条件为空），且
 \[
 t\ge2(D-a),\qquad u^2 p^{2t-2(D-a)-d+1}\ge2M-1,
 \]
\end{enumerate}
则
\[
 \operatorname{QMOA}(R,2k+1,(m,Q^{[k]},Qs_1,\ldots,Qs_k),k)
 \text{ 存在}
 \quad\Longleftrightarrow\quad M\le m\le Q^2s^2/M.
\]
其中 $M=p^D$、$s=p^a$。
```

## 原有证明

```latex
由 $s_i=p^{a_i}$ 知 $s\mid s_i$，$C_*=1$，$C(k,M)=p^{d-1}$。又由 $D\ge ka$ 及 $k\ge3$，有 $2(D-a)\ge D+a$，且
$2(D-a)\ge2(k-1)\ge d+1$（由 $2^{2k-3}\ge2k$）。在 (i)、(ii) 两种情形中均有 $t\ge2(D-a)$，故 $(M/s)^2\mid Q$、$p^t\ge2kp$，以及 $Q\ge p^{D+a}=sM$、$Qs^2/M^2\ge1$。因此定理~\ref{th:lowcap} 的条件 (i)、(ii) 及条件 (iii) 中前两项均成立。只需验证该定理条件 (iii) 的最后一项，即
\[
 \frac{Q^2s^2}{M^2C(k,M)}\ge2M-1.
\]
当 $p=2$ 时，由所列条件得 $2t-2(D-a)-d+1\ge D+1$，故左端为 $2^{2t-2(D-a)-d+1}\ge2M$。当 $p$ 为奇素数时，左端为 $u^2p^{2t-2(D-a)-d+1}$，由条件 (ii) 知亦不小于 $2M-1$。故定理~\ref{th:lowcap} 的所有条件均成立，从而得到所述充要条件。
```


## V1.1.0 专项复核

032的素数幂特化，内部推论，不独立计数。

逐项核实032的整除、域大小、三项容量条件及p=2不等式，代数推导通过。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
