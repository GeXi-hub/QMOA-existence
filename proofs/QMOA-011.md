# QMOA-011 · 五体不同局部维数的公因子判据

来源：I39:th:commongcd。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：Pang 2020 条件性 IrMOA 转换仅覆盖满足其阵列条件的子族；Feng 2023 逐素数指数平衡且位点足够的情形属文献推导；一般投影秩条件及跨素数例仍待查。 V107边界：Pang条件性IrMOA转换；Feng通过位点或矩阵效验者为文献推导；剩余：投影秩充分条件其余、特别跨素数不平衡者。

证明状态：本轮复核公共因子分解、投影秩、Q=2 特殊投影及纯化等距映射，全部逻辑分支有依据；程序重算20个轮图切割、6个四比特二体约化及旋转平均。一般证明依已列母态，无形式化。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $a,b,c,d,e$ 为整数，$2\le a\le b\le c<d\le e$。记
\[
N=abcde,\qquad L=\gcd(d,e),
\]
并记
\[
g_1=\gcd(a,L),\quad g_2=\gcd(b,L),\quad g_3=\gcd(c,L),\qquad G=g_1g_2g_3.
\]
令
\[
s=\gcd(g_1,g_2,g_3),\quad Q=L/s,\quad u_i=g_i/s\ (i=1,2,3),
\]
以及
\[
(h_1,h_2,h_3,u,v)=(a/g_1,b/g_2,c/g_3,d/L,e/L).
\]
若下列条件之一成立，则存在参数为 $(a,b,c,d,e)$ 的 QMOA：
\begin{enumerate}[label=(\alph*)]
\item $N\le G^2$；
\item 从 $(h_1,h_2,h_3,u,v)$ 中作如下操作：第 $j$ 次分别从三个不同位置取出因子 $r_j,r_j,z_j$，并将这三个位置上的整数除以相应因子，其中
\[
r_j\ge2,\qquad 2\le z_j\le r_j^2.
\]
共进行 $\ell\ge1$ 次操作，记最后剩余的五个整数为 $(h'_1,h'_2,h'_3,u',v')$。若 $Q=2$ 且某个 $u_i=2$，另要求 $u',v'\ge2$。

并要求
\[
N\le G^2\prod_{j=1}^{\ell}z_j.
\]
\end{enumerate}
特别地，若 $a,b,c$ 均整除 $d,e$ 且 $abc\ge de$，则条件 (a) 自动成立。
```

## 原有证明

```latex
由定理中的记号，$u_i\mid Q$、$\gcd(u_1,u_2,u_3)=1$，且
\[
 (a,b,c,d,e)=s(u_1h_1,u_2h_2,u_3h_3,Qu,Qv).
\]
记 $M=u_1u_2u_3$、$H=h_1h_2h_3uv$，则 $G=s^3M$、$N=s^5MQ^2H$，从而 $Q^2H/M=sN/G^2$。

在 (a) 中取 $\ell=0$，即各余因子不变，空积取 $1$。若 $Q=2$ 且某个 $u_i=2$，则 $L=g_i\le c<d\le e$，故 $u',v'\ge2$。在 (b) 中，$Q=2$ 的附加条件由假设保证。两种情形均有
\[
 h'_1h'_2h'_3u'v'=\frac{H}{\prod_{j=1}^{\ell}r_j^2z_j}.
\]
由引理\ref{aux:rank}，在 $(u_1h'_1,u_2h'_2,u_3h'_3,Qu',Qv')$ 上取秩为 $Q^2h'_1h'_2h'_3u'v'/M$ 的正交投影 $P'$，使其归一化后的任意二体约化均为最大混合态。

对每组取出的 $(r_j,r_j,z_j)$，暂记为 $(r,r,z)$。取 $r\times r$ Bell 正交规范基 $\{\beta_k:k\in[r^2]\}$（各向量均为最大纠缠态），令
\[
 f_k=z^{-1/2}\sum_{x\in[z]}\omega_{r^2}^{kx}\ket x,\qquad
 P_j=\sum_{k\in[r^2]}\proj{\beta_k\otimes f_k}.
\]
由于 $\beta_k$ 两两正交且 $f_k$ 为单位向量，$P_j$ 为秩 $r^2$ 的正交投影，且 $P_j/r^2$ 的前两方约化为 $I_{r^2}/r^2$。又 $z\le r^2$，故 $\sum_k\proj{f_k}=r^2I_z/z$，另两对约化均为 $I_r/r\otimes I_z/z$。

将 $P'$ 与各 $P_j$ 按原位置取张量积，所得投影 $P$ 满足
\[
 \rank P=\rank P'\prod_{j=1}^{\ell}r_j^2=\frac{sN}{G^2\prod_{j=1}^{\ell}z_j}\le s.
\]
任意两个合并方在每个投影中至多对应两个因子，故 $P/\rank P$ 的任意二体约化均为最大混合态。

记 $R_0=\rank P$，取其像空间的正交规范基 $\{\gamma_k:k\in[R_0]\}$。由引理\ref{lem:wheel}，六体 $s$ 维三均匀态给出等距映射 $V:\C^s\to(\C^s)^{\otimes5}$；$s=1$ 时取一维恒等映射。因 $R_0\le s$，可令
\[
 \Psi=R_0^{-1/2}\sum_{k\in[R_0]}V\ket k\otimes\gamma_k.
\]
将两组五方按对应因子合并，所得维数恰为 $(a,b,c,d,e)$。任取两方 $T$，其在两组中对应的因子分别记为 $T_1,T_2$。由式\eqref{eq:encoding-external}，
\[
 \rho_T(\Psi)=\frac{I_{T_1}}{s^2}\otimes(P/R_0)_{T_2}
 =\frac{I_T}{\dim\mathcal H_T}.
\]
故 $\Psi$ 为所需二均匀态。

若 $a,b,c$ 均整除 $d,e$，则 $G=abc$。由 $abc\ge de$ 得 $N\le G^2$。
```
